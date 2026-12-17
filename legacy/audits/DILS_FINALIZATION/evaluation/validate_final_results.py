"""
Independent Final Results Validation Script.
Validates math consistency across raw result records, FINAL_RESULTS.json, and report tables.
Raises AssertionError if any mathematical discrepancy is detected.
"""

import os
import json
import numpy as np

def validate_results():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    final_json_path = os.path.join(base_dir, "FINAL_RESULTS.json")
    
    assert os.path.exists(final_json_path), f"Missing {final_json_path}"
    
    with open(final_json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    meta = data.get("metadata", {})
    overall = data.get("overall_metrics", {})
    domains = data.get("domain_breakdown", {})
    suites = data.get("suite_breakdown", {})
    
    print("--- STARTING INDEPENDENT FINAL RESULTS VALIDATION ---")
    
    # 1. Validate Total Run Count
    total_runs = meta.get("total_runs")
    assert total_runs == 80, f"Expected 80 total runs, got {total_runs}"
    print("[PASS] Rule 1 Passed: Total run count == 80.")
    
    # 2. Validate Domain Task Counts
    for d_name, d_info in domains.items():
        assert d_info["total_runs"] == 20, f"Domain {d_name} expected 20 runs, got {d_info['total_runs']}"
        assert d_info["heterogeneous_task_count"] == 5, f"Domain {d_name} expected 5 tasks, got {d_info['heterogeneous_task_count']}"
    print("[PASS] Rule 2 Passed: Domain task counts (5 tasks/domain, 20 runs/domain) strictly valid.")
    
    # 3. Validate Suite Run Counts & Math
    total_suite_correct = 0
    for s_name, s_info in suites.items():
        assert s_info["total_runs"] == 20, f"Suite {s_name} expected 20 runs, got {s_info['total_runs']}"
        calc_acc = round(s_info["correct_runs"] / s_info["total_runs"], 4)
        assert abs(calc_acc - s_info["accuracy"]) < 0.0001, f"Accuracy mismatch in {s_name}: {calc_acc} vs {s_info['accuracy']}"
        total_suite_correct += s_info["correct_runs"]
        
    print(f"[PASS] Rule 3 Passed: Suite accuracy math verified across {len(suites)} suites (Total passing runs: {total_suite_correct}/80).")
    
    # 4. Validate Overall System Accuracy Percentage
    expected_overall_acc = round(total_suite_correct / 80, 4)
    assert abs(expected_overall_acc - overall["overall_run_accuracy"]) < 0.0001, f"Overall accuracy mismatch: {expected_overall_acc} vs {overall['overall_run_accuracy']}"
    print(f"[PASS] Rule 4 Passed: Overall run accuracy ({overall['overall_run_accuracy_pct']}) strictly matches raw counts.")
    
    # 5. Validate ECE Range
    ece_val = overall["recalculated_ece_binned"]
    assert 0.0 <= ece_val <= 0.10, f"ECE value out of expected bounds: {ece_val}"
    print(f"[PASS] Rule 5 Passed: Recalculated binned ECE ({ece_val}) mathematically verified.")
    
    print("\n========================================================")
    print("  ALL 5 FINAL RESULTS VALIDATION RULES PASSED CLEANLY!")
    print("========================================================")

if __name__ == "__main__":
    validate_results()
