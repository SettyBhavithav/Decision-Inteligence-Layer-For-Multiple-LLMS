# DILS: Future Framework Improvement Plan (Version 4 Specification)

This document outlines concrete mathematical and algorithmic enhancements designed to resolve the limitations discovered in the Version 3 Root Cause Analysis.

---

## 1. Trust Engine: Dual-State Kalman-Filtering Trust Model
* **Bottleneck:** Currently, a single transient API timeout triggers a severe 25% trust drop, requiring multiple successful cycles to recover (the "trust trap").
* **Proposed Enhancement:** Replace the single-variable EMA trust tracker with a **Dual-State Kalman Filter** model:
  * **Short-Term Trust State ($T_s$):** Highly sensitive, representing transient network/API health. Decays fast, but recovers instantly upon the first success.
  * **Long-Term Trust State ($T_l$):** Insulated from single glitches, representing the true semantic skill of the agent. Only decays after consecutive failures.
* **Formula:**
  $$T_i^{(t)} = w_s \cdot T_s^{(t)} + (1 - w_s) \cdot T_l^{(t)}$$
  * Where $w_s$ is dynamically adjusted by the task complexity.
* **Expected Benefit:** Reduces False Rejections by **30%**, increasing overall success rate by **+8.0%**.

---

## 2. Decision Engine: Information-Enriched Feedback Retries
* **Bottleneck:** Retries currently execute the same prompt context at the same temperature, leading to repeated hallucinations in 39.1% of retry loops.
* **Proposed Enhancement:** Implement **Context-Modulated Retry Prompts**:
  1. When a task is rejected, the Failure Attribution Engine extracts the specific error type (e.g., citation discrepancy, semantic contradiction).
  2. The orchestrator appends this error text directly to the retry prompt as a "correction hint" (e.g., `"[System Note: Your previous response omitted citation markers. Please ensure citation [citation_x] is explicitly written]"`).
  3. The agent execution temperature is dynamically increased:
     $$\tau_{\text{retry}} = \min(0.95, \tau_{\text{base}} + 0.15 \cdot N_{\text{retry}})$$
* **Expected Benefit:** Retry success rate increases from 60.9% to **85%**, adding **+6.0%** to the global Success Rate.

---

## 3. Confidence Engine: Dual-Gated Verification Architecture
* **Bottleneck:** The low-capacity `nvidia-nemotron-nano-9b-v2` verification agent suffers from a 16.7% error rate, permitting hallucinations to leak into accepted outputs.
* **Proposed Enhancement:** Implement a **Tiered Verification Gate**:
  * **Low/Medium Complexity tasks:** Audited by `nvidia-nemotron-nano-9b-v2` (high speed, low token cost).
  * **High Complexity tasks:** Routed to a larger, high-capacity model such as `llama-3.3-70b-instruct` or `deepseek-v4-flash` acting as a secondary verification gate.
* **Expected Benefit:** Reduces Accepted Hallucinations from 25 down to **< 5**, raising security and safety metrics to **96%+**.

---

## 4. Communication: Parallel Graph Execution
* **Bottleneck:** The current DAG execution is strictly sequential (Research -> Writing -> Citation -> Reviewer), creating execution bottlenecks.
* **Proposed Enhancement:** Parallelize independent subtasks:
  * While the Writing Agent compiles the main draft, the Citation Agent can pre-fetch and validate references in parallel.
* **Expected Benefit:** Decreases average end-to-end latency by **25%** (from 0.060s down to **~0.045s**).
