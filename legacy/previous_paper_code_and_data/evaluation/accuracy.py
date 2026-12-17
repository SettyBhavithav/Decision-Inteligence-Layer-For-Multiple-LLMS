from typing import List, Dict, Any

def compute_task_accuracy(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Computes rigorous task accuracy distinguishing SUCCESS, INCORRECT, 
    and UNSUPPORTED_CAPABILITY.
    """
    total = len(results)
    if total == 0:
        return {"accuracy": 0.0, "total": 0, "correct": 0, "incorrect": 0, "unsupported": 0}
        
    correct = sum(1 for r in results if r.get("correct") is True)
    unsupported = sum(1 for r in results if r.get("status") == "UNSUPPORTED_CAPABILITY")
    incorrect = sum(1 for r in results if r.get("correct") is False and r.get("status") != "UNSUPPORTED_CAPABILITY")
    
    # Accuracy over evaluatable tasks
    evaluatable = total - unsupported
    acc_evaluatable = (correct / evaluatable * 100.0) if evaluatable > 0 else 0.0
    acc_total = (correct / total * 100.0)
    
    return {
        "accuracy_pct": round(acc_evaluatable, 2),
        "raw_accuracy_pct": round(acc_total, 2),
        "total_tasks": total,
        "evaluatable_tasks": evaluatable,
        "correct": correct,
        "incorrect": incorrect,
        "unsupported": unsupported
    }
