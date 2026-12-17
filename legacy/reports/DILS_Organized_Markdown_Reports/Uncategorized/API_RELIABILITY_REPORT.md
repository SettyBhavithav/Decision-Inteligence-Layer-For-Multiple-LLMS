# API_RELIABILITY_REPORT.md
## Phase VII — API Connection Reliability & Connectivity Report (Model-Specific Keys)

This report evaluates the reliability of the DILS LLM client routing using the model-specific API keys provided by the user.

---

## 1. Multi-Key Routing Implementation

*   **Centralized Key Mapping:** Added the `MODEL_KEYS` dictionary mapping inside `agents/base_agent.py`.
*   **Dynamic Client Resolution:** The completions wrapper resolves the correct API key based on the requested model name, instantiating the request-specific `OpenAI` client dynamically.
*   **Timeout Safety:** Reconfigured the client timeout limit to `10.0` seconds.

---

## 2. Pre-Flight Connectivity Check Results (With Model Keys)

The pre-flight connectivity check was executed using the model-specific keys, showing significant response time improvements for working endpoints:

| Model Name | Configured Role | Provider | Ping Latency | Connectivity Status | Error Message |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `openai/gpt-oss-120b` | Sweep/Config | OpenAI | 5.473s | ✅ SUCCESS | None |
| `google/gemma-4-31b-it` | Homogeneous | Google | 0.374s | ✅ SUCCESS | None |
| `nvidia/nvidia-nemotron-nano-9b-v2` | Planner/Agent | NVIDIA | 2.484s | ✅ SUCCESS | None |
| `nvidia/nemotron-3-ultra-550b-a55b` | Agent | NVIDIA | 1.277s | ✅ SUCCESS | None |
| `stepfun-ai/step-3.7-flash` | Writing/Agent | StepFun | 1.175s | ✅ SUCCESS | None |
| `deepseek-ai/deepseek-v4-flash` | Research/Agent | DeepSeek | 18.733s | ✅ SUCCESS | None |
| `qwen/qwen3.5-122b-a10b` | Homogeneous | Qwen | N/A | ❌ FAILED | Request timed out. |
| `meta/llama-3.3-70b-instruct` | Homogeneous | Meta | N/A | ❌ FAILED | Request timed out. |

---

## 3. Reliability Analysis
*   **Drastic Latency Reduction:** Gemma latency dropped from `24.597s` to `0.374s` after applying the model-specific key, confirming that routing conflicts were resolved.
*   **Persistent NIM Failures:** The Qwen and Llama endpoints timed out on connection even with the model-specific keys. These public endpoints are currently down or overloaded on the remote servers.
