# SUCCESS_RATE_IMPROVEMENT_PLAN.md
## Technical Design Specification for DILS Version 4 Improvements

This plan outlines the scientifically justified algorithmic enhancements for the DILS framework.

---

### 1. Dual-State Kalman-Filtering Trust Model

*   **Problem:** Single transient API timeouts trigger a 25% trust drop, locking agents in a "trust trap" where correct answers are rejected.
*   **Technical Cause:** The trust update is represented by a single-variable EMA that lacks state separation.
*   **Implementation:** Introduce two separate states:
    1.  *Short-Term Trust ($T_s$):* Measures transient latency/connection status (decays fast on failure, recovers instantly on success).
    2.  *Long-Term Trust ($T_l$):* Measures semantic capabilities (retains history, decays only after consecutive failures).
    *   *Equation:* $T_i^{(t)} = w_s \cdot T_s^{(t)} + (1 - w_s) \cdot T_l^{(t)}$, where $w_s$ is dynamic.
*   **Expected Effect:** Substantially reduces False Rejections.
*   **Risk:** Minor tuning complexity of weight $w_s$.
*   **Affected Modules:** `decision_layer/trust_engine/trust_calculator.py`, `trust_engine.py`.
*   **Estimated Success Rate Gain:** **+8.0%**
*   **Expected F1 Effect:** **+0.050**
*   **Expected ECE Effect:** None.
*   **Expected Latency Effect:** Slight decrease (fewer unnecessary verification steps).
*   **Expected Cost Effect:** Slight decrease (fewer token retries).

---

### 2. Information-Enriched Feedback Retries

*   **Problem:** Retrying a failed task generates the same prompt context, leading to duplicate hallucinations (39.1% retry failures).
*   **Technical Cause:** The orchestrator retry loop re-runs agent prompts without appending verification failure feedback.
*   **Implementation:**
    1.  Intercept verifier rejection feedback messages.
    2.  Format and append the rejection reason as a correction hint to the generator's prompt.
    3.  Dynamically increase temperature on subsequent retries: $\tau_{\text{retry}} = \min(0.95, \tau_{\text{base}} + 0.15 \cdot N_{\text{retry}})$.
*   **Expected Effect:** Improves generator recovery rates on retry.
*   **Risk:** Increased prompt length.
*   **Affected Modules:** `workflows/graph.py` (orchestrator loop).
*   **Estimated Success Rate Gain:** **+6.0%**
*   **Expected F1 Effect:** **+0.040**
*   **Expected ECE Effect:** None.
*   **Expected Latency Effect:** Minor increase on retry due to longer prompt.
*   **Expected Cost Effect:** Minor increase on retry due to token count.

---

### 3. Dual-Gated Verification Architecture

*   **Problem:** Low-capacity `nvidia-nemotron-nano-9b-v2` verification agent suffers from 16.7% error rate, permitting hallucinations to leak into accepted outputs.
*   **Technical Cause:** Verifier model size is insufficient to detect complex reasoning contradictions.
*   **Implementation:**
    *   For Low/Medium complexity tasks, use `nvidia-nemotron-nano-9b-v2`.
    *   For High complexity tasks, route verification to `openai/gpt-oss-120b` or `meta/llama-3.3-70b-instruct` as a secondary gate.
*   **Expected Effect:** Reduces accepted hallucinations.
*   **Risk:** Increased API cost and latency for high-complexity tasks.
*   **Affected Modules:** `workflows/graph.py`, `config/model_config.json`.
*   **Estimated Success Rate Gain:** **+5.0%**
*   **Expected F1 Effect:** **+0.040**
*   **Expected ECE Effect:** **-0.030** (better calibration confidence)
*   **Expected Latency Effect:** +1.5s on high-complexity tasks.
*   **Expected Cost Effect:** +$0.00030 on high-complexity tasks.
