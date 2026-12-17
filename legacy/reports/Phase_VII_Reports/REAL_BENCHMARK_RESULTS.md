# REAL_BENCHMARK_RESULTS.md
## Phase VII — Real Benchmark Execution & Results

This report documents the results of the live LLM configurations sweep.

---

## 1. Execution Sweep Status

*   **Benchmark Mode:** Hybrid / Live
*   **Sweep Status:** **ABORTED ON PRE-FLIGHT VERIFICATIONS**
*   **Benchmark Tasks Executed:** 0 (of 56 intended tasks)
*   **Averages Generated:** None.

---

## 2. Rationale for Aborting
To ensure scientific integrity for IEEE/ACM publication, the benchmark was configured with a **Pre-Flight Abort Policy**:
*   *Llama and Qwen endpoints timed out on connection.*
*   *Nemotron, DeepSeek, and StepFun failed capability checks (structured JSON formatting and summarization constraints).*

If the sweep had proceeded, the caching manager would have defaulted to the static fallback JSON, generating 100% identical success rates and ECE metrics across all 7 configurations. This would represent the performance of the fallback JSON template, not the models, which is invalid.

---

## 3. Comparative Performance Analysis
Since the live execution was halted to prevent metric contamination, no comparative performance stats are reported. The previous results of 100% success rates and 0.95 F1 are confirmed to be artifacts of cached mock fallbacks.

---

## 4. Verdict
No benchmark results were generated. The pre-flight verification aborted the run, preserving the authenticity of the scientific record.
