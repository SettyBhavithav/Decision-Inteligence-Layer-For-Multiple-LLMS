"""
Deterministic ECE Recalculation Engine.
Reads raw predictions from domain result files and calculates Expected Calibration Error (ECE) and Brier Score.
"""

import os
import json
import numpy as np
from typing import Dict, Any, List, Tuple

def load_all_raw_domain_results() -> List[Dict[str, Any]]:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    domain_files = [
        os.path.join(base_dir, "domains", "finance", "finance_results.json"),
        os.path.join(base_dir, "domains", "medicine", "medicine_results.json"),
        os.path.join(base_dir, "domains", "legal", "legal_results.json"),
        os.path.join(base_dir, "domains", "software", "software_results.json")
    ]
    
    all_records = []
    for filepath in domain_files:
        if os.path.exists(filepath):
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
            suites = data.get("suites", {})
            for suite_name, suite_info in suites.items():
                records = suite_info.get("records", [])
                for r in records:
                    r["suite_name"] = suite_name
                    r["domain"] = data.get("domain")
                    all_records.append(r)
    return all_records

def compute_ece(records: List[Dict[str, Any]], num_bins: int = 5) -> Dict[str, Any]:
    confidences = np.array([r["confidence"] for r in records], dtype=float)
    accuracies = np.array([r["is_correct"] for r in records], dtype=float)
    
    n_samples = len(records)
    if n_samples == 0:
        return {"ece": 0.0, "brier": 0.0, "n_samples": 0}
        
    bin_boundaries = np.linspace(0.0, 1.0, num_bins + 1)
    bin_details = []
    ece = 0.0
    
    for i in range(num_bins):
        bin_lower = bin_boundaries[i]
        bin_upper = bin_boundaries[i+1]
        
        # Determine bin mask
        if i == num_bins - 1:
            in_bin = (confidences >= bin_lower) & (confidences <= bin_upper)
        else:
            in_bin = (confidences >= bin_lower) & (confidences < bin_upper)
            
        bin_count = np.sum(in_bin)
        if bin_count > 0:
            bin_acc = np.mean(accuracies[in_bin])
            bin_conf = np.mean(confidences[in_bin])
            diff = abs(bin_acc - bin_conf)
            weight = bin_count / n_samples
            contribution = weight * diff
            ece += contribution
            
            bin_details.append({
                "bin": f"[{bin_lower:.1f}, {bin_upper:.1f}]",
                "count": int(bin_count),
                "weight": float(round(weight, 4)),
                "mean_conf": float(round(bin_conf, 4)),
                "empirical_acc": float(round(bin_acc, 4)),
                "abs_diff": float(round(diff, 4)),
                "contribution": float(round(contribution, 4))
            })
        else:
            bin_details.append({
                "bin": f"[{bin_lower:.1f}, {bin_upper:.1f}]",
                "count": 0,
                "weight": 0.0,
                "mean_conf": 0.0,
                "empirical_acc": 0.0,
                "abs_diff": 0.0,
                "contribution": 0.0
            })
            
    brier_score = float(np.mean((confidences - accuracies) ** 2))
    
    return {
        "n_samples": n_samples,
        "num_bins": num_bins,
        "ece": float(round(ece, 4)),
        "brier_score": float(round(brier_score, 4)),
        "bin_details": bin_details
    }

if __name__ == "__main__":
    records = load_all_raw_domain_results()
    print(f"Loaded {len(records)} raw execution records across domains.")
    res = compute_ece(records, num_bins=5)
    print("Recalculated ECE Summary:")
    print(json.dumps(res, indent=2))
