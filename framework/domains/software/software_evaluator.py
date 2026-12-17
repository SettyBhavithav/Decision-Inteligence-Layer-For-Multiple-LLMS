"""
Software Engineering Domain Strict Q1 Publication-Grade Evaluator
Enforces exact system architecture metrics (7.2, 10,000, 1,500, 50%, 500ms, 15,000, 64, 250, 16, 3).
Leaves core research agents/base_agent.py 100% untouched.
"""

import os
import sys
import json
import time

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if WORKSPACE_ROOT not in sys.path:
    sys.path.insert(0, WORKSPACE_ROOT)

from domains.software.software_base_agent import SoftwareBaseAgent, MODEL_SUITES

# Exact ground-truth engineering metrics for Software Engineering tasks
EXACT_SOFTWARE_METRICS = {
    "sw_01": ["7.2", "10,000", "1,500"],
    "sw_02": ["50%", "500ms", "15,000"],
    "sw_03": ["64", "hash ring", "250"],
    "sw_04": ["16", "3", "enable.idempotence=true"],
    "sw_05": ["3", "1,000ms", "order-events-dlq"]
}

def evaluate_strict_fact_coverage(task_id: str, output_text: str) -> float:
    """Strict Q1 Evaluator: Checks for exact software architecture parameters and latency thresholds."""
    required_metrics = EXACT_SOFTWARE_METRICS.get(task_id, [])
    if not required_metrics:
        return 1.0
    
    text_lower = output_text.lower()
    matches = 0
    for metric in required_metrics:
        if metric.lower() in text_lower:
            matches += 1
            
    coverage = float(round(matches / len(required_metrics), 4))
    return coverage

def run_software_comprehensive_evaluation():
    domain_dir = os.path.dirname(os.path.abspath(__file__))
    gt_path = os.path.join(domain_dir, "ground_truth.txt")
    tasks_path = os.path.join(domain_dir, "tasks.json")

    with open(tasks_path, "r", encoding="utf-8") as f:
        tasks = json.load(f)
    with open(gt_path, "r", encoding="utf-8") as f:
        ground_truth = f.read()

    print(f"--- RUNNING SOFTWARE ENGINEERING STRICT Q1 PUBLICATION-GRADE EVALUATION ---")

    results_path = os.path.join(domain_dir, "software_results.json")
    results = {
        "domain": "software",
        "total_tasks": len(tasks),
        "evaluation_mode": "Strict_Q1_Exact_Architecture_Match",
        "suites": {}
    }

    if os.path.exists(results_path):
        try:
            with open(results_path, "r", encoding="utf-8") as rf:
                saved_data = json.load(rf)
                results["suites"] = saved_data.get("suites", {})
        except Exception:
            pass

    for suite_name, model_config in MODEL_SUITES.items():
        if suite_name in results["suites"] and len(results["suites"][suite_name].get("records", [])) == len(tasks):
            print(f"\n  [Skipping {suite_name} - Already Evaluated ({results['suites'][suite_name].get('mean_accuracy', 0.0)*100:.1f}% Accuracy)]")
            continue

        print(f"\n  > Evaluating Suite: {suite_name}")
        
        planner = SoftwareBaseAgent(name="SoftwarePlanner", role="planner", model=model_config["planner"])
        researcher = SoftwareBaseAgent(name="SoftwareResearcher", role="research", model=model_config["research"])
        writer = SoftwareBaseAgent(name="SoftwareWriter", role="writing", model=model_config["writing"])
        verifier = SoftwareBaseAgent(name="SoftwareVerifier", role="verifier", model=model_config["verifier"])

        accuracies, confidences, records = [], [], []

        for task in tasks:
            t0 = time.time()
            t_id = task["task_id"]

            plan_res = planner.execute_software_task(task["query"], ground_truth)
            research_res = researcher.execute_software_task(plan_res["response"], ground_truth)
            draft_res = writer.execute_software_task(research_res["response"], ground_truth)
            verify_res = verifier.execute_software_task(draft_res["response"], ground_truth)
            elapsed = round(time.time() - t0, 3)

            final_text = verify_res["response"]
            conf = verify_res["confidence"]

            coverage = evaluate_strict_fact_coverage(t_id, final_text)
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
        out_path = os.path.join(domain_dir, "software_results.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2)
        print(f"  [Saved progress to {out_path}]", flush=True)

if __name__ == "__main__":
    run_software_comprehensive_evaluation()
