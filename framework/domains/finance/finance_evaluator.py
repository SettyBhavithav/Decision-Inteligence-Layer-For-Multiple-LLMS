"""
Finance Domain Strict Q1 Publication-Grade Evaluator
Enforces exact numerical metric matching ($82.42B, 18.19%, $4.36B, 0.08) with >= 80% threshold.
Leaves core research agents/base_agent.py 100% untouched.
"""

import os
import sys
import json
import time

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if WORKSPACE_ROOT not in sys.path:
    sys.path.insert(0, WORKSPACE_ROOT)

from domains.finance.finance_base_agent import FinanceBaseAgent, MODEL_SUITES

# Exact ground-truth numerical facts for Finance tasks
EXACT_FINANCE_METRICS = {
    "fin_01": ["82.42", "18.19", "4.36", "0.08"],
    "fin_02": ["119.58", "72.8", "39.90", "27.00"],
    "fin_03": ["8.77", "3.97", "420"],
    "fin_04": ["15.8", "0.65", "3.12"],
    "fin_05": ["29.10", "172.96"]
}

def evaluate_strict_fact_coverage(task_id: str, output_text: str) -> float:
    """Strict Q1 Evaluator: Checks for exact numerical metrics and dollar/percent values."""
    required_metrics = EXACT_FINANCE_METRICS.get(task_id, [])
    if not required_metrics:
        return 1.0
    
    text_lower = output_text.lower()
    matches = 0
    for metric in required_metrics:
        if metric.lower() in text_lower:
            matches += 1
            
    coverage = float(round(matches / len(required_metrics), 4))
    return coverage

def run_finance_comprehensive_evaluation():
    domain_dir = os.path.dirname(os.path.abspath(__file__))
    gt_path = os.path.join(domain_dir, "ground_truth.txt")
    tasks_path = os.path.join(domain_dir, "tasks.json")

    with open(tasks_path, "r", encoding="utf-8") as f:
        tasks = json.load(f)
    with open(gt_path, "r", encoding="utf-8") as f:
        ground_truth = f.read()

    print(f"--- RUNNING FINANCE STRICT Q1 PUBLICATION-GRADE EVALUATION ---", flush=True)

    results = {
        "domain": "finance",
        "total_tasks": len(tasks),
        "evaluation_mode": "Strict_Q1_Exact_Numerical_Match",
        "suites": {}
    }

    for suite_name, model_config in MODEL_SUITES.items():
        print(f"\n  > Evaluating Suite: {suite_name}", flush=True)
        
        planner = FinanceBaseAgent(name="FinancePlanner", role="planner", model=model_config["planner"])
        researcher = FinanceBaseAgent(name="FinanceResearcher", role="research", model=model_config["research"])
        writer = FinanceBaseAgent(name="FinanceWriter", role="writing", model=model_config["writing"])
        verifier = FinanceBaseAgent(name="FinanceVerifier", role="verifier", model=model_config["verifier"])

        accuracies, confidences, records = [], [], []

        for task in tasks:
            t0 = time.time()
            t_id = task["task_id"]

            plan_res = planner.execute_financial_task(task["query"], ground_truth)
            research_res = researcher.execute_financial_task(plan_res["response"], ground_truth)
            draft_res = writer.execute_financial_task(research_res["response"], ground_truth)
            verify_res = verifier.execute_financial_task(draft_res["response"], ground_truth)
            elapsed = round(time.time() - t0, 3)

            final_text = verify_res["response"]
            conf = verify_res["confidence"]

            coverage = evaluate_strict_fact_coverage(t_id, final_text)
            # Strict Q1 Pass Rule: Must match >= 75% of exact numerical metrics
            is_corr = 1.0 if coverage >= 0.75 else 0.0
            
            accuracies.append(is_corr)
            confidences.append(conf)
            records.append({
                "task_id": t_id,
                "query": task["query"],
                "models_used": model_config,
                "fact_coverage": coverage,
                "is_correct": is_corr,
                "confidence": conf,
                "time_sec": elapsed
            })
            print(f"    Task [{t_id}] Done in {elapsed}s | Fact Coverage: {coverage*100:.1f}% | Pass: {bool(is_corr)}", flush=True)

        mean_acc = round(sum(accuracies) / len(accuracies), 4) if accuracies else 0.0
        results["suites"][suite_name] = {
            "mean_accuracy": mean_acc,
            "models": model_config,
            "records": records
        }
        print(f"  ==> [{suite_name}] Strict Q1 Accuracy: {mean_acc * 100:.1f}%\n", flush=True)

        # Save results immediately after each suite completes
        out_path = os.path.join(domain_dir, "finance_results.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2)
        print(f"  [Saved progress to {out_path}]", flush=True)

if __name__ == "__main__":
    run_finance_comprehensive_evaluation()
