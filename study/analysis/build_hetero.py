"""Heterogeneous extension tables: homogeneous vs heterogeneous reviewer.

For each worker model W and its cross-company reviewer R (src/collect_hetero.py), every item record of W is
copied and ONLY the review step is swapped: verdict, corrected answer and review cost come from R's review
of W's own chain-of-thought answer (logs/hetero/<W>__<R>.jsonl). Worker answer, confidence samples and
retry are unchanged, so the comparison isolates who reviews. The same DILS policy (src/dils.py, real
trust and decision engines) is replayed on both versions. Only items with a heterogeneous review are used,
so homogeneous and heterogeneous results are always on identical items.

Output: results/tables/table7_hetero.(csv|md) and results/hetero_summary.json
"""
from __future__ import annotations

import copy
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis"))
import build_tables as B  # noqa: E402
from build_tables import dils  # noqa: E402

HET = ROOT / "logs" / "hetero"


def hetero_records(recs):
    by_key = {(r["model"], r["dataset"], r["id"]): r for r in recs}
    pairs = {}
    for f in sorted(HET.glob("*__*.jsonl")):
        w, rv = f.stem.split("__")
        out = []
        for line in open(f, encoding="utf8"):
            h = json.loads(line)
            base = by_key.get((w, h["dataset"], h["id"]))
            if base is None:
                continue
            r = copy.deepcopy(base)
            r["verdict"] = h["verdict"]
            r["has_fix"] = h["has_fix"]
            r["correct"]["review_fix"] = h["fix_correct"]
            r["calls"]["review"] = dict(key=h["review_key"], pt=h["call"]["pt"], ct=h["call"]["ct"],
                                        lat=h["call"]["lat"], err=False, provider=h["call"]["provider"])
            out.append(r)
        if out:
            pairs[(w, rv)] = out
    return pairs


def main():
    recs = B.load_records()
    cal, base = dils.fit_calibrators(recs)  # calibrators depend only on worker agreement, unchanged
    pairs = hetero_records(recs)
    rows, summary = [], {}
    for (w, rv), hrecs in pairs.items():
        keys = {(r["dataset"], r["id"]) for r in hrecs}
        homo = [r for r in recs if r["model"] == w and (r["dataset"], r["id"]) in keys]
        out = {}
        for name, rs in (("homogeneous", homo), ("heterogeneous", hrecs)):
            pol = {(o["dataset"], o["id"]): o for o in dils.run_policy(rs, cal, base, "dils_full") if o["split"] == "test"}
            wr = {(r["dataset"], r["id"]): B.baseline_outcomes(r)["worker_reviewer"][0] for r in rs if r["split"] == "test"}
            out[name] = (pol, wr)
        test_keys = sorted(set(out["homogeneous"][0]) & set(out["heterogeneous"][0]))
        n = len(test_keys)
        if n == 0:
            continue
        for method, idx in (("DILS", 0), ("worker_reviewer", 1)):
            get = (lambda d, k: d[k]["correct"]) if idx == 0 else (lambda d, k: d[k])
            a = [get(out["heterogeneous"][idx], k) for k in test_keys]
            b = [get(out["homogeneous"][idx], k) for k in test_keys]
            lo, hi = B.boot_diff(a, b)
            p, n01, n10 = B.mcnemar(a, b)
            row = [w, rv, method, n, B.pct(sum(b) / n), B.pct(sum(a) / n), B.pct((sum(a) - sum(b)) / n),
                   f"[{B.pct(lo)}, {B.pct(hi)}]", n01, n10, round(p, 4)]
            rows.append(row)
            summary[f"{w}<-{rv}|{method}"] = dict(n=n, homogeneous=row[4], heterogeneous=row[5], diff_pp=row[6], p=row[10])
        hv = [r for r in hrecs if r["split"] == "test"]
        ho = [r for r in homo if r["split"] == "test"]
        flag = lambda rs: B.pct(sum(r["verdict"] == "incorrect" for r in rs) / len(rs))  # noqa: E731
        summary[f"{w}<-{rv}|reviewer_flag_rate"] = dict(homogeneous=flag(ho), heterogeneous=flag(hv))
    B.write("table7_hetero", ["worker", "reviewer (hetero)", "method", "n test", "homogeneous %", "heterogeneous %",
                              "diff (pp)", "95% CI (pp)", "hetero-only right", "homo-only right", "McNemar p"], rows,
            "Same worker answers, confidence samples and retries; only the reviewer differs "
            "(homogeneous = the worker reviews itself, heterogeneous = a model from another company reviews it).")
    (ROOT / "results" / "hetero_summary.json").write_text(json.dumps(summary, indent=1), encoding="utf8")
    print(f"table7_hetero written for {len(pairs)} pairs")


if __name__ == "__main__":
    main()
