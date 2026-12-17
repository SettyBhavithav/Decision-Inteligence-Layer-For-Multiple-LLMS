"""
Recompute every number reported in the DILS journal paper from the raw per-task logs.

Read-only with respect to the project: it reads
  Datasets of previouspaper/results/real_external_validation/<suite>/<benchmark>_{baseline,dils}.json
  Datasets of previouspaper/raw_data/<benchmark>/selected_20.json
and writes only into journal_paper/analysis/output/.

Run with:  python -B journal_paper/analysis/compute_results.py "<project root>"
(-B stops Python from writing __pycache__ into the project's adapters folder.)
"""
import json
import math
import os
import sys
import importlib.util
from collections import Counter

ROOT = sys.argv[1]
EXT = os.path.join(ROOT, "Datasets of previouspaper")
RES = os.path.join(EXT, "results", "real_external_validation")
OUT = os.path.join(ROOT, "journal_paper", "analysis", "output")
os.makedirs(OUT, exist_ok=True)

SUITES = ["homogeneous_llama11b", "homogeneous_nemotron30b", "heterogeneous_mixed"]
BENCH = ["gsm8k", "hotpotqa", "humaneval", "mmlu"]
# Cell excluded after audit: placeholder predictions ("Incorrect response"),
# integer latencies, round token counts and identical zero-microsecond timestamps
# in all 40 records. The archived checkpoint holds only 2 real tasks.
EXCLUDED = {("homogeneous_llama11b", "hotpotqa")}


def load_adapter(name, cls):
    spec = importlib.util.spec_from_file_location(name, os.path.join(EXT, "adapters", f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, cls)


ADAPTERS = {
    "gsm8k": load_adapter("gsm8k_adapter", "GSM8KAdapter"),
    "hotpotqa": load_adapter("hotpotqa_adapter", "HotpotQAAdapter"),
    "humaneval": load_adapter("humaneval_adapter", "HumanEvalAdapter"),
    "mmlu": load_adapter("mmlu_adapter", "MMLUAdapter"),
}


def tasks_for(b):
    with open(os.path.join(EXT, "raw_data", b, "selected_20.json"), encoding="utf-8") as f:
        T = json.load(f)
    out = {}
    for i, t in enumerate(T):
        tid = t.get("task_id") or t.get("id") or f"{b}_{i}"
        out[tid] = t
    return out


def load(s, b, c):
    with open(os.path.join(RES, s, f"{b}_{c}.json"), encoding="utf-8") as f:
        return json.load(f)


def binom_two_sided(k, n):
    """Exact two-sided McNemar p-value (binomial on discordant pairs, p=0.5)."""
    if n == 0:
        return 1.0
    k = min(k, n - k)
    p = sum(math.comb(n, i) for i in range(0, k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def wilson(k, n, z=1.96):
    if n == 0:
        return (0, 0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0, c - h), min(1, c + h))


def ece(conf, corr, bins=10):
    n = len(conf)
    tot = 0.0
    for i in range(bins):
        lo, hi = i / bins, (i + 1) / bins
        idx = [j for j in range(n) if (lo < conf[j] <= hi) or (i == 0 and conf[j] == 0)]
        if idx:
            a = sum(corr[j] for j in idx) / len(idx)
            c = sum(conf[j] for j in idx) / len(idx)
            tot += len(idx) / n * abs(a - c)
    return tot


def auroc(conf, corr):
    pos = [c for c, y in zip(conf, corr) if y]
    neg = [c for c, y in zip(conf, corr) if not y]
    if not pos or not neg:
        return None
    s = 0.0
    for p in pos:
        for q in neg:
            s += 1.0 if p > q else (0.5 if p == q else 0.0)
    return s / (len(pos) * len(neg))


rescore_mismatch = []
cells = {}
for s in SUITES:
    for b in BENCH:
        if (s, b) in EXCLUDED:
            continue
        T = tasks_for(b)
        B = {x["task_id"]: x for x in load(s, b, "baseline")}
        D = {x["task_id"]: x for x in load(s, b, "dils")}
        assert set(B) == set(D) == set(T), (s, b)
        # Re-score stored predictions with the project's own adapters.
        # Llama-11B GSM8K stored only the extracted number, which the adapter also accepts.
        for cond, recs in (("baseline", B), ("dils", D)):
            for tid, r in recs.items():
                res = ADAPTERS[b].evaluate(T[tid], r["prediction"])
                ok = bool(res[0])
                if ok != bool(r["correct"]):
                    rescore_mismatch.append((s, b, cond, tid, r["correct"], ok))
        ids = sorted(T)
        bc = [bool(B[t]["correct"]) for t in ids]
        dc = [bool(D[t]["correct"]) for t in ids]
        gain = sum(1 for x, y in zip(bc, dc) if not x and y)
        loss = sum(1 for x, y in zip(bc, dc) if x and not y)
        no_retry = [t for t in ids if D[t]["retry_count"] == 0 and not D[t]["error"]]
        same = sum(1 for t in no_retry if D[t]["prediction"] == B[t]["prediction"])
        mode = "supervise_baseline_output" if no_retry and same == len(no_retry) else "independent_candidate"
        retried = [t for t in ids if D[t]["retry_count"] > 0]
        cell = {
            "suite": s, "benchmark": b, "n": len(ids),
            "worker_model": sorted({D[t]["model"] for t in ids}),
            "verifier_model": sorted({str(D[t].get("verifier_model")) for t in ids}),
            "baseline_reviewer_model": sorted({str(B[t].get("reviewer_model")) for t in ids}),
            "dils_mode": mode,
            "baseline_correct": sum(bc), "dils_correct": sum(dc),
            "baseline_acc": sum(bc) / len(ids), "dils_acc": sum(dc) / len(ids),
            "gain_wrong_to_right": gain, "loss_right_to_wrong": loss,
            "both_correct": sum(1 for x, y in zip(bc, dc) if x and y),
            "both_wrong": sum(1 for x, y in zip(bc, dc) if not x and not y),
            "mcnemar_exact_p": binom_two_sided(gain, gain + loss),
            "verification_status": dict(Counter(D[t]["verification_status"] for t in ids)),
            "retried": len(retried),
            "retried_and_correct": sum(1 for t in retried if D[t]["correct"]),
            "dils_errors": sum(1 for t in ids if D[t]["error"]),
            "baseline_errors": sum(1 for t in ids if B[t]["error"]),
            "baseline_mean_latency_s": sum(B[t]["latency_seconds"] for t in ids) / len(ids),
            "dils_mean_latency_s": sum(D[t]["latency_seconds"] for t in ids) / len(ids),
            "baseline_mean_calls": sum(B[t]["model_calls"] for t in ids) / len(ids),
            "dils_mean_logged_calls": sum(D[t]["model_calls"] for t in ids) / len(ids),
        }
        if mode == "supervise_baseline_output":
            # Here the initial candidate IS the baseline output, so we can score the gate.
            rej = retried
            cell["gate_rejected"] = len(rej)
            cell["gate_rejected_initial_wrong"] = sum(1 for t in rej if not B[t]["correct"])
            cell["gate_rejected_initial_right"] = sum(1 for t in rej if B[t]["correct"])
            acc = [t for t in ids if D[t]["retry_count"] == 0]
            cell["gate_accepted"] = len(acc)
            cell["gate_accepted_initial_wrong"] = sum(1 for t in acc if not B[t]["correct"])
        cells[f"{s}/{b}"] = cell

# Per-benchmark pooled over suites (same 20 tasks reused, so pairs are not independent).
pooled = {}
for b in BENCH:
    cs = [c for c in cells.values() if c["benchmark"] == b]
    n = sum(c["n"] for c in cs)
    bk = sum(c["baseline_correct"] for c in cs)
    dk = sum(c["dils_correct"] for c in cs)
    g = sum(c["gain_wrong_to_right"] for c in cs)
    l = sum(c["loss_right_to_wrong"] for c in cs)
    pooled[b] = {"suites": len(cs), "n_pairs": n, "baseline_correct": bk, "dils_correct": dk,
                 "baseline_acc": bk / n, "dils_acc": dk / n,
                 "baseline_wilson95": wilson(bk, n), "dils_wilson95": wilson(dk, n),
                 "gain": g, "loss": l, "mcnemar_exact_p_pooled": binom_two_sided(g, g + l)}

allc = list(cells.values())
N = sum(c["n"] for c in allc)
G = sum(c["gain_wrong_to_right"] for c in allc)
L = sum(c["loss_right_to_wrong"] for c in allc)
overall = {"cells": len(allc), "n_pairs": N,
           "baseline_correct": sum(c["baseline_correct"] for c in allc),
           "dils_correct": sum(c["dils_correct"] for c in allc),
           "gain": G, "loss": L, "mcnemar_exact_p_pooled": binom_two_sided(G, G + L)}
overall["baseline_acc"] = overall["baseline_correct"] / N
overall["dils_acc"] = overall["dils_correct"] / N

# Gate quality pooled over supervision-mode cells.
sup = [c for c in allc if c["dils_mode"] == "supervise_baseline_output"]
gate = {k: sum(c[k] for c in sup) for k in
        ["gate_rejected", "gate_rejected_initial_wrong", "gate_rejected_initial_right",
         "gate_accepted", "gate_accepted_initial_wrong", "gain_wrong_to_right", "loss_right_to_wrong"]}
gate["cells"] = [f'{c["suite"]}/{c["benchmark"]}' for c in sup]
gate["initial_wrong_total"] = sum(c["n"] - c["baseline_correct"] for c in sup)

# Confidence diagnostics on the DILS score (it is a heuristic, not a model probability).
conf, corr = [], []
by_bench_conf = {}
for s in SUITES:
    for b in BENCH:
        if (s, b) in EXCLUDED:
            continue
        for r in load(s, b, "dils"):
            if r["error"]:
                continue
            conf.append(float(r["confidence"]))
            corr.append(1 if r["correct"] else 0)
            by_bench_conf.setdefault(b, ([], []))
            by_bench_conf[b][0].append(float(r["confidence"]))
            by_bench_conf[b][1].append(1 if r["correct"] else 0)
confidence = {
    "n": len(conf), "mean_conf": sum(conf) / len(conf), "accuracy": sum(corr) / len(corr),
    "ece_10bin": ece(conf, corr), "brier": sum((c - y) ** 2 for c, y in zip(conf, corr)) / len(conf),
    "auroc": auroc(conf, corr), "min_conf": min(conf), "max_conf": max(conf),
    "share_conf_ge_0_8": sum(1 for c in conf if c >= 0.8) / len(conf),
    "per_benchmark": {b: {"n": len(v[0]), "mean_conf": sum(v[0]) / len(v[0]),
                          "acc": sum(v[1]) / len(v[1]), "ece_10bin": ece(v[0], v[1]),
                          "brier": sum((c - y) ** 2 for c, y in zip(v[0], v[1])) / len(v[0]),
                          "auroc": auroc(v[0], v[1])} for b, v in by_bench_conf.items()},
}

# Where did the wins come from? A win with retry_count == 0 cannot be due to the
# recovery loop; it reflects the DILS arm's own first candidate beating the
# baseline's reviewer-rewritten answer.
import re
MARK = {"gsm8k": r"####", "hotpotqa": r"answer:", "mmlu": r"final answer:", "humaneval": r"```"}
mech = Counter()
mech_by_bench = {}
for s in SUITES:
    for b in BENCH:
        if (s, b) in EXCLUDED:
            continue
        B = {x["task_id"]: x for x in load(s, b, "baseline")}
        for d in load(s, b, "dils"):
            bb = B[d["task_id"]]
            if d["correct"] and not bb["correct"]:
                k = "gain_after_retry" if d["retry_count"] > 0 else "gain_without_retry"
                mech[k] += 1
                mech_by_bench.setdefault(b, Counter())[k] += 1
                # Llama-11B GSM8K stored only extracted numbers, so the marker check is skipped there.
                if not (s == "homogeneous_llama11b" and b == "gsm8k") and not re.search(MARK[b], bb["prediction"], re.I):
                    mech["gain_where_baseline_lacked_final_answer_line"] += 1
            if bb["correct"] and not d["correct"]:
                k = "loss_after_retry" if d["retry_count"] > 0 else "loss_without_retry"
                mech[k] += 1
gain_mechanism = {"overall": dict(mech), "by_benchmark": {b: dict(v) for b, v in mech_by_bench.items()}}

# Gate quality split by benchmark (supervision-mode cells only).
gate_by_bench = {}
for c in sup:
    g = gate_by_bench.setdefault(c["benchmark"], Counter())
    for k in ["gate_rejected", "gate_rejected_initial_wrong", "gate_rejected_initial_right",
              "gate_accepted", "gate_accepted_initial_wrong"]:
        g[k] += c[k]
gate["by_benchmark"] = {b: dict(v) for b, v in gate_by_bench.items()}


# Mean cost per benchmark from the logged fields (verifier tokens are not logged by the
# prototype, and the re-verification call after a retry is not counted in model_calls).
cost = {}
for b in BENCH:
    cs = [c for c in allc if c["benchmark"] == b]
    n = sum(c["n"] for c in cs)
    cost[b] = {"mode": sorted({c["dils_mode"] for c in cs}),
               "baseline_latency_s": sum(c["baseline_mean_latency_s"] * c["n"] for c in cs) / n,
               "dils_latency_s": sum(c["dils_mean_latency_s"] * c["n"] for c in cs) / n,
               "baseline_calls": sum(c["baseline_mean_calls"] * c["n"] for c in cs) / n,
               "dils_logged_calls": sum(c["dils_mean_logged_calls"] * c["n"] for c in cs) / n,
               "retry_rate": sum(c["retried"] for c in cs) / n}

# Repeatability: the Mixed-suite HumanEval run used Llama-11B for worker, reviewer and
# verifier, which is the same configuration as the Llama-11B suite.
def outcomes(s, b, c):
    return {x["task_id"]: bool(x["correct"]) for x in load(s, b, c)}
rep = {}
for c in ["baseline", "dils"]:
    a = outcomes("homogeneous_llama11b", "humaneval", c)
    m = outcomes("heterogeneous_mixed", "humaneval", c)
    rep[c] = {"same_outcome_tasks": sum(1 for t in a if a[t] == m[t]), "n": len(a)}

report = {"cost_by_benchmark": cost, "repeat_humaneval_llama": rep, "gain_mechanism": gain_mechanism, "excluded_cells": sorted("/".join(x) for x in EXCLUDED),
          "rescore_mismatches": rescore_mismatch,
          "cells": cells, "pooled_by_benchmark": pooled, "overall": overall,
          "gate_supervision_mode": gate, "dils_confidence_diagnostics": confidence}
with open(os.path.join(OUT, "results.json"), "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2)
print(json.dumps(report, indent=1))
