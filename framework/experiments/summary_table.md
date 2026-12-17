# Multi-LLM Framework Evaluation and Validation Summary (DILS Version 3)

This file consolidates the final results from Phase A (Experimental Validation) and Phase B (Mathematical Validation) for DILS Version 3 in a structured table format. All LaTeX math symbols have been removed for plain markdown compatibility.

---

## 1. Phase A Results: Quantitative Experimental Benchmark (Version 3)

The following table compares the Proposed framework configuration against the three baseline models over the simulated execution trials. All metric values are reported as Mean +- Standard Deviation.

| Metric | Proposed | Baseline A (Fixed Rule) | Baseline B (Standard) | Baseline C (Ablation) |
| :--- | :--- | :--- | :--- | :--- |
| **success_rate** | 0.4000 +- 0.2828 | 0.1200 +- 0.1398 | 0.2800 +- 0.2150 | 0.5600 +- 0.2271 |
| **f1_score** | 0.5214 +- 0.2827 | 0.1905 +- 0.2129 | 0.4032 +- 0.2320 | 0.6905 +- 0.2112 |
| **ece** | 0.1793 +- 0.1185 | 0.2021 +- 0.0564 | 0.1872 +- 0.0524 | 0.1520 +- 0.0910 |
| **accept_rate** | 0.5246 +- 0.2558 | 1.0000 +- 0.0000 | 0.9121 +- 0.0546 | 0.7822 +- 0.1313 |
| **filter_ratio** | 0.0614 +- 0.0901 | 0.0000 +- 0.0000 | 0.0000 +- 0.0000 | 0.2411 +- 0.0597 |
| **top1_accuracy** | 1.0000 +- 0.0000 | 0.0000 +- 0.0000 | 0.9000 +- 0.3162 | 1.0000 +- 0.0000 |
| **average_e2e_latency_s** | 0.0605 +- 0.0181 | 0.0204 +- 0.0016 | 0.0264 +- 0.0021 | 0.0431 +- 0.0071 |

### Statistical Significance t-test Results (Proposed vs. Baselines)
* **success_rate vs. Baseline A**: t-test p-value = 0.0095 (Significant) | Cohen's d = 1.2550 (large effect)
* **success_rate vs. Baseline B**: t-test p-value = 0.0510 (Not Significant) | Cohen's d = 0.4777 (small effect)
* **success_rate vs. Baseline C**: t-test p-value = 0.1369 (Not Significant) | Cohen's d = -0.6239 (medium effect)
* **ece vs. Baseline A**: t-test p-value = 0.5833 (Not Significant) | Cohen's d = -0.2461 (small effect)
* **top1_accuracy vs. Baseline A**: t-test p-value = 0.0000 (Significant) | Cohen's d = 4.0249 (large effect)
* **filter_ratio vs. Baseline C**: t-test p-value = 0.0008 (Significant) | Cohen's d = 0.9400 (large effect)

---

## 2. Phase B Results: Module-by-Module Mathematical Formulation

This table maps the dynamic logic and update rules derived from the Decision Intelligence Layer (DILS) code modules.

| DILS Module | Mathematical Update / Equation (Plain Text) | Input Variables & Parameters | Stability & Boundedness Properties |
| :--- | :--- | :--- | :--- |
| **Dynamic Trust Engine** | Proposed Calculator:<br>T_i^(t+1) = (1 - eta) * T_i^(t) + eta * Q_composite<br><br>Success Update (Orchestrator):<br>T_i^(t+1) = max(0.0, min(1.0, T_i^(t) + 0.15 * (1.0 - T_i^(t))))<br><br>Failure Penalty:<br>T_i^(t+1) = max(0.0, min(1.0, T_i^(t) - 0.25 * T_i^(t)))<br><br>Peer Decay:<br>T_j^(t+1) = max(0.0, min(1.0, T_j^(t) - 0.02 * T_j^(t))) | T_i: agent trust score<br>eta: learning rate (0.15)<br>Q_composite = max(0.0, min(1.0, 0.6 * S_ver + 0.4 * S_qual - 0.2 * R_hallucination^2)) | **Boundedness**: Confined to [0.0, 1.0] by boundary checks.<br><br>**Stability**: Lyapunov stability proven for success (asymptotic convergence to 1.0), failure (asymptotic convergence to 0.0), and EMA (asymptotic convergence to Q_composite). |
| **Confidence Estimator** | Base structural check:<br>C_struct = max(0.0, min(1.0, S_adj))<br>where S_adj = 1.0 - 0.1 * N_words - 0.5 (if length < 10, else 0)<br><br>Platt Sigmoid Calibration:<br>C_calibrated = 1 / (1 + exp(-(w * x + b)))<br><br>Fallback Calibration:<br>C_calibrated = 1 / (1 + exp(-(0.7 * C_self + 0.2 * C_struct - 0.05 * t_step - 0.1 * F_accum + 0.1))) | C_self: raw self-reported confidence<br>N_words: count of uncertainty words<br>t_step: current step index<br>F_accum: total historical failures<br>w, b: Platt coefficients | **Boundedness**: Confined to [0.0, 1.0] by sigmoid range and boundary checks. |
| **Decision Engine** | Gating Score:<br>S_reliability = T_i^(t) * C_calibrated<br><br>Gating Thresholds (Complexity-Dependent):<br>- High: t_accept = 0.7475, t_verify = 0.4025<br>- Medium: t_accept = 0.6500, t_verify = 0.3500<br>- Low: t_accept = 0.5850, t_verify = 0.3150<br><br>Gating Action Rule:<br>- ACCEPT if S_reliability >= t_accept<br>- VERIFY if t_verify <= S_reliability < t_accept<br>- REJECT if S_reliability < t_verify | t_accept: accept threshold<br>t_verify: verification threshold<br>Rule output evaluates to ACCEPT, VERIFY, or REJECT. | **Boundedness**: S_reliability falls within [0.0, 1.0] as a product of bounded inputs.<br><br>**Sensitivity**: Gating decisions are sensitive to subtask complexity classification. |
| **Adaptive Comm. Manager** | Bypass Gating Check:<br>should_route is False (bypassed) if next_role in [citation, reviewer] AND 1.0 * T_i^(t) > 0.88 AND complexity != high | CV: communication value<br>CV = T_i^(t) * C_calibrated * w_complexity<br>where w_complexity is 1.0 (High), 0.6 (Medium), 0.3 (Low). | **Complexity**: Routing graph traversal complexity is bounded by node and edge size O(V + E) which is O(1) for V <= 6. |
| **Failure Attribution Engine** | Softmax Root Cause Probability:<br>P(a) = exp(L(a)) / sum(exp(L(j)) for j in A_c) | L(a): likelihood weight mapping based on categorized error.<br>P(a): softmax attribution confidence score. | **Boundedness**: Softmax outputs sum to 1.0; all P(a) values fall within [0.0, 1.0]. |
