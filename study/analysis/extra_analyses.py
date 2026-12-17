"""Three further analyses on the logged outputs (no new model calls).

1. Threshold tuning: the decision thresholds of the proposed policy are chosen on the calibration split
   (pooled over models) and evaluated on the test split.
2. Cheaper confidence: confidence from 3 samples instead of 5 (DILS-3), with its own calibrators, against
   self-consistency with 3 samples (SC-3).
3. Selective accuracy: accuracy of the released answers when only the most confident share of items is
   released (risk-coverage curves).

The trust engine is the project's own (vendor/). For tuning, the decision rule of the engine's proposed
calculator is re-implemented with the thresholds as parameters; with the default values it reproduces the
engine's decisions exactly, which this script checks before using it.

Run from dils_v2_q1:  python analysis/extra_analyses.py [humaneval_k3_texts.jsonl]
Outputs: results/tables/table8_tuning.*, table9_k3.*, table10_selective.*, results/extra_summary.json,
         results/fig_selective.png
"""
from __future__ import annotations

import collections
import json
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis"))
sys.path.insert(0, str(ROOT / "src"))
import build_tables as B  # noqa: E402
from build_tables import dils  # noqa: E402
import tasks as T  # noqa: E402
from decision_layer.trust_engine.trust_engine import TrustEngine  # noqa: E402

DEFAULT = dict(override=0.50, acc=0.75, ver=0.50, ver2=0.40, retry=0.30)


def decide(trust, conf, risk, P):
    """The engine's proposed rule (rule override + risk-discounted utility) with thresholds as parameters."""
    if risk >= P["override"]:
        return "REGENERATE"
    u = trust * conf * (1.0 - risk) ** 2
    if u >= P["acc"]:
        return "ACCEPT"
    if u >= P["ver"] or (risk >= 0.10 and u >= P["ver2"]):
        return "VERIFY"
    if u >= P["retry"] and risk < 0.30:
        return "RETRY"  # attempts=1 < max_attempts=2, so never ESCALATE
    if risk >= 0.30:
        return "REGENERATE"
    return "REJECT"


def run(records, cal, P, agree="agreement", base_calls=("cot", "sc1", "sc2", "sc3", "sc4", "sc5"),
        sc_key="sc", seed=7):
    """Same replay as dils.run_policy (dils_full), with a parameterised decision rule."""
    by_model = collections.defaultdict(list)
    for r in records:
        by_model[r["model"]].append(r)
    out = []
    for model, rs in by_model.items():
        rng = random.Random(seed)
        calib = [r for r in rs if r["split"] == "calib"]
        test = [r for r in rs if r["split"] == "test"]
        rng.shuffle(calib)
        rng.shuffle(test)
        te = TrustEngine(algorithm="proposed")
        for r in calib + test:
            ds, k = r["dataset"], (model, r["dataset"])
            a = r[agree]
            conf, risk = (cal[k](a) if k in cal else a), 1.0 - a
            agent = f"{ds}_worker"
            trust = te.get_trust(agent)
            d = decide(trust, conf, risk, P)
            used, final, verdict = list(base_calls), "cot", None
            if d == "VERIFY":
                used.append("review")
                verdict = r["verdict"]
                if verdict == "incorrect":
                    used.append("retry")
                    final = "retry"
            elif d in ("RETRY", "REGENERATE"):
                used.append("retry")
                final = "retry"
            elif d == "REJECT":
                final = sc_key
            v = 1.0 if verdict == "correct" else 0.0 if verdict == "incorrect" else a
            te.update_trust(agent, {"verification_score": v, "quality_score": conf,
                                    "hallucination_risk": 1.0 - a, "success": v >= 0.5})
            c = r["calls"]
            out.append(dict(model=model, dataset=ds, id=r["id"], split=r["split"], decision=d, conf=conf,
                            correct=r["correct"][final], n_calls=len(used),
                            tokens=sum(c[u]["pt"] + c[u]["ct"] for u in used)))
    return out


def summary(outs, split):
    o = [x for x in outs if x["split"] == split]
    n = len(o)
    return dict(n=n, acc=sum(x["correct"] for x in o) / n, calls=sum(x["n_calls"] for x in o) / n,
                tokens=sum(x["tokens"] for x in o) / n)


def keyed(outs, split="test"):
    return {(x["model"], x["dataset"], x["id"]): x for x in outs if x["split"] == split}


def k3_fields(recs, he_texts):
    """Adds agreement3 and the correctness of the 3-sample majority ('sc3m') to every record."""
    data = {(ds, it["id"]): it for ds in T.DATASETS for it in T.load(ds)}
    he = {}
    if he_texts:
        for line in open(he_texts, encoding="utf8"):
            h = json.loads(line)
            he[(h["model"], h["id"], h["call"])] = h["text"]
    for r in recs:
        ds, it = r["dataset"], data[(r["dataset"], r["id"])]
        if ds == "humaneval":
            ans = {k: T.extract(ds, he.get((r["model"], r["id"], k), ""), it) for k in ("cot", "sc1", "sc2", "sc3")}
        else:
            ans = {k: r["answers"][k] for k in ("cot", "sc1", "sc2", "sc3")}
        sig = {k: T.signature(ds, it, v) for k, v in ans.items()}
        votes = collections.Counter(sig[f"sc{i}"] for i in (1, 2, 3) if sig[f"sc{i}"] is not None)
        top = votes.most_common(1)[0][0] if votes else None
        major = next((ans[f"sc{i}"] for i in (1, 2, 3) if sig[f"sc{i}"] == top), None)
        r["agreement3"] = (sum(1 for i in (1, 2, 3) if sig[f"sc{i}"] is not None and sig[f"sc{i}"] == sig["cot"]) / 3
                           if sig["cot"] is not None else 0.0)
        r["correct"]["sc3m"] = T.score(ds, it, major) if major is not None else 0
        r["sc3_share"] = (votes.most_common(1)[0][1] / 3) if votes else 0.0


def fit_cal(recs, agree):
    cal = {}
    groups = collections.defaultdict(list)
    for r in recs:
        if r["split"] == "calib":
            groups[(r["model"], r["dataset"])].append(r)
    for k, rs in groups.items():
        cal[k] = dils.Platt().fit([r[agree] for r in rs], [r["correct"]["cot"] for r in rs])
    return cal


def paired(a, b):
    lo, hi = B.boot_diff(a, b)
    p, n01, n10 = B.mcnemar(a, b)
    return (sum(a) - sum(b)) / len(a), lo, hi, p


def selective_curve(score, correct):
    """Risk-coverage curve that treats tied scores fairly.

    Items are released from the highest score down. Inside a group of tied scores the order is
    arbitrary, so the expected accuracy is used (the group's mean correctness spread evenly).
    Returns (accuracy at each coverage step, AURC, accuracy at 25/50/75/100% coverage).
    """
    groups = collections.defaultdict(list)
    for s, c in zip(score, correct):
        groups[round(float(s), 12)].append(c)
    acc, ok, n = [], 0.0, 0
    for s in sorted(groups, reverse=True):
        g = groups[s]
        mean = sum(g) / len(g)
        for _ in g:
            ok += mean
            n += 1
            acc.append(ok / n)
    aurc = sum(1 - a for a in acc) / len(acc)  # area under the risk-coverage curve (lower is better)
    at = {c: acc[max(0, int(round(c * len(acc))) - 1)] for c in (0.25, 0.5, 0.75, 1.0)}
    return acc, aurc, at


def main():
    he_texts = sys.argv[1] if len(sys.argv) > 1 else None
    recs = B.load_records()
    cal5, base5 = dils.fit_calibrators(recs)
    summ = {}

    # ---- check that the parameterised rule reproduces the engine
    ref = {(o["model"], o["dataset"], o["id"]): o for o in dils.run_policy(recs, cal5, base5, "dils_full")}
    mine = {(o["model"], o["dataset"], o["id"]): o for o in run(recs, cal5, DEFAULT)}
    mism = sum(1 for k in ref if ref[k]["decision"] != mine[k]["decision"] or ref[k]["correct"] != mine[k]["correct"])
    print("decision mismatches against the engine:", mism)
    assert mism == 0, "parameterised rule does not reproduce the engine"
    summ["engine_check_mismatches"] = mism

    # ---- 1. threshold tuning on the calibration split (pooled over models)
    grid = []
    for acc in [0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90]:
        for ver in [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70]:
            if ver >= acc:
                continue
            for ov in [0.50, 0.70, 0.90, 1.01]:
                P = dict(DEFAULT, acc=acc, ver=ver, ver2=max(0.0, ver - 0.10), override=ov)
                cs = summary(run(recs, cal5, P), "calib")
                grid.append((cs["acc"], -cs["calls"], P, cs))
    grid.sort(key=lambda g: (round(g[0], 6), g[1]), reverse=True)
    best = grid[0][2]
    # cheapest setting whose calibration accuracy is within 0.5 points of the best
    cheap = min((g for g in grid if g[0] >= grid[0][0] - 0.005), key=lambda g: -g[1])[2]
    summ["tuning"] = dict(best=best, cheap=cheap, grid_size=len(grid),
                          default_calib=summary(run(recs, cal5, DEFAULT), "calib"),
                          best_calib=grid[0][3])

    # ---- 2. three samples
    k3_fields(recs, he_texts)
    cal3 = fit_cal(recs, "agreement3")
    base3 = ("cot", "sc1", "sc2", "sc3")
    grid3 = []
    for acc in [0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90]:
        for ver in [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70]:
            if ver >= acc:
                continue
            for ov in [0.50, 0.70, 0.90, 1.01]:
                P = dict(DEFAULT, acc=acc, ver=ver, ver2=max(0.0, ver - 0.10), override=ov)
                cs = summary(run(recs, cal3, P, "agreement3", base3, "sc3m"), "calib")
                grid3.append((cs["acc"], -cs["calls"], P, cs))
    grid3.sort(key=lambda g: (round(g[0], 6), g[1]), reverse=True)
    best3 = grid3[0][2]
    summ["tuning_k3"] = dict(best=best3)

    variants = {
        "DILS (5 samples, default thresholds)": run(recs, cal5, DEFAULT),
        "DILS (5 samples, tuned thresholds)": run(recs, cal5, best),
        "DILS (5 samples, tuned for cost)": run(recs, cal5, cheap),
        "DILS-3 (3 samples, default thresholds)": run(recs, cal3, DEFAULT, "agreement3", base3, "sc3m"),
        "DILS-3 (3 samples, tuned thresholds)": run(recs, cal3, best3, "agreement3", base3, "sc3m"),
    }
    test = [r for r in recs if r["split"] == "test"]
    keys = [(r["model"], r["dataset"], r["id"]) for r in test]
    sc5 = {(r["model"], r["dataset"], r["id"]): r["correct"]["sc"] for r in test}
    sc3 = {(r["model"], r["dataset"], r["id"]): r["correct"]["sc3m"] for r in test}
    cot = {(r["model"], r["dataset"], r["id"]): r["correct"]["cot"] for r in test}
    tok = {(r["model"], r["dataset"], r["id"]): r for r in test}
    sc3_tok = sum(sum(tok[k]["calls"][f"sc{i}"]["pt"] + tok[k]["calls"][f"sc{i}"]["ct"] for i in (1, 2, 3)) for k in keys) / len(keys)
    sc5_tok = sum(sum(tok[k]["calls"][f"sc{i}"]["pt"] + tok[k]["calls"][f"sc{i}"]["ct"] for i in range(1, 6)) for k in keys) / len(keys)
    rows8, rows9 = [], []
    default_k = keyed(variants["DILS (5 samples, default thresholds)"])
    for name, outs in variants.items():
        kd = keyed(outs)
        a = [kd[k]["correct"] for k in keys]
        s = summary(outs, "test")
        d_sc5 = paired(a, [sc5[k] for k in keys])
        d_sc3 = paired(a, [sc3[k] for k in keys])
        d_def = paired(a, [default_k[k]["correct"] for k in keys])
        acc_share = sum(1 for k in keys if kd[k]["decision"] == "ACCEPT") / len(keys)
        acc_acc = (sum(kd[k]["correct"] for k in keys if kd[k]["decision"] == "ACCEPT") /
                   max(1, sum(1 for k in keys if kd[k]["decision"] == "ACCEPT")))
        row = [name, len(keys), B.pct(s["acc"]), round(s["calls"], 2), round(s["tokens"]),
               B.pct(acc_share), B.pct(acc_acc), B.pct(d_def[0]), round(d_def[3], 4),
               B.pct(d_sc5[0]), f"[{B.pct(d_sc5[1])}, {B.pct(d_sc5[2])}]", round(d_sc5[3], 4),
               B.pct(d_sc3[0]), round(d_sc3[3], 4)]
        (rows9 if "DILS-3" in name else rows8).append(row)
        summ[name] = dict(zip(["n", "acc", "calls", "tokens", "accept_share", "accept_acc", "diff_vs_default",
                               "p_vs_default", "diff_vs_sc5", "ci_vs_sc5", "p_vs_sc5", "diff_vs_sc3", "p_vs_sc3"], row[1:]))
    base_rows = [["Self-consistency, 5 samples", len(keys), B.pct(sum(sc5.values()) / len(keys)), 5.0, round(sc5_tok),
                  "", "", "", "", "", "", "", "", ""],
                 ["Self-consistency, 3 samples", len(keys), B.pct(sum(sc3.values()) / len(keys)), 3.0, round(sc3_tok),
                  "", "", "", "", "", "", "", "", ""],
                 ["CoT", len(keys), B.pct(sum(cot.values()) / len(keys)), 1.0, "", "", "", "", "", "", "", "", "", ""]]
    head = ["method", "n", "acc %", "calls/item", "tokens/item", "accepted %", "acc. of accepted %",
            "vs default (pp)", "p vs default", "vs SC-5 (pp)", "95% CI vs SC-5", "p vs SC-5", "vs SC-3 (pp)", "p vs SC-3"]
    B.write("table8_tuning", head, rows8 + base_rows[:1],
            "Decision thresholds tuned on the calibration split (pooled over models) and evaluated on the test split.")
    B.write("table9_k3", head, rows9 + base_rows,
            "Confidence from 3 samples instead of 5. DILS-3 has its own calibrators, fitted on the calibration split.")
    summ["sc5_acc"], summ["sc3_acc"], summ["cot_acc"] = (B.pct(sum(sc5.values()) / len(keys)),
                                                         B.pct(sum(sc3.values()) / len(keys)),
                                                         B.pct(sum(cot.values()) / len(keys)))
    summ["tokens"] = dict(sc5=round(sc5_tok), sc3=round(sc3_tok))

    # ---- 3. selective accuracy (risk-coverage)
    curve = selective_curve
    t5 = keyed(variants["DILS (5 samples, default thresholds)"])
    t3 = keyed(variants["DILS-3 (3 samples, default thresholds)"])
    rec_by = {(r["model"], r["dataset"], r["id"]): r for r in test}
    sets = {
        "CoT answer, calibrated 5-sample confidence": ([t5[k]["conf"] for k in keys], [cot[k] for k in keys]),
        "CoT answer, calibrated 3-sample confidence": ([t3[k]["conf"] for k in keys], [cot[k] for k in keys]),
        "SC-5 answer, vote share": ([rec_by[k]["sc_votes"] for k in keys], [sc5[k] for k in keys]),
        "DILS answer, calibrated 5-sample confidence": ([t5[k]["conf"] for k in keys], [t5[k]["correct"] for k in keys]),
    }
    rows10, curves = [], {}
    rng = random.Random(0)
    for name, (sc, y) in sets.items():
        acc, aurc, at = curve(sc, y)
        curves[name] = acc
        rows10.append([name, len(y), B.pct(at[0.25]), B.pct(at[0.5]), B.pct(at[0.75]), B.pct(at[1.0]), round(aurc, 4)])
        summ["selective|" + name] = dict(at25=B.pct(at[0.25]), at50=B.pct(at[0.5]), at75=B.pct(at[0.75]),
                                         at100=B.pct(at[1.0]), aurc=round(aurc, 4))
    B.write("table10_selective", ["answer and score", "n", "acc. at 25% coverage", "acc. at 50%", "acc. at 75%",
                                  "acc. at 100%", "AURC"], rows10,
            "Selective accuracy on the pooled test items: only the most confident share of items is released. "
            "AURC is the area under the risk-coverage curve (lower is better).")
    (ROOT / "results" / "extra_summary.json").write_text(json.dumps(summ, indent=1), encoding="utf8")
    json.dump({k: v for k, v in curves.items()}, open(ROOT / "results" / "selective_curves.json", "w"))
    print(json.dumps(summ, indent=1)[:4000])


if __name__ == "__main__":
    main()
