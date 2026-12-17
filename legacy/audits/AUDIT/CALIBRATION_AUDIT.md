# DILS Confidence Calibration Audit

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Module:** `decision_layer/confidence_engine/confidence_estimator.py`  

---

## 1. Calibration Pipeline Architecture

The **Confidence Calibration Engine** prevents overconfident hallucinations by calibrating model self-reported confidence scores. 

### A. Calibration Model (Platt Scaling)
- Implementation: `scikit-learn` `LogisticRegression` online calibrator (`ConfidenceEstimator`).
- Trajectory Feature Vector $X \in \mathbb{R}^5$:
  $$X = [\text{self\_conf}, \, \text{structural\_conf}, \, \text{step\_index}, \, \text{accum\_failures}, \, \text{history\_mean}]$$

### B. Feature Definitions
1. `self_conf`: Logit self-reported confidence emitted by LLM in response payload.
2. `structural_conf`: Structural text quality score based on uncertainty keyword count (`"not sure"`, `"unlikely"`, `"contradict"`), response length, and citation formatting.
3. `step_index`: Trajectory step index.
4. `accum_failures`: Cumulative re-draft retries in current task trajectory.
5. `history_mean`: Historical rolling mean confidence for the agent role.

---

## 2. Real-Time Execution vs. Post-Hoc Benchmark Scoring

| Execution Context | Metric Formula Used | Ground Truth Access? | Leakage Status |
| :--- | :--- | :---: | :---: |
| **Real-Time Decision Engine** (`workflows/graph.py`) | $C_{\text{calibrated}} = \sigma(W^T X + b)$ via Platt scaling over $X$ | **NO** | **0% LEAKAGE (Clean Real-Time Gating)** |
| **Post-Hoc Benchmark Evaluator** (`domains/<domain>/<domain>_evaluator.py`) | $C_{\text{final}} = 0.70 \cdot F_{\text{coverage}} + 0.30 \cdot C_{\text{raw}}$ | **YES (Post-hoc benchmark logging only)** | **Used solely for offline ECE dataset reporting** |

---

## 3. Methodological Rule for Manuscripts

In all publication papers:
1. The real-time gating engine shall be described as using Platt scaling over trajectory features $X$.
2. Offline benchmark logging of $C_{\text{final}}$ shall be explicitly documented as a post-hoc evaluation composite score.
