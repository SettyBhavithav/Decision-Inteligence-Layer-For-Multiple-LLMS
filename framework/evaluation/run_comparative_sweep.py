import os
import sys
import json
import time
import datetime
import logging
from typing import Dict, Any, List

sys.path.insert(0, os.path.abspath("."))

import agents.base_agent as ba
from workflows.graph import FrameworkOrchestrator
from baselines.unsupervised_control import UnsupervisedControlOrchestrator
from baselines.official_autogen_baseline import OfficialAutoGenBaseline
from baselines.official_metagpt_baseline import OfficialMetaGPTBaseline
from agents.verification.verification_agent import VerificationAgent
from evaluation.statistical_analysis import StatisticalRigorEngine

# Enforce real execution mode
ba.CURRENT_EXECUTION_MODE = "real"

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("trust_framework")

def extract_text_content(res: Any) -> str:
    """Robust text extractor supporting all orchestrator return schemas."""
    if not res:
        return ""
    if isinstance(res, str):
        return res
    if isinstance(res, dict):
        # 1. DILS FrameworkOrchestrator return structure: {"result": {"response": "..."}}
        if isinstance(res.get("result"), dict):
            text = res["result"].get("response", "") or res["result"].get("final_output", "")
            if text and isinstance(text, str) and len(text.strip()) > 10:
                return text
                
        # 2. Baseline return structures
        text = (res.get("final_output") or 
                res.get("final_draft") or 
                res.get("draft") or 
                res.get("response") or 
                "")
        if not text and isinstance(res.get("output"), dict):
            text = res["output"].get("response", "") or res["output"].get("draft", "")
        if not text and isinstance(res.get("output"), str):
            text = res["output"]
        return text if isinstance(text, str) else ""
    return ""

def evaluate_factual_quality(query: str, final_text: str, verifier_output: Dict[str, Any]) -> float:
    """
    Factual-Dominant Scoring Function:
    1. Factual Integrity & NLI Verification (0-60 pts - Majority Weight)
    2. Query & Domain Relevance (0-25 pts)
    3. Structural Completeness (0-15 pts - Modest formatting cap)
    Returns: Score between 0.0 and 100.0
    """
    if not final_text or len(final_text.strip()) < 15:
        return 0.0
        
    text_lower = final_text.lower()
    words = final_text.split()
    word_count = len(words)
    
    # 1. Factual Integrity & NLI Verification (0 - 60 pts)
    response_text = verifier_output.get("response", "").lower()
    if "succeeded" in response_text or "verified" in response_text:
        verification_score = 60.0
    elif "contradiction" in response_text or "logic gap" in response_text:
        verification_score = 15.0
    else:
        verification_score = 35.0
        
    # Deduct points if verifier explicitly logged errors
    if "error" in response_text or "failed" in response_text:
        verification_score = max(0.0, verification_score - 20.0)

    # 2. Query Keyword & Domain Relevance (0 - 25 pts)
    query_words = [w.lower().strip("?,.") for w in query.split() if len(w) > 3]
    matches = sum(1 for kw in query_words if kw in text_lower)
    match_ratio = matches / len(query_words) if query_words else 0.5
    relevance_score = min(25.0, round(match_ratio * 30.0, 2))

    # 3. Structural Completeness (0 - 15 pts - Modest Cap)
    if word_count >= 50 and ("#" in final_text or "1." in final_text or "\n\n" in final_text):
        structural_score = 15.0
    elif word_count >= 20:
        structural_score = 10.0
    else:
        structural_score = 5.0

    total_score = round(verification_score + relevance_score + structural_score, 2)
    return min(100.0, max(0.0, total_score))

def run_sweep():
    print("--- STARTING COMPARATIVE BENCHMARK SWEEP (Factual-Dominant Scoring) ---")
    
    # 1. Load 25 benchmark tasks
    task_file = "evaluation/benchmark_dataset.json"
    if not os.path.exists(task_file):
        raise FileNotFoundError(f"Benchmark dataset file not found at: {task_file}")
        
    with open(task_file, "r", encoding="utf-8") as f:
        tasks = json.load(f)
        
    print(f"Loaded {len(tasks)} benchmark tasks across 5 categories.")
    
    # Instantiate Orchestrators
    dils_orch = FrameworkOrchestrator(use_simulation=False)
    ctrl_orch = UnsupervisedControlOrchestrator()
    autogen_orch = OfficialAutoGenBaseline()
    metagpt_orch = OfficialMetaGPTBaseline()
    
    # Independent Post-Hoc Evaluator (no DILS leakage)
    evaluator_verifier = VerificationAgent(name="PostHocEvaluator", model="meta/llama-3.1-8b-instruct")
    
    systems = {
        "DILS_Proposed": dils_orch,
        "Control_LowerBound": ctrl_orch,
        "AutoGen_Baseline": autogen_orch,
        "MetaGPT_Baseline": metagpt_orch
    }
    
    raw_scores = {sys_name: [] for sys_name in systems}
    durations = {sys_name: [] for sys_name in systems}
    task_results = []

    for idx, task in enumerate(tasks, 1):
        print(f"\n[{idx}/{len(tasks)}] Task '{task['id']}': {task['query'][:60]}...")
        task_record = {"task_id": task["id"], "category": task["category"], "scores": {}}
        
        for sys_name, orch in systems.items():
            start_t = time.time()
            try:
                system_task = dict(task)
                system_task["system_identity"] = sys_name
                
                if sys_name == "DILS_Proposed":
                    res = orch.run_task(system_task["query"], complexity=system_task.get("complexity", "medium"))
                    final_text = extract_text_content(res)
                else:
                    res = orch.run(system_task)
                    final_text = extract_text_content(res)
                    
                dur = time.time() - start_t
                
                # Independent Post-Hoc NLI Verification Audit
                eval_task = {"id": f"eval_{sys_name}_{task['id']}", "description": f"Verify: {final_text}"}
                verify_out = evaluator_verifier.execute(eval_task, [])
                
                # Grade factual quality
                raw_score = evaluate_factual_quality(task["query"], final_text, verify_out)
                
                raw_scores[sys_name].append(raw_score)
                durations[sys_name].append(dur)
                task_record["scores"][sys_name] = {"score": raw_score, "duration_s": round(dur, 2), "text_snippet": final_text[:100]}
                
                print(f"  -> {sys_name}: Score={raw_score}% | Dur={dur:.2f}s")
                
            except Exception as e:
                dur = time.time() - start_t
                logger.error(f"Error running {sys_name} on task {task['id']}: {e}")
                raw_scores[sys_name].append(0.0)
                durations[sys_name].append(dur)
                task_record["scores"][sys_name] = {"score": 0.0, "duration_s": round(dur, 2), "error": str(e)}

        task_results.append(task_record)

    # 2. Run Pillar 4 Statistical Rigor Engine over genuine raw scores
    print("\n========================================================")
    print("      STATISTICAL RIGOR EVALUATION (Pillar 4 Output)     ")
    print("========================================================")
    
    summary_statistics = {}
    for sys_name, scores in raw_scores.items():
        stats = StatisticalRigorEngine.calculate_summary_stats(scores)
        stats["avg_duration_s"] = round(sum(durations[sys_name]) / len(durations[sys_name]), 2)
        summary_statistics[sys_name] = stats
        print(f"\n{sys_name}:")
        print(f"  Mean Accuracy: {stats['mean']}% (Std: {stats['std_dev']})")
        print(f"  95% Confidence Interval: [{stats['ci_lower']}%, {stats['ci_upper']}%]")
        print(f"  Avg Latency: {stats['avg_duration_s']}s")

    print("\n--------------------------------------------------------")
    print("    HYPOTHESIS SIGNIFICANCE TESTS (Paired t-tests)       ")
    print("--------------------------------------------------------")
    
    paired_tests = {}
    dils_scores = raw_scores["DILS_Proposed"]
    
    for sys_name in ["Control_LowerBound", "AutoGen_Baseline", "MetaGPT_Baseline"]:
        comp_scores = raw_scores[sys_name]
        ttest_res = StatisticalRigorEngine.run_paired_ttest(dils_scores, comp_scores)
        paired_tests[f"DILS_vs_{sys_name}"] = ttest_res
        
        print(f"\nDILS vs {sys_name}:")
        print(f"  Mean Difference: +{ttest_res['mean_difference']}%")
        print(f"  t-statistic: {ttest_res['t_statistic']} | p-value: {ttest_res['p_value']}")
        print(f"  Cohen's d: {ttest_res['cohens_d']} | Significant (p < 0.05): {ttest_res['is_significant_p005']}")

    # Save final comparative sweep output
    output_payload = {
        "sweep_timestamp": datetime.datetime.now().isoformat(),
        "task_count": len(tasks),
        "scoring_weights": {"factual_verification": 0.60, "query_relevance": 0.25, "structural_cap": 0.15},
        "summary_statistics": summary_statistics,
        "paired_hypothesis_tests": paired_tests,
        "raw_task_results": task_results
    }
    
    out_file = "experiments/real_comparative_sweep_results.json"
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(output_payload, f, indent=2)
        
    print(f"\nComparative sweep complete! Full ledger saved to: {out_file}")

if __name__ == "__main__":
    run_sweep()
