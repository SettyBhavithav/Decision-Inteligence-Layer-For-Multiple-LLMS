from typing import List, Dict, Any

def compute_efficiency_metrics(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Computes latency, token counts, and operational overhead.
    """
    if not results:
        return {}
        
    latencies = [r.get("latency_seconds", 0.0) for r in results if r.get("latency_seconds") is not None]
    total_tokens = [r.get("total_tokens", 0) for r in results if r.get("total_tokens") is not None]
    input_tokens = [r.get("input_tokens", 0) for r in results if r.get("input_tokens") is not None]
    output_tokens = [r.get("output_tokens", 0) for r in results if r.get("output_tokens") is not None]
    model_calls = [r.get("model_calls", 1) for r in results if r.get("model_calls") is not None]
    
    avg_latency = sum(latencies) / len(latencies) if latencies else 0.0
    avg_tokens = sum(total_tokens) / len(total_tokens) if total_tokens else 0.0
    avg_input = sum(input_tokens) / len(input_tokens) if input_tokens else 0.0
    avg_output = sum(output_tokens) / len(output_tokens) if output_tokens else 0.0
    avg_calls = sum(model_calls) / len(model_calls) if model_calls else 0.0
    
    return {
        "avg_latency_sec": round(avg_latency, 2),
        "avg_total_tokens": round(avg_tokens, 1),
        "avg_input_tokens": round(avg_input, 1),
        "avg_output_tokens": round(avg_output, 1),
        "avg_model_calls": round(avg_calls, 1),
        "total_tokens_consumed": sum(total_tokens)
    }
