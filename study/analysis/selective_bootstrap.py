"""Selective accuracy (Table 10) with a paired bootstrap.

Rebuilds results/tables/table10_selective.* and results/selective_curves.json with the tie-aware
risk-coverage curve from extra_analyses.py, then compares 'CoT answer + calibrated 5-sample
confidence' with 'SC-5 answer + raw vote share' (AURC and accuracy at 50% coverage, paired
bootstrap over test items, B = 2,000) and reports the same comparison per model.
Writes results/selective_bootstrap.json. Runs in a few seconds (no threshold grid).
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extra_analyses as X  # noqa: E402

B, dils, ROOT, curve = X.B, X.dils, X.ROOT, X.selective_curve


def main(n_boot=2000):
    recs = B.load_records()
    cal5, _ = dils.fit_calibrators(recs)
    t5 = X.keyed(X.run(recs, cal5, X.DEFAULT))
    X.k3_fields(recs, sys.argv[1] if len(sys.argv) > 1 else None)
    cal3 = X.fit_cal(recs, "agreement3")
    t3 = X.keyed(X.run(recs, cal3, X.DEFAULT, "agreement3", ("cot", "sc1", "sc2", "sc3"), "sc3m"))
    test = [r for r in recs if r["split"] == "test"]
    keys = [(r["model"], r["dataset"], r["id"]) for r in test]
    rec = {(r["model"], r["dataset"], r["id"]): r for r in test}

    sets = {
        "CoT answer, calibrated 5-sample confidence": ([t5[k]["conf"] for k in keys], [rec[k]["correct"]["cot"] for k in keys]),
        "CoT answer, calibrated 3-sample confidence": ([t3[k]["conf"] for k in keys], [rec[k]["correct"]["cot"] for k in keys]),
        "SC-5 answer, vote share": ([rec[k]["sc_votes"] for k in keys], [rec[k]["correct"]["sc"] for k in keys]),
        "DILS answer, calibrated 5-sample confidence": ([t5[k]["conf"] for k in keys], [t5[k]["correct"] for k in keys]),
    }
    rows10, curves, summ = [], {}, {}
    for name, (sc, y) in sets.items():
        acc, aurc, at = curve(sc, y)
        curves[name] = acc
        rows10.append([name, len(y), B.pct(at[0.25]), B.pct(at[0.5]), B.pct(at[0.75]), B.pct(at[1.0]), round(aurc, 4)])
        summ[name] = dict(at25=B.pct(at[0.25]), at50=B.pct(at[0.5]), at75=B.pct(at[0.75]),
                          at100=B.pct(at[1.0]), aurc=round(aurc, 4))
    B.write("table10_selective", ["answer and score", "n", "acc. at 25% coverage", "acc. at 50%", "acc. at 75%",
                                  "acc. at 100%", "AURC"], rows10,
            "Selective accuracy on the pooled test items: only the most confident share of items is released. "
            "Tied scores count at their expected accuracy. AURC is the area under the risk-coverage curve "
            "(lower is better).")
    json.dump(curves, open(ROOT / "results" / "selective_curves.json", "w"))

    A = sets["CoT answer, calibrated 5-sample confidence"]
    V = sets["SC-5 answer, vote share"]
    models = [k[0] for k in keys]

    def stats(idx):
        _, a_aurc, a_at = curve([A[0][i] for i in idx], [A[1][i] for i in idx])
        _, v_aurc, v_at = curve([V[0][i] for i in idx], [V[1][i] for i in idx])
        return a_aurc, v_aurc, a_at[0.5], v_at[0.5]

    full = stats(range(len(keys)))
    rng = random.Random(1)
    d_aurc, d50 = [], []
    for _ in range(n_boot):
        idx = [rng.randrange(len(keys)) for _ in keys]
        a_aurc, v_aurc, a50, v50 = stats(idx)
        d_aurc.append(v_aurc - a_aurc)
        d50.append(a50 - v50)
    d_aurc.sort(); d50.sort()
    lo, hi = int(0.025 * n_boot), int(0.975 * n_boot) - 1
    res = dict(n=len(keys), n_boot=n_boot, table10=summ,
               aurc_calibrated=round(full[0], 4), aurc_votes=round(full[1], 4),
               aurc_reduction=round(full[1] - full[0], 4),
               aurc_reduction_relative_pct=round(100 * (full[1] - full[0]) / full[1], 1),
               aurc_reduction_ci=[round(d_aurc[lo], 4), round(d_aurc[hi], 4)],
               boot_share_no_reduction=sum(1 for d in d_aurc if d <= 0) / n_boot,
               acc50_calibrated=B.pct(full[2]), acc50_votes=B.pct(full[3]),
               acc50_gain_pp=B.pct(full[2] - full[3]), acc50_gain_ci_pp=[B.pct(d50[lo]), B.pct(d50[hi])],
               per_model={})
    for m in sorted(set(models)):
        idx = [i for i, mm in enumerate(models) if mm == m]
        a_aurc, v_aurc, a50, v50 = stats(idx)
        rb, g50, gau = random.Random(1), [], []
        for _ in range(n_boot):
            sub = [idx[rb.randrange(len(idx))] for _ in idx]
            x1, x2, y1, y2 = stats(sub)
            g50.append(y1 - y2); gau.append(x2 - x1)
        g50.sort(); gau.sort()
        res["per_model"][m] = dict(aurc_calibrated=round(a_aurc, 4), aurc_votes=round(v_aurc, 4),
                                   aurc_reduction_ci=[round(gau[lo], 4), round(gau[hi], 4)],
                                   acc50_calibrated=B.pct(a50), acc50_votes=B.pct(v50),
                                   acc50_gain_pp=B.pct(a50 - v50), acc50_gain_ci_pp=[B.pct(g50[lo]), B.pct(g50[hi])])
    (ROOT / "results" / "selective_bootstrap.json").write_text(json.dumps(res, indent=1), encoding="utf8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
