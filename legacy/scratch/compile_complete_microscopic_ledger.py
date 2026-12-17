import os
import json
import glob
import numpy as np

base_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project"

# 1. Load benchmark tasks
with open(os.path.join(base_dir, "evaluation", "benchmark_dataset.json"), "r", encoding="utf-8") as f:
    bench_tasks = json.load(f)

# 2. Load domain results
domain_results = {}
for dom in ["finance", "medicine", "legal", "software"]:
    path = os.path.join(base_dir, "domains", dom, f"{dom}_results.json")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            domain_results[dom] = json.load(f)

# 3. Load final results
with open(os.path.join(base_dir, "FINAL_RESULTS.json"), "r", encoding="utf-8") as f:
    final_results = json.load(f)

# 4. Load comparative sweep
sweep_file = os.path.join(base_dir, "experiments", "real_comparative_sweep_results.json")
sweep_data = {}
if os.path.exists(sweep_file):
    with open(sweep_file, "r", encoding="utf-8") as f:
        sweep_data = json.load(f)

# 5. Load external datasets (GSM8K, HotpotQA, HumanEval)
ext_base = os.path.join(base_dir, "Datasets of previouspaper", "results", "real_external_validation")
suites = ["heterogeneous_mixed", "homogeneous_llama11b", "homogeneous_nemotron30b"]
ext_datasets = ["gsm8k", "hotpotqa", "humaneval"]

ext_results = {}
for s in suites:
    ext_results[s] = {}
    for ds in ext_datasets:
        b_path = os.path.join(ext_base, s, f"{ds}_baseline.json")
        d_path = os.path.join(ext_base, s, f"{ds}_dils.json")
        b_data, d_data = [], []
        if os.path.exists(b_path):
            with open(b_path, "r", encoding="utf-8") as f:
                b_data = json.load(f)
        if os.path.exists(d_path):
            with open(d_path, "r", encoding="utf-8") as f:
                d_data = json.load(f)
        ext_results[s][ds] = {"baseline": b_data, "dils": d_data}

print("Loaded all raw data successfully!")
print("Bench tasks:", len(bench_tasks))
print("Domain results loaded:", list(domain_results.keys()))
print("Final results keys:", list(final_results.keys()))
