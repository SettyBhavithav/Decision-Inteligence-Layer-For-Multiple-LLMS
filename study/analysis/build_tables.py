"""Rebuild every table and number of the study from the raw logs.

Input : logs/items/<model>/<dataset>.jsonl  (written by src/collect.py from logs/calls)
Output: results/tables/*.md, results/tables/*.csv, results/summary.json

Only test-split items are reported. Calibration-split items are used for fitting
the confidence calibrator and warming up trust, nothing else.

Statistics
  accuracy CI        Wilson 95% interval
  paired difference  95% percentile bootstrap over items (10,000 resamples, seed 0)
  significance       exact McNemar test on discordant pairs, Holm-corrected within each table
  calibration        ECE (10 equal-width bins), Brier score, AUROC
Run:  python analysis/build_tables.py
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import random
import sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import dils  # noqa: E402

from scipy.stats import binomtest  # noqa: E402

TAB = ROOT / "results" / "tables"
TAB.mkdir(parents=True, exist_ok=True)
DATASETS = ["gsm8k", "hotpotqa", "mmlu", "humaneval"]
BASELINES = ["single", "cot", "self_consistency", "debate", "worker_reviewer"]
B = 10_000


# ------------------------------------------------------------------ loading
def load_records():
    recs = []
    for f in sorted((ROOT / "logs" / "items").glob("*/*.jsonl")):
        recs += [json.loads(l) for l in open(f, encoding="utf8")]
    return recs


def baseline_outcomes(r):
    """Correctness, calls used, tokens and latency of each baseline on one record."""
    c = r["calls"]
    tok = lambda ks: sum(c[k]["pt"] + c[k]["ct"] for k in ks)  # noqa: E731
    lat_seq = lambda ks: sum(c[k]["lat"] for k in ks)  # noqa: E731
    sc = [f"sc{i}" for i in range(1, 6)]
    wr_final = "review_fix" if (r["verdict"] == "incorrect" and r["has_fix"]) else "cot"
    return {
        "single": (r["correct"]["direct"], 1, tok(["direct"]), lat_seq(["direct"])),
        "cot": (r["correct"]["cot"], 1, tok(["cot"]), lat_seq(["cot"])),
        "self_consistency": (r["correct"]["sc"], 5, tok(sc), max(c[k]["lat"] for k in sc)),
        "debate": (r["correct"]["debate"], 4, tok(["sc1", "sc2", "debate_a", "debate_b"]),
                   max(c["sc1"]["lat"], c["sc2"]["lat"]) + max(c["debate_a"]["lat"], c["debate_b"]["lat"])),
        "worker_reviewer": (r["correct"][wr_final], 2, tok(["cot", "review"]), lat_seq(["cot", "review"])),
    }


# ------------------------------------------------------------------ stats
def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"),) * 2
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def boot_diff(a, b, seed=0):
    rng = random.Random(seed)
    n = len(a)
    diffs = []
    for _ in range(B):
        idx = [rng.randrange(n) for _ in range(n)]
        diffs.append(sum(a[i] - b[i] for i in idx) / n)
    diffs.sort()
    return diffs[int(0.025 * B)], diffs[int(0.975 * B) - 1]


def mcnemar(a, b):
    n01 = sum(1 for x, y in zip(a, b) if x == 1 and y == 0)
    n10 = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    if n01 + n10 == 0:
        return 1.0, n01, n10
    return binomtest(n01, n01 + n10, 0.5).pvalue, n01, n10


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj = [0.0] * len(ps)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = run
    return adj


def ece(conf, y, bins=10):
    n = len(y)
    tot = 0.0
    for b in range(bins):
        lo, hi = b / bins, (b + 1) / bins
        idx = [i for i, c in enumerate(conf) if (lo <= c < hi) or (b == bins - 1 and c == 1.0)]
        if idx:
            tot += len(idx) / n * abs(sum(conf[i] for i in idx) / len(idx) - sum(y[i] for i in idx) / len(idx))
    return tot


def auroc(score, y):
    pos = [s for s, t in zip(score, y) if t == 1]
    neg = [s for s, t in zip(score, y) if t == 0]
    if not pos or not neg:
        return float("nan")
    wins = sum((p > q) + 0.5 * (p == q) for p in pos for q in neg)
    return wins / (len(pos) * len(neg))


# ------------------------------------------------------------------ output helpers
def write(name, header, rows, note=""):
    with open(TAB / f"{name}.csv", "w", newline="", encoding="utf8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    fmt = lambda v: f"{v:.3f}" if isinstance(v, float) else str(v)  # noqa: E731
    md = [f"| {' | '.join(header)} |", f"|{'---|' * len(header)}"]
    md += [f"| {' | '.join(fmt(v) for v in r)} |" for r in rows]
    (TAB / f"{name}.md").write_text((note + "\n\n" if note else "") + "\n".join(md) + "\n", encoding="utf8")


def pct(x):
    return round(100 * x, 1)


# ------------------------------------------------------------------ main
def main():
    recs = load_records()
    if not recs:
        sys.exit("no item logs found in logs/items; run src/collect.py first")
    cal, base = dils.fit_calibrators(recs)
    test = {(r["model"], r["dataset"], r["id"]): r for r in recs if r["split"] == "test"}
    models = sorted({r["model"] for r in recs})

    policy = {v: {(o["model"], o["dataset"], o["id"]): o for o in dils.run_policy(recs, cal, base, v) if o["split"] == "test"}
              for v in dils.VARIANTS}
    summary = {"n_test_items": len(test), "models": models, "cells": {}}

    def cells():
        for m in models:
            for ds in DATASETS:
                keys = sorted(k for k in test if k[0] == m and k[1] == ds)
                if keys:
                    yield m, ds, keys

    # ---- Table 1: accuracy of every method, per model x dataset
    rows = []
    for m, ds, keys in cells():
        bo = {k: baseline_outcomes(test[k]) for k in keys}
        row = [m, ds, len(keys)]
        for meth in BASELINES:
            row.append(pct(sum(bo[k][meth][0] for k in keys) / len(keys)))
        d = [policy["dils_full"][k]["correct"] for k in keys]
        row.append(pct(sum(d) / len(keys)))
        lo, hi = wilson(sum(d), len(d))
        row.append(f"[{pct(lo)}, {pct(hi)}]")
        rows.append(row)
        summary["cells"][f"{m}|{ds}"] = dict(zip(["n"] + BASELINES + ["dils"], row[2:-1]))
    write("table1_accuracy", ["model", "dataset", "n"] + BASELINES + ["DILS", "DILS 95% CI"], rows,
          "Accuracy (%) on the held-out test split. Same items, same model and same outputs for every method.")

    # ---- Table 2: paired comparison DILS vs each baseline (pooled over datasets, per model, and overall)
    rows, ps = [], []
    groups = [(m, [k for k in test if k[0] == m]) for m in models] + [("ALL", list(test))]
    for g, keys in groups:
        keys = sorted(keys)
        d = [policy["dils_full"][k]["correct"] for k in keys]
        for meth in BASELINES:
            b = [baseline_outcomes(test[k])[meth][0] for k in keys]
            p, n01, n10 = mcnemar(d, b)
            lo, hi = boot_diff(d, b)
            rows.append([g, meth, len(keys), pct(sum(d) / len(d)), pct(sum(b) / len(b)),
                         pct((sum(d) - sum(b)) / len(d)), f"[{pct(lo)}, {pct(hi)}]", n01, n10, p])
            ps.append(p)
    for r, a in zip(rows, holm(ps)):
        r.append(a)
    write("table2_paired_tests", ["group", "baseline", "n", "DILS %", "baseline %", "diff (pp)", "95% CI (pp)",
                                  "DILS-only right", "baseline-only right", "McNemar p", "Holm p"], rows,
          "Paired comparison on identical test items. Bootstrap CI of the accuracy difference; exact McNemar test.")

    # ---- Table 3: confidence quality (raw agreement vs calibrated), test split only
    rows = []
    for m, ds, keys in cells():
        y = [test[k]["correct"]["cot"] for k in keys]
        raw = [test[k]["agreement"] for k in keys]
        calp = [cal[(m, ds)](x) if (m, ds) in cal else x for x in raw]
        rows.append([m, ds, len(keys), pct(sum(y) / len(y)),
                     ece(raw, y), ece(calp, y),
                     sum((c - t) ** 2 for c, t in zip(raw, y)) / len(y),
                     sum((c - t) ** 2 for c, t in zip(calp, y)) / len(y),
                     auroc(raw, y)])
    write("table3_calibration", ["model", "dataset", "n", "CoT acc %", "ECE raw", "ECE calibrated",
                                 "Brier raw", "Brier calibrated", "AUROC"], rows,
          "Confidence = share of 5 sampled solutions that agree with the worker's answer. Calibrator (Platt) "
          "fitted on the separate calibration split. AUROC is unchanged by a monotone calibrator.")

    # ---- Table 4: ablation (real engine, identical outputs)
    rows = []
    for v in dils.VARIANTS:
        for g, keys in groups:
            keys = sorted(keys)
            o = [policy[v][k] for k in keys]
            full = [policy["dils_full"][k]["correct"] for k in keys]
            acc = [x["correct"] for x in o]
            p, _, _ = mcnemar(acc, full)
            rows.append([v, g, len(keys), pct(sum(acc) / len(acc)), pct((sum(acc) - sum(full)) / len(acc)), p,
                         round(sum(x["n_calls"] for x in o) / len(o), 2),
                         round(sum(x["tokens"] for x in o) / len(o)),
                         pct(sum(x["flagged"] for x in o) / len(o))])
    write("table4_ablation", ["variant", "group", "n", "acc %", "vs full (pp)", "McNemar p vs full",
                              "calls/item", "tokens/item", "flagged %"], rows,
          "Each variant replays the same logged outputs through the real trust and decision engines with one part "
          "removed or swapped.")

    # ---- Table 5: cost
    rows = []
    for g, keys in groups:
        keys = sorted(keys)
        for meth in BASELINES:
            o = [baseline_outcomes(test[k])[meth] for k in keys]
            rows.append([g, meth, round(sum(x[1] for x in o) / len(o), 2), round(sum(x[2] for x in o) / len(o)),
                         round(sum(x[3] for x in o) / len(o), 2), pct(sum(x[0] for x in o) / len(o))])
        o = [policy["dils_full"][k] for k in keys]
        rows.append([g, "DILS", round(sum(x["n_calls"] for x in o) / len(o), 2),
                     round(sum(x["tokens"] for x in o) / len(o)), round(sum(x["latency"] for x in o) / len(o), 2),
                     pct(sum(x["correct"] for x in o) / len(o))])
    write("table5_cost", ["group", "method", "calls/item", "tokens/item", "latency s/item", "acc %"], rows,
          "Tokens are prompt + completion as reported by the API. Latency assumes independent samples run in "
          "parallel and dependent steps run in sequence.")

    # ---- Table 6: decision distribution and selective accuracy
    rows = []
    for g, keys in groups:
        o = [policy["dils_full"][k] for k in keys]
        dist = defaultdict(list)
        for x in o:
            dist[x["decision"]].append(x["correct"])
        for dec, cs in sorted(dist.items()):
            rows.append([g, dec, len(cs), pct(len(cs) / len(o)), pct(sum(cs) / len(cs))])
    write("table6_decisions", ["group", "decision", "n", "share %", "final acc % in this bucket"], rows,
          "How the real decision engine routed test items, and how accurate the final answer was in each route.")

    # ---- error accounting
    errs = defaultdict(int)
    total = defaultdict(int)
    for r in recs:
        for c in r["calls"].values():
            total[r["model"]] += 1
            errs[r["model"]] += c["err"]
    summary["failed_calls"] = {m: [errs[m], total[m]] for m in models}
    summary["providers"] = {m: sorted({c["provider"] for r in recs if r["model"] == m for c in r["calls"].values()
                                       if c["provider"]}) for m in models}
    (ROOT / "results" / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf8")
    print(f"tables written to {TAB} from {len(recs)} item records ({len(test)} test)")


if __name__ == "__main__":
    main()
