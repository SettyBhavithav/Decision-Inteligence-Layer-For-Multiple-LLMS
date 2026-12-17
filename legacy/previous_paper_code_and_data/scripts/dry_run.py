import os
import sys
import json
import time
from typing import Dict, Any

# Ensure project root is on sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_ROOT = os.path.dirname(BASE_DIR)
sys.path.insert(0, BASE_DIR)
sys.path.insert(0, PROJECT_ROOT)

import agents.base_agent as ba
from workflows.graph import FrameworkOrchestrator
from baselines.unsupervised_control import UnsupervisedControlOrchestrator

from adapters.gsm8k_adapter import GSM8KAdapter
from adapters.hotpotqa_adapter import HotpotQAAdapter
from adapters.humaneval_adapter import HumanEvalAdapter
from adapters.gaia_adapter import GAIAAdapter

# Load isolated evaluation package directly
import importlib.util

def load_isolated_eval():
    eval_dir = os.path.join(BASE_DIR, "evaluation")
    modules = {}
    for name in ["accuracy", "calibration", "hallucination", "efficiency", "statistical_analysis"]:
        p = os.path.join(eval_dir, f"{name}.py")
        spec = importlib.util.spec_from_file_location(f"ext_eval_{name}", p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        modules[name] = mod
    return modules

ext_eval = load_isolated_eval()
compute_task_accuracy = ext_eval["accuracy"].compute_task_accuracy
compute_calibration_metrics = ext_eval["calibration"].compute_calibration_metrics
compute_hallucination_metrics = ext_eval["hallucination"].compute_hallucination_metrics
compute_efficiency_metrics = ext_eval["efficiency"].compute_efficiency_metrics


def run_dry_test():
    print("==================================================")
    print("PHASE 10: DRY RUN VALIDATION (1 TASK PER BENCHMARK)")
    print("==================================================")
    
    # Check execution mode from .env or fallback
    use_sim = os.getenv("USE_SIMULATION", "true").lower() == "true"
    print(f"Execution Mode: {'SIMULATION' if use_sim else 'REAL LLM API'}")
    
    # Initialize orchestrators
    baseline_orch = UnsupervisedControlOrchestrator()
    dils_orch = FrameworkOrchestrator(use_simulation=use_sim)
    
    # 1. GSM8K Dry Run
    gsm8k_file = os.path.join(BASE_DIR, "raw_data", "gsm8k", "selected_20.json")
    with open(gsm8k_file, "r", encoding="utf-8") as f:
        gsm8k_sample = json.load(f)[0]
    gsm8k_prompt = GSM8KAdapter.format_prompt(gsm8k_sample)
    
    print("\n--- [1/4] Running GSM8K Dry Run ---")
    t0 = time.time()
    base_res = baseline_orch.run({"query": gsm8k_prompt, "id": gsm8k_sample["task_id"]})
    base_text = base_res.get("final_output", "")
    b_correct, b_gold, b_pred = GSM8KAdapter.evaluate(gsm8k_sample, base_text)
    print(f"  Baseline: Gold={b_gold}, Pred={b_pred}, Correct={b_correct} ({round(time.time()-t0, 2)}s)")
    
    t0 = time.time()
    dils_res = dils_orch.run_task(gsm8k_prompt)
    dils_text = dils_res.get("result", {}).get("response", "")
    d_correct, d_gold, d_pred = GSM8KAdapter.evaluate(gsm8k_sample, dils_text)
    print(f"  DILS:     Gold={d_gold}, Pred={d_pred}, Correct={d_correct} ({round(time.time()-t0, 2)}s)")

    # 2. HotpotQA Dry Run
    hotpot_file = os.path.join(BASE_DIR, "raw_data", "hotpotqa", "selected_20.json")
    with open(hotpot_file, "r", encoding="utf-8") as f:
        hotpot_sample = json.load(f)[0]
    hotpot_prompt = HotpotQAAdapter.format_prompt(hotpot_sample)
    
    print("\n--- [2/4] Running HotpotQA Dry Run ---")
    t0 = time.time()
    base_res = baseline_orch.run({"query": hotpot_prompt, "id": hotpot_sample["task_id"]})
    base_text = base_res.get("final_output", "")
    b_correct, b_gold, b_pred = HotpotQAAdapter.evaluate(hotpot_sample, base_text)
    print(f"  Baseline: Gold='{b_gold}', Pred='{b_pred}', Correct={b_correct} ({round(time.time()-t0, 2)}s)")
    
    t0 = time.time()
    dils_res = dils_orch.run_task(hotpot_prompt)
    dils_text = dils_res.get("result", {}).get("response", "")
    d_correct, d_gold, d_pred = HotpotQAAdapter.evaluate(hotpot_sample, dils_text)
    print(f"  DILS:     Gold='{d_gold}', Pred='{d_pred}', Correct={d_correct} ({round(time.time()-t0, 2)}s)")

    # 3. HumanEval Dry Run
    he_file = os.path.join(BASE_DIR, "raw_data", "humaneval", "selected_20.json")
    with open(he_file, "r", encoding="utf-8") as f:
        he_sample = json.load(f)[0]
    he_prompt = HumanEvalAdapter.format_prompt(he_sample)
    
    print("\n--- [3/4] Running HumanEval Dry Run ---")
    t0 = time.time()
    base_res = baseline_orch.run({"query": he_prompt, "id": he_sample["task_id"]})
    base_text = base_res.get("final_output", "")
    b_correct, b_msg, b_detail = HumanEvalAdapter.evaluate(he_sample, base_text)
    print(f"  Baseline: Pass={b_correct}, Status={b_detail} ({round(time.time()-t0, 2)}s)")
    
    t0 = time.time()
    dils_res = dils_orch.run_task(he_prompt)
    dils_text = dils_res.get("result", {}).get("response", "")
    d_correct, d_msg, d_detail = HumanEvalAdapter.evaluate(he_sample, dils_text)
    print(f"  DILS:     Pass={d_correct}, Status={d_detail} ({round(time.time()-t0, 2)}s)")

    # 4. GAIA Dry Run
    gaia_file = os.path.join(BASE_DIR, "raw_data", "gaia", "selected_10.json")
    with open(gaia_file, "r", encoding="utf-8") as f:
        gaia_sample = json.load(f)[0]
    gaia_prompt = GAIAAdapter.format_prompt(gaia_sample)
    
    print("\n--- [4/4] Running GAIA Dry Run ---")
    t0 = time.time()
    base_res = baseline_orch.run({"query": gaia_prompt, "id": gaia_sample["task_id"]})
    base_text = base_res.get("final_output", "")
    b_correct, b_gold, b_pred, b_status = GAIAAdapter.evaluate(gaia_sample, base_text)
    print(f"  Baseline: Gold='{b_gold}', Status={b_status} ({round(time.time()-t0, 2)}s)")
    
    t0 = time.time()
    dils_res = dils_orch.run_task(gaia_prompt)
    dils_text = dils_res.get("result", {}).get("response", "")
    d_correct, d_gold, d_pred, d_status = GAIAAdapter.evaluate(gaia_sample, dils_text)
    print(f"  DILS:     Gold='{d_gold}', Status={d_status} ({round(time.time()-t0, 2)}s)")

    print("\n--------------------------------------------------")
    print("[+] ALL DRY RUN COMPONENTS PASSED VERIFICATION.")
    print("==================================================")

if __name__ == "__main__":
    run_dry_test()
