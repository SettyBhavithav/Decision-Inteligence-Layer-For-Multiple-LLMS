# DILS Evaluation Log Schema
## Phase V — Hybrid & Real LLM Evaluation Framework

Every run is logged into structured JSON files (`experiments/eval_logs_simulation.json`, `experiments/eval_logs_hybrid.json`, etc.) to track performance and support reproducibility.

---

## 1. Schema Definition
```json
{
  "execution_mode": "string (simulation | hybrid | real)",
  "success_rate": "float (0.0 to 1.0)",
  "average_ece": "float",
  "average_latency": "float (seconds)",
  "average_tokens": "float",
  "runs": [
    {
      "task_id": "string",
      "category": "string",
      "success": "boolean",
      "has_accepted_hallucination": "boolean",
      "latency_seconds": "float",
      "token_usage": {
        "prompt": "integer",
        "completion": "integer",
        "total": "integer"
      },
      "trust_scores": {
        "research": "float",
        "writing": "float",
        "citation": "float",
        "reviewer": "float",
        "verification": "float"
      },
      "decisions": ["string (ACCEPT | REJECT | VERIFY)"]
    }
  ]
}
```
