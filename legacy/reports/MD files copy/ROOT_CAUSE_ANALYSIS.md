# ROOT_CAUSE_ANALYSIS.md
## Forensic Pipeline Investigation of Baseline Failures

This report documents the forensic audit of the 90 failed trials out of the 150 overall simulated benchmark runs (40% Success Rate) of the baseline DILS Version 3 framework.

---

### 1. Global Performance Ledger

*   **Total Simulated Trials ($N$):** 150 runs
*   **Successful Outcomes:** 60 runs (40.0%)
*   **Failed Outcomes:** 90 runs (60.0%)
*   **Verifier Activations:** 82 steps (14.9%)
*   **Total Rejected Steps:** 63 steps (11.5%)
*   **Regeneration Retries Executed:** 46 steps (8.4%)

---

### 2. Execution Pipeline Tracing & Failure Breakdown

Each failed task has been traced through the DILS execution graph:
$$\text{Planner} \rightarrow \text{Research} \rightarrow \text{Writer} \rightarrow \text{Citation} \rightarrow \text{Reviewer} \rightarrow \text{Verifier} \rightarrow \text{Trust Engine} \rightarrow \text{Retry Engine} \rightarrow \text{Abort}$$

We isolate three primary termination points where failed workflows aborted:

```mermaid
graph TD
    A[Decomposed Query] --> B(Planner & Research)
    B -->|Case 1: 28 Runs| C[Research Retry Exhaustion]
    B --> D(Writing & Citation)
    D --> E(Reviewer & Verifier Gating)
    E -->|Case 2: 25 Runs| F[Verification False Acceptance]
    E -->|Case 3: 37 Runs| G[Verifier False Rejection]
```

#### 2.1 Research Stage (Retry Exhaustion) — 28 Failures (31.1% of failures)
*   **Pipeline Trace:** `Planner` $\rightarrow$ `Research` $\rightarrow$ `Trust Engine` $\rightarrow$ `Retry Engine` $\rightarrow$ `Abort`.
*   **Diagnostic Findings:** 
    *   The Research Agent retrieves duplicate evidence or low-capacity documents from the local indices.
    *   This outputs a low self-reported confidence. After Platt calibration, the reliability score $S_{\text{reliability}} = T_i \cdot C_{\text{calibrated}}$ falls below the verification threshold ($t_{\text{verify}} = 0.35$ for medium complexity).
    *   A `REJECT` decision is triggered. The Failure Attribution Engine blames the Research Agent, decaying its trust by 25%.
    *   The retry engine triggers context-blind regeneration. The prompt is re-sent with identical parameters, producing identical duplicate evidence, exhausting the 2-retry budget and terminating in failure.

#### 2.2 Verification Stage (False Acceptance) — 25 Failures (27.8% of failures)
*   **Pipeline Trace:** `Writer` $\rightarrow$ `Reviewer` $\rightarrow$ `Verifier (Low-Capacity)` $\rightarrow$ `ACCEPT` $\rightarrow$ `False Success`.
*   **Diagnostic Findings:**
    *   The Writing Agent generates a draft containing factual omissions or hallucinated claims.
    *   The Reviewer Agent flags minor style mismatches, but allows the draft through.
    *   The Verifier Agent (`nvidia-nemotron-nano-9b-v2`) is activated because $S_{\text{reliability}}$ falls in the `[t_verify, t_accept)` region.
    *   Due to the low parameter size and capacity of the verifier model, it makes a classification error, falsely verifying the hallucinated text (`is_verified = True`).
    *   The orchestrator accepts the output, ending the task in a silent factual failure.

#### 2.3 Reviewer/Verification Stage (False Rejection) — 37 Failures (41.1% of failures)
*   **Pipeline Trace:** `Writer` $\rightarrow$ `Reviewer` $\rightarrow$ `Verifier` $\rightarrow$ `REJECT` $\rightarrow$ `Trust Trap`.
*   **Diagnostic Findings:**
    *   The Writing Agent produces a correct draft, but due to conservative trust scoring or a minor style deviation, it is sent to verification.
    *   The trust update is asymmetric: a single failure penalty decays trust by 25% ($T_i^{(t+1)} = 0.75 \cdot T_i^{(t)}$), while recovery only increments trust by 15% of the remaining distance ($T_i^{(t+1)} = T_i^{(t)} + 0.15 \cdot (1 - T_i^{(t)})$).
    *   This asymmetric learning rate traps the Writing Agent's trust score below the routing threshold, forcing all subsequent steps to be rejected or bypassed, leading to a cascade of False Rejections for correct outputs.

---

### 3. Primary Root Causes Identified

1.  **Asymmetric Trust Decay:** Responsible for **37 failures** (False Rejections). Locking agents in a degraded state prevents recovery.
2.  **Low-Capacity Verification:** Responsible for **25 failures** (False Acceptance). Verifier model fails to detect factual discrepancies.
3.  **Context-Blind Retry Loops:** Responsible for **28 failures** (Research Retry Exhaustion). Running retries with the same context and temperature repeats errors.
