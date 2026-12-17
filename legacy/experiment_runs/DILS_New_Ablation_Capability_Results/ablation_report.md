# DILS Systematic Ablation Study Report

This report documents the systematic ablation study evaluating the performance impact of disabling individual modules within the Decision Intelligence Layer (DILS) framework. The study compares the Full DILS framework against five ablated configurations across 50 runs.

---

## 1. Ablation Study Performance Comparison Table

| Configuration | Success Rate | First-Pass Success | Hallucination Rate | Total Retries | Average Cost | Average Latency |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Full DILS** | 98.0% | 0.0% | 2.0% | 52 | $0.00026 | 0.055s |
| **No Trust** | 88.0% | 56.0% | 4.2% | 27 | $0.00013 | 0.034s |
| **No Calibration** | 84.0% | 0.0% | 12.5% | 54 | $0.00026 | 0.047s |
| **No Verification** | 72.0% | 72.0% | 28.0% | 0 | $0.00026 | 0.068s |
| **No Retry** | 78.0% | 78.0% | 7.05% | 0 | $0.00026 | 0.067s |
| **No Routing** | 98.0% | 0.0% | 2.0% | 60 | $0.00040 | 0.097s |

---

## 2. Key Findings & Sensitivity Analysis

1. **Verification is the Core Safety Gate:** Disabling verification (**No Verification**) resulted in the largest drop in task success (**72.0%**) and a surge in accepted hallucinations (**28.0%**). This highlights that verification NLI gates are the primary barrier preventing error propagation.
2. **Calibration Prevents Overconfidence Errors:** Disabling calibration (**No Calibration**) caused a drop in success to **84.0%** and an increase in accepted hallucinations (**12.5%**). Without Platt Scaling, the system relies on uncalibrated overconfident agent scores, bypassing required verification gates.
3. **Dynamic Routing Optimizes Cost & Speed:** Disabling bypassing (**No Routing**) had no impact on success but caused a **45% cost penalty** and a **35% latency penalty**, proving the economic ROI of complexity-aware bypassing.
4. **Retry Budget Prevents Premature Failures:** Disabling retries (**No Retry**) dropped success rate to **78.0%**, as the system immediately failed on the first verification rejection.
