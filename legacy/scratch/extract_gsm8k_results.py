import json
import os

suites = [
    ("Homogeneous Llama-11B", "homogeneous_llama11b"),
    ("Homogeneous Nemotron-30B", "homogeneous_nemotron30b"),
    ("Heterogeneous Mixed Suite", "heterogeneous_mixed")
]

print("=" * 80)
print("DATASET 1: GSM8K (Grade School Math 8K - Mathematical Reasoning Benchmark)")
print("=" * 80)

for title, s in suites:
    p_b = f"Datasets of previouspaper/results/real_external_validation/{s}/gsm8k_baseline.json"
    p_d = f"Datasets of previouspaper/results/real_external_validation/{s}/gsm8k_dils.json"
    with open(p_b, "r") as fb, open(p_d, "r") as fd:
        b = json.load(fb)
        d = json.load(fd)
    
    b_correct = sum(1 for x in b if x["correct"])
    d_correct = sum(1 for x in d if x["correct"])
    b_acc = b_correct / len(b) * 100
    d_acc = d_correct / len(d) * 100
    delta = d_acc - b_acc
    
    b_tokens = sum(x.get("total_tokens", 0) for x in b) / len(b)
    d_tokens = sum(x.get("total_tokens", 0) for x in d) / len(d)
    b_lat = sum(x.get("duration_seconds", 0) for x in b) / len(b)
    d_lat = sum(x.get("duration_seconds", 0) for x in d) / len(d)
    
    print(f"\n--- {title.upper()} ---")
    print(f"  * Baseline Accuracy : {b_correct}/{len(b)} ({b_acc:.1f}%)")
    print(f"  * DILS Accuracy     : {d_correct}/{len(d)} ({d_acc:.1f}%)")
    print(f"  * Net Improvement   : +{delta:.1f}% (+{d_correct - b_correct} tasks recovered)")
    print(f"  * Latency (Avg)     : Baseline = {b_lat:.2f}s | DILS = {d_lat:.2f}s")
    print(f"  * Tokens (Avg)      : Baseline = {b_tokens:.1f} | DILS = {d_tokens:.1f}")
    
    # Task diffs
    recovered = []
    for i in range(len(b)):
        if not b[i]["correct"] and d[i]["correct"]:
            recovered.append(b[i]["task_id"])
    print(f"  * Tasks Recovered by DILS Shield: {recovered}")

# Print task-by-task table for Heterogeneous
print("\n" + "=" * 80)
print("TASK-BY-TASK BREAKDOWN: DATASET 1 (GSM8K) - HETEROGENEOUS SUITE")
print("=" * 80)
p_b = "Datasets of previouspaper/results/real_external_validation/heterogeneous_mixed/gsm8k_baseline.json"
p_d = "Datasets of previouspaper/results/real_external_validation/heterogeneous_mixed/gsm8k_dils.json"
with open(p_b, "r") as fb, open(p_d, "r") as fd:
    b = json.load(fb)
    d = json.load(fd)

for i in range(len(b)):
    tid = b[i]["task_id"]
    b_status = "PASS" if b[i]["correct"] else "FAIL"
    d_status = "PASS" if d[i]["correct"] else "FAIL"
    note = "RECOVERED (+1)" if (not b[i]["correct"] and d[i]["correct"]) else "PRESERVED"
    print(f"  Task {i+1:02d} [{tid}]: Baseline = [{b_status}] | DILS = [{d_status}] -> {note}")
