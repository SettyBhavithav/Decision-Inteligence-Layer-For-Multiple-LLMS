# DILS Ground-Truth Leakage Audit

**Audit Date:** September 1, 2026  
**Auditor Finding:** **0% GROUND-TRUTH LEAKAGE IN LIVE INFERENCE (VERIFIED)**

---

## 1. Code-Level Inspection & Leakage Path Verification

We inspected `workflows/graph.py`, `decision_layer/confidence_engine/confidence_estimator.py`, and `agents/verification/verification_agent.py` to test for potential evaluation leakage:

### A. Live Inference Engine (`workflows/graph.py` & `confidence_estimator.py`)
- **Features Used:** Platt scaling operates over model trajectory features:
  $$X = [\text{self\_conf}, \, \text{structural\_conf}, \, \text{step\_index}, \, \text{accum\_failures}, \, \text{history\_mean}]$$
- **Ground Truth Access:** Ground-truth reference answer keys are **NEVER** provided to the `ConfidenceEstimator` or `DecisionEngine` during live inference.
- **Decision Rule:** $C_{\text{calibrated}} = \sigma(W^T X + b)$. Decision engine gates output based on $C_{\text{calibrated}} \ge 0.85$.

### B. Post-Hoc Benchmark Evaluator (`domains/<domain>/<domain>_evaluator.py`)
- **Fact Coverage Calculation:** $F_{\text{coverage}}$ is calculated *post-hoc* after output text is generated to record dataset accuracy metrics in `*_results.json`.
- **Isolation:** $F_{\text{coverage}}$ is completely isolated from live execution.

---

## 2. Leakage Test Verdict

- **Is ground-truth-derived $F_{\text{coverage}}$ used during inference to make Accept/Reject decisions?** **NO.**
- **Code-Level Proof:** `ConfidenceEstimator.calibrate()` accepts `(self_conf, structural_conf, step_index, accum_failures, role)` with zero ground-truth parameters.
