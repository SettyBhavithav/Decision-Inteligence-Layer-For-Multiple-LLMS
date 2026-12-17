# FINAL_EXPERIMENTAL_RESULTS.md
## Phase VII — Final Experimental Results & Analysis

This report documents the final experimental findings of the DILS Phase VII validation.

---

## 1. Primary Findings

1.  **Routing Repair Success:** 100% of submodules were successfully configured to inherit configurations from their parent agents.
2.  **Pre-Flight Safety Triggered:** Pre-flight connectivity checks successfully aborted the benchmark sweeps after 2 models (Qwen-122B, Llama-70B) timed out.
3.  **Model Capability Failures:** Capability checks showed that Nemotron-9B, Step-3.7-Flash, and DeepSeek-v4-Flash failed summarization or structured JSON generation on live calls.

---

## 2. Experimental Data Table

| Metric Category | Target Intended | Measured Real | Authenticity Verdict |
| :--- | :--- | :--- | :--- |
| **Success Rate** | 100.0% | **N/A** (Aborted) | Protected: Prevents publishing mock fallback success rates. |
| **ECE (Calibration)** | 0.052 | **N/A** (Aborted) | Protected: Real calibration is unverified due to timeouts. |
| **F1 Score** | 0.950 | **N/A** (Aborted) | Protected: Reasoning failures prevent high F1 scores on live runs. |
| **Bypass Rate** | 27.3% | **N/A** (Aborted) | Protected: Trust updates are unverified on live executions. |
| **Accumulated API Cost** | $0.056 | **$0.000** | Saved: Aborting prevented wasting API resources. |

---

## 3. Verdict
The pre-flight validation successfully protected the experimental database from contaminated metrics. Real experimental results indicate that remote NIM endpoints are not yet stable enough to complete a full live benchmark sweep.
