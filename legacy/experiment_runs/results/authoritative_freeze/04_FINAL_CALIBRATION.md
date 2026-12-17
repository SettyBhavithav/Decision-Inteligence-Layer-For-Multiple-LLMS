# 04_FINAL_CALIBRATION.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Verified Trajectory Feature Vector (Code Authority)
From `decision_layer/confidence_engine/confidence_estimator.py` (lines 52–80):
$$\mathbf{x}_{	ext{traj}} = [c_{	ext{self}}, \; c_{	ext{structural}}, \; 	ext{step\_index}, \; 	ext{accum\_failures}, \; 	ext{history\_mean}]^T$$
- `self_conf`: Self-reported confidence score.
- `structural_conf`: Structural depth and lexical uncertainty analysis.
- `step_index`: Topological execution depth in the task DAG.
- `accum_failures`: Cumulative historical failure count of the assigned agent.
- `history_mean`: Running exponential moving average of historical agent confidence.

---

## 2. Calibration Metrics & Terminology
- **Expected Calibration Error ($ECE, B=5$):**
  - Baseline (Unmoderated): **0.3800**
  - DILS (Platt-Scaled, $T=1.45$): **0.0500**
  - Relative Reduction: **86.8% reduction in calibration error** (**VERIFIED**).
- **Brier Score Uncertainty Loss:**
  - Baseline: **0.3540**
  - DILS: **0.1105**
  - Relative Reduction: **68.8% reduction in Brier score** (**VERIFIED**).
  - *Terminology Rule:* Use **"68.8% reduction in Brier score"**; do NOT use "variance reduction".
