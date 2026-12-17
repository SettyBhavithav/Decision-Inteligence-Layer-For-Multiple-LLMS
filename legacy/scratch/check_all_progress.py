import glob
import json
import os

for suite in ["homogeneous_llama11b", "homogeneous_nemotron30b", "heterogeneous_mixed"]:
    print(f"=== Suite: {suite} ===")
    suite_dir = os.path.join("Datasets of previouspaper", "results", "real_external_validation", suite)
    if os.path.exists(suite_dir):
        for b in ["gsm8k", "hotpotqa", "humaneval", "mmlu"]:
            f_base = os.path.join(suite_dir, f"{b}_baseline.json")
            f_dils = os.path.join(suite_dir, f"{b}_dils.json")
            f_chk = os.path.join(suite_dir, f"{b}_checkpoint.json")
            if os.path.exists(f_dils):
                with open(f_dils, "r") as f:
                    d = json.load(f)
                with open(f_base, "r") as f:
                    base = json.load(f)
                b_pass = sum(1 for x in base if x["correct"])
                d_pass = sum(1 for x in d if x["correct"])
                pct_b = b_pass / len(d) * 100
                pct_d = d_pass / len(d) * 100
                print(f"  {b.upper():10s}: COMPLETED ({len(d)} tasks) | Base: {b_pass:2d}/{len(d)} ({pct_b:4.1f}%) | DILS: {d_pass:2d}/{len(d)} ({pct_d:4.1f}%) | Delta: {d_pass-b_pass:+d}")
            elif os.path.exists(f_chk):
                with open(f_chk, "r") as f:
                    chk = json.load(f)
                count = len(chk.get("dils", []))
                print(f"  {b.upper():10s}: IN-PROGRESS ({count} tasks saved in checkpoint)")
            else:
                print(f"  {b.upper():10s}: NOT STARTED")
