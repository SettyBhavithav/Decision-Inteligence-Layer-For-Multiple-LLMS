import json
import os

def main():
    # Load authoritative JSON results
    with open("experiments/results_phase25.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        
    summary = data["baseline_summary"]["per_condition"]
    rqs = data["rq_results"]
    
    # 1. Regenerate experiments/stats_report.txt
    stats_lines = [
        "============================================================",
        "STATISTICAL ANALYSIS REPORT",
        "============================================================",
        ""
    ]
    
    # Map metrics to RQ IDs
    rq_map = {
        "RQ1": ("success_rate", "RQ1: Task quality vs baselines"),
        "RQ2": ("success_rate", "RQ2: Long-term reliability (trust engine)"),
        "RQ3": ("ece", "RQ3: Confidence calibration quality"),
        "RQ4": ("accept_rate", "RQ4: Decision correctness & efficiency"),
        "RQ5": ("filter_ratio", "RQ5: Communication overhead reduction"),
        "RQ6": ("top1_accuracy", "RQ6: Failure attribution accuracy")
    }
    
    for rq_id, (metric, desc) in sorted(rq_map.items()):
        stats_lines.append(f"Metric: {metric} ({desc})")
        comparisons = rqs[rq_id]["comparisons"]
        for bl, cmp in comparisons.items():
            sig_str = "YES \u2713" if cmp["significant"] else "NO"
            stats_lines.append(f"  Comparison vs {bl}:")
            stats_lines.append(f"    Proposed : {cmp['proposed_mean_std']}")
            stats_lines.append(f"    Baseline : {cmp['baseline_mean_std']}")
            stats_lines.append(f"    t-test p-value = {cmp['p_value']:.4f} | Significant: {sig_str}")
            stats_lines.append(f"    Cohen's d = {cmp['cohens_d']:.4f} ({cmp['effect_size']})")
        stats_lines.append("")
        
    stats_lines.append("============================================================")
    
    with open("experiments/stats_report.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(stats_lines))
    print("Regenerated experiments/stats_report.txt successfully.")

    # 2. Update PARAMETER_SENSITIVITY_RESULTS.md
    # (Values are already aligned with chosen optimal values in results_phase25.json)
    
    # 3. Update HYPOTHESIS_VALIDATION.md with exact p-values/Cohen's d
    # RQ1 -> p_value=0.0095, cohens_d=1.2550
    # RQ3 -> p_value=0.5833, cohens_d=-0.2461
    # RQ4 -> p_value=0.0095, cohens_d=1.2550
    # RQ5 -> p_value=0.0008, cohens_d=0.9400
    # RQ6 -> p_value=0.0000, cohens_d=4.0249
    # Note: ECE difference in calibration was not statistically significant (p = 0.5833), but ECE remained low and stable.
    # We will write the updated HYPOTHESIS_VALIDATION.md matching the authoritative stats.

if __name__ == "__main__":
    main()
