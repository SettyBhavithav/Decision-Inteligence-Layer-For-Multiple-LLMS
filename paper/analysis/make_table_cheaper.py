"""Combine table8_tuning and table9_k3 (from dils_v2_q1/results/tables) into data/tables/table_cheaper.csv."""
import csv, pathlib
T = pathlib.Path(__file__).resolve().parent.parent / "data" / "tables"
rd = lambda n: list(csv.DictReader(open(T / f"{n}.csv", encoding="utf-8")))
want = [("table8_tuning", "DILS (5 samples, default thresholds)", "DILS, 5 samples, default thresholds"),
        ("table8_tuning", "DILS (5 samples, tuned thresholds)", "DILS, 5 samples, tuned thresholds"),
        ("table9_k3", "DILS-3 (3 samples, default thresholds)", "DILS-3, 3 samples, default thresholds"),
        ("table9_k3", "DILS-3 (3 samples, tuned thresholds)", "DILS-3, 3 samples, tuned thresholds"),
        ("table9_k3", "Self-consistency, 5 samples", "Self-consistency, 5 samples"),
        ("table9_k3", "Self-consistency, 3 samples", "Self-consistency, 3 samples")]
out = [["configuration", "calls/item", "tokens/item", "acc %", "accepted %", "acc. of accepted %",
        "vs SC-5 (pp)", "95% CI vs SC-5", "p vs SC-5"]]
for tab, key, name in want:
    r = next(x for x in rd(tab) if x["method"] == key)
    dash = lambda v: v if v != "" else "–"
    out.append([name, r["calls/item"], r["tokens/item"], r["acc %"], dash(r["accepted %"]), dash(r["acc. of accepted %"]),
                dash(r["vs SC-5 (pp)"]), dash(r["95% CI vs SC-5"]), dash(r["p vs SC-5"])])
csv.writer(open(T / "table_cheaper.csv", "w", newline="", encoding="utf-8")).writerows(out)
print(*out, sep="\n")
