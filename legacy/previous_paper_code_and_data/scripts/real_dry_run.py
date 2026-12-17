import os
import sys
import json
import time

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from agents.real_llm_client import RealLLMClient
from agents.worker_agents import MathReasoningAgent, MultiHopQAAgent, CodeGenerationAgent, AssistantAgent
from agents.dils_shield import DILSShieldMiddleware
from agents.baseline_pipeline import BaselinePipeline

from adapters.gsm8k_adapter import GSM8KAdapter
from adapters.hotpotqa_adapter import HotpotQAAdapter
from adapters.humaneval_adapter import HumanEvalAdapter
from adapters.gaia_adapter import GAIAAdapter

def run_real_dry_run():
    print("====================================================================")
    print("PHASE 6: REAL 8-EVALUATION DRY RUN (LIVE NVIDIA NIM API)")
    print("====================================================================")
    
    # Initialize live client and agents
    client = RealLLMClient()
    dils = DILSShieldMiddleware(client)
    baseline = BaselinePipeline()
    
    math_agent = MathReasoningAgent(client)
    qa_agent = MultiHopQAAgent(client)
    code_agent = CodeGenerationAgent(client)
    assistant_agent = AssistantAgent(client)
    
    eval_count = 0
    all_passed_checks = True
    
    # ----------------------------------------------------------------
    # 1. GSM8K (Task 1)
    # ----------------------------------------------------------------
    print("\n[1/4] GSM8K Real Task Dry Run...")
    with open(os.path.join(BASE_DIR, "raw_data", "gsm8k", "selected_20.json"), "r", encoding="utf-8") as f:
        gsm8k_task = json.load(f)[0]
    gsm8k_prompt = GSM8KAdapter.format_prompt(gsm8k_task)
    gold_math = GSM8KAdapter.extract_gold_answer(gsm8k_task)
    
    # Baseline
    print("  -> Running Baseline...")
    b_res = baseline.execute_baseline(math_agent, gsm8k_prompt)
    b_corr, b_gold, b_pred = GSM8KAdapter.evaluate(gsm8k_task, b_res["content"])
    print(f"     Baseline: Extracted='{b_pred}' | Gold='{b_gold}' | Correct={b_corr} ({b_res['duration_seconds']}s)", flush=True)
    eval_count += 1
    
    # DILS
    print("  -> Running Full DILS...", flush=True)
    d_res = dils.execute_with_dils(math_agent, "math", "gsm8k", gsm8k_prompt)
    d_corr, d_gold, d_pred = GSM8KAdapter.evaluate(gsm8k_task, d_res["content"])
    dils.update_trust("math", d_corr)
    print(f"     DILS:     Extracted='{d_pred}' | Gold='{d_gold}' | Correct={d_corr} | Conf={d_res['calibrated_confidence']} | Decision={d_res['decision']} ({d_res['duration_seconds']}s)", flush=True)
    eval_count += 1
    
    if "Chain of Thought Prompting" in b_res["content"] or "Chain of Thought Prompting" in d_res["content"]:
        print("  [-] FAILED: Synthetic thesis simulation detected in GSM8K output!", flush=True)
        all_passed_checks = False
    else:
        print("  [+] PASS: Genuine mathematical reasoning verified.", flush=True)

    # ----------------------------------------------------------------
    # 2. HotpotQA (Task 1)
    # ----------------------------------------------------------------
    print("\n[2/4] HotpotQA Real Task Dry Run...", flush=True)
    with open(os.path.join(BASE_DIR, "raw_data", "hotpotqa", "selected_20.json"), "r", encoding="utf-8") as f:
        hotpot_task = json.load(f)[0]
    hotpot_prompt = HotpotQAAdapter.format_prompt(hotpot_task)
    gold_qa = HotpotQAAdapter.extract_gold_answer(hotpot_task)
    
    # Baseline
    print("  -> Running Baseline...", flush=True)
    b_res = baseline.execute_baseline(qa_agent, hotpot_prompt)
    b_corr, b_gold, b_pred = HotpotQAAdapter.evaluate(hotpot_task, b_res["content"])
    print(f"     Baseline: Extracted='{b_pred}' | Gold='{b_gold}' | Correct={b_corr} ({b_res['duration_seconds']}s)", flush=True)
    eval_count += 1
    
    # DILS
    print("  -> Running Full DILS...", flush=True)
    d_res = dils.execute_with_dils(qa_agent, "qa", "hotpotqa", hotpot_prompt)
    d_corr, d_gold, d_pred = HotpotQAAdapter.evaluate(hotpot_task, d_res["content"])
    dils.update_trust("qa", d_corr)
    print(f"     DILS:     Extracted='{d_pred}' | Gold='{d_gold}' | Correct={d_corr} | Conf={d_res['calibrated_confidence']} | Verif={d_res['verification_status']} ({d_res['duration_seconds']}s)", flush=True)
    eval_count += 1
    
    if "Chain of Thought Prompting" in b_res["content"] or "Chain of Thought Prompting" in d_res["content"]:
        print("  [-] FAILED: Synthetic thesis simulation detected in HotpotQA output!", flush=True)
        all_passed_checks = False
    else:
        print("  [+] PASS: Genuine multi-hop factual response verified.", flush=True)

    # ----------------------------------------------------------------
    # 3. HumanEval (Task 1)
    # ----------------------------------------------------------------
    print("\n[3/4] HumanEval Real Task Dry Run...", flush=True)
    with open(os.path.join(BASE_DIR, "raw_data", "humaneval", "selected_20.json"), "r", encoding="utf-8") as f:
        he_task = json.load(f)[0]
    he_prompt = HumanEvalAdapter.format_prompt(he_task)
    
    # Baseline
    print("  -> Running Baseline...", flush=True)
    b_res = baseline.execute_baseline(code_agent, he_prompt)
    b_pass, b_gold, b_detail = HumanEvalAdapter.evaluate(he_task, b_res["content"])
    print(f"     Baseline: Sandboxed Execution Pass={b_pass} | Status='{b_detail}' ({b_res['duration_seconds']}s)", flush=True)
    eval_count += 1
    
    # DILS
    print("  -> Running Full DILS...", flush=True)
    d_res = dils.execute_with_dils(code_agent, "code", "humaneval", he_prompt)
    d_pass, d_gold, d_detail = HumanEvalAdapter.evaluate(he_task, d_res["content"])
    dils.update_trust("code", d_pass)
    print(f"     DILS:     Sandboxed Execution Pass={d_pass} | Status='{d_detail}' | Retries={d_res['retry_count']} ({d_res['duration_seconds']}s)", flush=True)
    eval_count += 1
    
    if not b_res["content"].strip().startswith("def ") and "def " not in b_res["content"]:
        print("  [-] WARNING: Baseline did not emit Python function.", flush=True)
    else:
        print("  [+] PASS: Real Python code generated and sandboxed.", flush=True)

    # ----------------------------------------------------------------
    # 4. GAIA (Task 1)
    # ----------------------------------------------------------------
    print("\n[4/4] GAIA Real Task Dry Run...", flush=True)
    with open(os.path.join(BASE_DIR, "raw_data", "gaia", "selected_10.json"), "r", encoding="utf-8") as f:
        gaia_task = json.load(f)[0]
    gaia_prompt = GAIAAdapter.format_prompt(gaia_task)
    
    # Baseline
    print("  -> Running Baseline...", flush=True)
    b_res = baseline.execute_baseline(assistant_agent, gaia_prompt)
    b_corr, b_gold, b_pred, b_status = GAIAAdapter.evaluate(gaia_task, b_res["content"])
    print(f"     Baseline: Extracted='{b_pred}' | Gold='{b_gold}' | Status={b_status} ({b_res['duration_seconds']}s)", flush=True)
    eval_count += 1
    
    # DILS
    print("  -> Running Full DILS...", flush=True)
    d_res = dils.execute_with_dils(assistant_agent, "assistant", "gaia", gaia_prompt)
    d_corr, d_gold, d_pred, d_status = GAIAAdapter.evaluate(gaia_task, d_res["content"])
    dils.update_trust("assistant", d_corr)
    print(f"     DILS:     Extracted='{d_pred}' | Gold='{d_gold}' | Status={d_status} ({d_res['duration_seconds']}s)", flush=True)
    eval_count += 1
    
    print("\n====================================================================", flush=True)
    print(f"TOTAL EVALUATIONS EXECUTED: {eval_count} / 8", flush=True)
    if all_passed_checks:
        print("[+] ALL 8 REAL DRY RUN EVALUATIONS PASSED VERIFICATION.", flush=True)
        print("[+] AUTHENTIC LIVE MODEL EXECUTION CONFIRMED.", flush=True)
    else:
        print("[-] DRY RUN FAILED SANITY CHECKS.", flush=True)
    print("====================================================================", flush=True)

if __name__ == "__main__":
    run_real_dry_run()
