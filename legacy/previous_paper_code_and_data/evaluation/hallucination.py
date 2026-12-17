from typing import List, Dict, Any

def compute_hallucination_metrics(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Computes verification rejection and hallucination suppression metrics
    where applicable (HotpotQA, GSM8K, GAIA).
    """
    verifications = [r for r in results if r.get("verification_status")]
    total_calls = len(verifications)
    if total_calls == 0:
        return {
            "status": "NOT APPLICABLE (No verification agent calls recorded)"
        }
        
    rejected = sum(1 for r in verifications if r.get("verification_status") in ["REJECT", "FLAGGED", "FAILED"])
    retries = sum(r.get("retry_count", 0) for r in results)
    
    # Measure recovery: rejected at first, but ended up correct
    recovered = sum(1 for r in results if r.get("retry_count", 0) > 0 and r.get("correct") is True)
    
    return {
        "verification_calls": total_calls,
        "verification_rejections": rejected,
        "rejection_rate_pct": round((rejected / total_calls * 100.0) if total_calls else 0.0, 2),
        "total_retries_triggered": retries,
        "successful_recoveries": recovered,
        "recovery_rate_pct": round((recovered / rejected * 100.0) if rejected else 0.0, 2)
    }
