# BOTTLENECK_PRIORITY.md
## Performance Bottleneck Ranking & Priority Ledger

This report prioritizes the core bottlenecks restricting DILS framework capability.

### Rank 1: Asymmetric Trust Decay
*   **Module:** Dynamic Trust Engine (`decision_layer/trust_engine/trust_calculator.py`)
*   **Description:** A single transient failure decays trust by 25%, while recovery requires multiple consecutive successes. This traps agents in a low-trust state, causing 37 False Rejections of correct answers.
*   **Severity:** High
*   **Estimated Improvement:** 
    *   *Success Rate:* **+12.0%**
    *   *F1 Score:* **+0.080**
*   **Scientific Rationale:** Differentiating transient network/API failures from semantic skill degradation prevents unnecessary agent penalties.

---

### Rank 2: Low-Capacity Verification Classification
*   **Module:** Verification Agent (`agents/verification/verification_agent.py`)
*   **Description:** The verifier uses `nvidia-nemotron-nano-9b-v2` (9B parameters), which has high error rates on complex reasoning and citation verification, allowing 25 factual hallucinations to be accepted.
*   **Severity:** High
*   **Estimated Improvement:**
    *   *Success Rate:* **+8.0%**
    *   *F1 Score:* **+0.060**
*   **Scientific Rationale:** Substituting a higher-capacity model for verification on high-complexity tasks substantially reduces verification classification error.

---

### Rank 3: Context-Blind Retry Loops
*   **Module:** Orchestration Engine / Retry Engine (`workflows/graph.py`)
*   **Description:** Retries regenerate prompts with the same context and temperature, causing agents to repeat identical errors (39.1% retry failure rate).
*   **Severity:** Medium-High
*   **Estimated Improvement:**
    *   *Success Rate:* **+7.0%**
    *   *F1 Score:* **+0.050**
*   **Scientific Rationale:** Injecting verification failure feedback (correction hints) and dynamically increasing the temperature allows agents to explore new paths.

---

### Rank 4: Static Communication Bypass Thresholds
*   **Module:** Value-of-Information Communication Manager (`decision_layer/communication_manager/communication_manager.py`)
*   **Description:** Bypassing is blocked on medium/high complexity tasks if trust drops slightly, creating unnecessary verification steps.
*   **Severity:** Low-Medium
*   **Estimated Improvement:**
    *   *Success Rate:* **+3.0%**
    *   *F1 Score:* **+0.020**
*   **Scientific Rationale:** Adjusting communication thresholds based on task complexity saves token cost and latency.
