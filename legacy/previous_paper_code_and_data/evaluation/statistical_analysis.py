import math
from typing import List, Dict, Any

def compute_paired_statistics(baseline_results: List[Dict[str, Any]], dils_results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Performs paired statistical analysis (McNemar's test and contingency matrix)
    between Baseline and DILS runs on identical task instances.
    """
    # Map by task_id
    base_map = {r["task_id"]: r.get("correct", False) for r in baseline_results}
    dils_map = {r["task_id"]: r.get("correct", False) for r in dils_results}
    
    common_ids = [tid for tid in base_map if tid in dils_map]
    n = len(common_ids)
    if n == 0:
        return {"status": "NO COMMON TASKS"}
        
    # Contingency table:
    # a: Both correct
    # b: Baseline correct, DILS incorrect
    # c: Baseline incorrect, DILS correct
    # d: Both incorrect
    a = sum(1 for tid in common_ids if base_map[tid] and dils_map[tid])
    b = sum(1 for tid in common_ids if base_map[tid] and not dils_map[tid])
    c = sum(1 for tid in common_ids if not base_map[tid] and dils_map[tid])
    d = sum(1 for tid in common_ids if not base_map[tid] and not dils_map[tid])
    
    # McNemar's test with continuity correction
    # chi2 = (|b - c| - 1)^2 / (b + c)
    discordant = b + c
    if discordant > 0:
        chi2 = ((abs(b - c) - 1.0) ** 2) / discordant
        # Approximate p-value from chi2 distribution (df=1)
        # Using complementary error function approximation
        p_val = math.erfc(math.sqrt(chi2 / 2.0))
    else:
        chi2 = 0.0
        p_val = 1.0
        
    return {
        "paired_sample_size": n,
        "contingency_matrix": {
            "both_correct": a,
            "baseline_only": b,
            "dils_only": c,
            "both_incorrect": d
        },
        "mcnemar_chi2": round(float(chi2), 4),
        "mcnemar_p_value": round(float(p_val), 4),
        "statistically_significant_05": p_val < 0.05,
        "note": "Secondary external benchmark validation sample size limitation applies."
    }
