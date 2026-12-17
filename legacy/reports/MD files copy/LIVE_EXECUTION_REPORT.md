# LIVE_EXECUTION_REPORT.md
## Phase VII — Model Capability Verification & Execution Report (Model-Specific Keys)

This report details the capability checks executed on all configured models using their dedicated API keys.

---

## 1. Capability Verification Table (With Model Keys)

Using model-specific keys unlocked significant performance gains, allowing multiple models to pass formatting and reasoning checks:

| Model Name | Capability Domain | Success | Format Valid | Latency | Capability Verdict |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `openai/gpt-oss-120b` | Reasoning | ✅ | ✅ | 1.576s | PASS |
| `openai/gpt-oss-120b` | Summarization | ✅ | ✅ | 0.962s | PASS |
| `openai/gpt-oss-120b` | Citation Gen | ✅ | ✅ | 3.231s | PASS |
| `openai/gpt-oss-120b` | Structured JSON | ✅ | ✅ | 1.493s | PASS |
| `openai/gpt-oss-120b` | Verification | ✅ | ✅ | 0.978s | PASS |
| `openai/gpt-oss-120b` | Instruction Follow| ✅ | ✅ | 0.836s | PASS |
| `nvidia/nemotron-3-ultra-550b`| Reasoning | ✅ | ✅ | 0.904s | PASS |
| `nvidia/nemotron-3-ultra-550b`| Summarization | ✅ | ✅ | 5.172s | PASS |
| `nvidia/nemotron-3-ultra-550b`| Citation Gen | ✅ | ✅ | 9.376s | PASS |
| `nvidia/nemotron-3-ultra-550b`| Structured JSON | ✅ | ✅ | 1.771s | PASS |
| `nvidia/nemotron-3-ultra-550b`| Verification | ✅ | ✅ | 28.931s| PASS |
| `nvidia/nemotron-3-ultra-550b`| Instruction Follow| ✅ | ✅ | 0.684s | PASS |
| `nvidia/nvidia-nemotron-nano-9b`| Reasoning | ✅ | ✅ | 20.300s| PASS |
| `nvidia/nvidia-nemotron-nano-9b`| Summarization | ✅ | ✅ | 19.427s| PASS |
| `nvidia/nvidia-nemotron-nano-9b`| Structured JSON | ✅ | ✅ | 8.551s | PASS |
| `nvidia/nvidia-nemotron-nano-9b`| Verification | ✅ | ✅ | 2.693s | PASS |
| `nvidia/nvidia-nemotron-nano-9b`| Instruction Follow| ✅ | ✅ | 7.195s | PASS |
| `nvidia/nvidia-nemotron-nano-9b`| Citation Gen | ❌ | ❌ | 0.000s | **FAIL** (Formatting mismatch) |
| `google/gemma-4-31b-it` | Citation Gen | ❌ | ❌ | 0.000s | **FAIL** (Failed citation layout) |
| `google/gemma-4-31b-it` | Structured JSON | ❌ | ❌ | 0.000s | **FAIL** (Malformed JSON) |

---

## 2. Key Findings & Insights
*   **Nemotron-Ultra 100% Success:** The Nemotron-Ultra-550B model achieved **100% capability pass rate**, resolving all reasoning and JSON formatting checks successfully.
*   **Nemotron-Nano Performance Gain:** The Nemotron-Nano-9B model went from failing almost all domains to passing **5 out of 6 domains**, showing that proper key routing resolves parsing and context issues.
*   **Persistent Failures:** Gemma-4 and DeepSeek-v4-Flash still failed citation generation or structured JSON outputs on some live checks.
