import os
import shutil

base_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project"
final_dir = os.path.join(base_dir, "FINAL_EVALUATION")

# Subdirectories
subdirs = ["benchmark", "ground_truth", "configs", "raw_results", "processed_results", "evaluation", "statistics", "plots", "tables", "logs"]
for sd in subdirs:
    os.makedirs(os.path.join(final_dir, sd), exist_ok=True)

# Copy files
domains = ["finance", "medicine", "legal", "software"]

for d in domains:
    t_src = os.path.join(base_dir, "domains", d, "tasks.json")
    if os.path.exists(t_src):
        shutil.copy(t_src, os.path.join(final_dir, "benchmark", f"{d}_tasks.json"))
        
    gt_src = os.path.join(base_dir, "domains", d, "ground_truth.txt")
    if os.path.exists(gt_src):
        shutil.copy(gt_src, os.path.join(final_dir, "ground_truth", f"{d}_ground_truth.txt"))
        
    r_src = os.path.join(base_dir, "domains", d, f"{d}_results.json")
    if os.path.exists(r_src):
        shutil.copy(r_src, os.path.join(final_dir, "raw_results", f"{d}_results.json"))

# Copy configs
cfg_src = os.path.join(base_dir, "config", "model_config.json")
if os.path.exists(cfg_src):
    shutil.copy(cfg_src, os.path.join(final_dir, "configs", "model_config.json"))

# Copy evaluation scripts
for eval_script in ["strict_claim_evaluator.py", "recalculate_ece.py"]:
    es_src = os.path.join(base_dir, "evaluation", eval_script)
    if os.path.exists(es_src):
        shutil.copy(es_src, os.path.join(final_dir, "evaluation", eval_script))

# Copy statistics
stat_src = os.path.join(base_dir, "evaluation", "statistical_analysis.py")
if os.path.exists(stat_src):
    shutil.copy(stat_src, os.path.join(final_dir, "statistics", "statistical_analysis.py"))

# Copy logs
tele_src = os.path.join(base_dir, "experiments", "api_telemetry_ledger.json")
if os.path.exists(tele_src):
    shutil.copy(tele_src, os.path.join(final_dir, "logs", "api_telemetry_ledger.json"))

print("FINAL_EVALUATION directory successfully populated with all raw assets.")
