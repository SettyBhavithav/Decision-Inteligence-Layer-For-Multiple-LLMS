# DILS Centralized Model Configuration
## Phase V — Hybrid & Real LLM Evaluation Framework

The DILS framework uses a centralized configuration mapping to route agent roles to specific LLM models.

---

## 1. Config Schema
The models are defined in [config/model_config.json](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/config/model_config.json):
```json
{
  "research": "deepseek-ai/deepseek-v4-flash",
  "writing": "stepfun-ai/step-3.7-flash",
  "citation": "stepfun-ai/step-3.7-flash",
  "reviewer": "nvidia/nvidia-nemotron-nano-9b-v2",
  "verification": "nvidia/nvidia-nemotron-nano-9b-v2",
  "planner": "nvidia/nvidia-nemotron-nano-9b-v2"
}
```

---

## 2. Dynamic Replacement
To replace model mappings (e.g. swap DeepSeek with Qwen, Claude, GPT, Mistral, Llama, or Gemma):
1. Simply edit [config/model_config.json](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/config/model_config.json).
2. The `BaseAgent.load_model_from_config()` helper automatically reads the updated mapping and applies it to the corresponding agent instance at instantiation. No python code changes are required.
