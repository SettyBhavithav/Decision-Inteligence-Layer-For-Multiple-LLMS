import json
import os

print("=== COST & LATENCY AUDIT ===")

# 1. Check real_life_evaluation results
r_path = "real_life_evaluation/results/results_real.json"
if os.path.exists(r_path):
    with open(r_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    print("\n--- Real Life Evaluation Configurations ---")
    for k, v in data.items():
        if isinstance(v, dict) and "latency" in v:
            lat = v.get("latency")
            cost = v.get("cost")
            sr = v.get("success_rate")
            print(f"{k}: Latency = {lat:.3f}s | Cost = ${cost:.6f} | Success = {sr*100:.1f}%")

# 2. Check FINAL_RESULTS.json suite latency
f_path = "FINAL_RESULTS.json"
if os.path.exists(f_path):
    with open(f_path, "r", encoding="utf-8") as f:
        fdata = json.load(f)
    print("\n--- FINAL_RESULTS.json Suites ---")
    for sname, sdata in fdata.get("suite_breakdown", {}).items():
        print(f"{sname}: Mean Latency = {sdata.get('mean_latency_sec'):.2f}s | Acc = {sdata.get('accuracy_pct')}")

# 3. Check comparative sweep durations
sw_path = "experiments/real_comparative_sweep_results.json"
if os.path.exists(sw_path):
    with open(sw_path, "r", encoding="utf-8") as f:
        swdata = json.load(f)
    print("\n--- Comparative Multi-Agent Baselines Duration ---")
    for sys_name, stats in swdata.get("summary_statistics", {}).items():
        print(f"{sys_name}: Latency = {stats.get('avg_duration_s'):.2f}s | Score = {stats.get('mean'):.2f}%")
