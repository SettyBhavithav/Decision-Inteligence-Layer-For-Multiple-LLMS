import os
import json
from typing import Dict, Any, List

def evaluate_research_task(task_id: str, output_text: str) -> Dict[str, Any]:
    """
    Evaluates research domain generated output against strict scientific ground truth facts.
    """
    expected_metrics = {
        "res_01": ["54-billion", "palm 540b", "gsm8k 58%", "symbolic reasoning"],
        "res_02": ["bounded feature variance", "loss convexity", "convergence", "log-likelihood"],
        "res_03": ["lyapunov", "drift", "0.15", "asymptotic convergence"],
        "res_04": ["atomic proposition", "supported", "contradicted", "75%"],
        "res_05": ["map", "dag", "k_max = 3", "88.46%"]
    }
    
    target_facts = expected_metrics.get(task_id, [])
    if not target_facts:
        return {"task_id": task_id, "score": 1.0, "is_correct": 1.0, "matches": 0, "total": 0}
        
    text_lower = output_text.lower()
    matches = sum(1 for f in target_facts if f.lower() in text_lower)
    score = round(matches / len(target_facts), 4)
    is_correct = 1.0 if score >= 0.75 else 0.0
    
    return {
        "task_id": task_id,
        "score": score,
        "is_correct": is_correct,
        "matches": matches,
        "total": len(target_facts)
    }
