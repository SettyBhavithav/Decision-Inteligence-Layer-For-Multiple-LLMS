# Decision Intelligence Layer for Multi-LLM Systems (DILS)
## Mathematical Notation Reference

This document compiles the formal mathematical notation system utilized across the DILS Version 3 codebase and academic reports.

---

### 1. Mathematical Notation Table

| Notation | Type | Domain | Formal Academic Definition | Implementation Variable / Mapping |
| :--- | :--- | :--- | :--- | :--- |
| $T_i^{(t)}$ | Scalar | $[0.0, 1.0]$ | Dynamic trust score of agent role $i$ at step $t$ | `t_curr` / `t_new` in `trust_engine.py` |
| $\eta_{\text{success}}$ | Constant | $\mathbb{R}^+$ | Success learning rate constant (value = $0.15$) | `self.eta_success` in `trust_engine.py` |
| $\eta_{\text{failure}}$ | Constant | $\mathbb{R}^+$ | Failure penalty decay rate constant (value = $0.25$) | `self.eta_failure` in `trust_engine.py` |
| $\eta_{\text{decay}}$ | Constant | $\mathbb{R}^+$ | Passive peer trust decay rate constant (value = $0.02$) | `self.eta_decay` in `trust_engine.py` |
| $m$ | Scalar | $[1.0, 2.0]$ | Dynamic success learning rate multiplier | `multiplier` in `trust_engine.py` |
| $S_{\text{consec}}$ | Integer | $\mathbb{N}_0$ | Number of consecutive successes of agent role $i$ | `self.consecutive_successes` |
| $H_i$ | Scalar | $[0.0, 1.0]$ | Long-term prior success frequency of agent role $i$ | `h_i` (successes / attempts) |
| $C_{\text{self}}$ | Scalar | $[0.0, 1.0]$ | Raw self-reported confidence returned by the agent | `self_conf` / `raw_conf` |
| $C_{\text{struct}}$ | Scalar | $[0.0, 1.0]$ | Computed text-structural consistency score | `structural_conf` / `struct_conf` |
| $t_{\text{step}}$ | Integer | $\mathbb{N}_0$ | Task graph execution step index | `step_index` |
| $F_{\text{accum}}$ | Integer | $\mathbb{N}_0$ | Cumulative task execution failures | `accum_failures` |
| $C_{\text{history}}$ | Scalar | $[0.0, 1.0]$ | Running average calibrated confidence of agent role $i$ | `history_mean` |
| $\mathbf{x}$ | Vector | $\mathbb{R}^5$ | Calibration feature vector $[C_{\text{self}}, C_{\text{struct}}, t_{\text{step}}, F_{\text{accum}}, C_{\text{history}}]^T$ | `features` in `confidence_estimator.py` |
| $\mathbf{w}$ | Vector | $\mathbb{R}^5$ | Platt scaling logistic regression weight coefficients | `self.calibrator.coef_` / `self.default_w` |
| $b$ | Scalar | $\mathbb{R}$ | Platt scaling logistic regression intercept bias | `self.calibrator.intercept_` / `self.default_b` |
| $C_{\text{calibrated}}$ | Scalar | $[0.0, 1.0]$ | Sigmoid-calibrated probability of correctness | `calibrated_conf` |
| $S_{\text{reliability}}$ | Scalar | $[0.0, 1.0]$ | Joint reliability gating score ($T_i^{(t)} \cdot C_{\text{calibrated}}$) | `reliability_score` in `graph.py` |
| $t_{\text{accept}}$ | Scalar | $[0.0, 1.0]$ | Risk-aware decision acceptance threshold | `t_accept` in `decision_engine.py` |
| $t_{\text{verify}}$ | Scalar | $[0.0, 1.0]$ | Risk-aware decision verification threshold | `t_verify` in `decision_engine.py` |
| $t_{\text{bypass}}$ | Scalar | $[0.0, 1.0]$ | Complexity-aware routing bypass threshold | `bypass_threshold` |
