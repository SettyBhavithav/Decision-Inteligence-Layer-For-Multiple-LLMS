import numpy as np
from typing import List, Dict, Any

def compute_calibration_metrics(results: List[Dict[str, Any]], num_bins: int = 10) -> Dict[str, Any]:
    """
    Calculates Expected Calibration Error (ECE) and Brier score 
    from actual system confidences and binary outcomes.
    """
    valid_pairs = []
    for r in results:
        conf = r.get("confidence")
        corr = r.get("correct")
        if conf is not None and corr is not None:
            try:
                valid_pairs.append((float(conf), 1.0 if corr else 0.0))
            except (ValueError, TypeError):
                continue
                
    if not valid_pairs:
        return {
            "ece": None,
            "brier_score": None,
            "status": "NOT AVAILABLE (No confidence scores provided)"
        }
        
    confidences = np.array([p[0] for p in valid_pairs])
    accuracies = np.array([p[1] for p in valid_pairs])
    n = len(confidences)
    
    # Brier score: mean squared error between confidence and true label
    brier_score = float(np.mean((confidences - accuracies) ** 2))
    
    # ECE with uniform binning [0, 1]
    bin_boundaries = np.linspace(0, 1, num_bins + 1)
    ece = 0.0
    
    for i in range(num_bins):
        bin_lower = bin_boundaries[i]
        bin_upper = bin_boundaries[i + 1]
        
        # Elements in bin
        if i == num_bins - 1:
            in_bin = (confidences >= bin_lower) & (confidences <= bin_upper)
        else:
            in_bin = (confidences >= bin_lower) & (confidences < bin_upper)
            
        bin_size = np.sum(in_bin)
        if bin_size > 0:
            bin_acc = np.mean(accuracies[in_bin])
            bin_conf = np.mean(confidences[in_bin])
            ece += (bin_size / n) * np.abs(bin_acc - bin_conf)
            
    return {
        "ece": round(float(ece), 4),
        "brier_score": round(float(brier_score), 4),
        "sample_size": n,
        "status": "CALCULATED"
    }
