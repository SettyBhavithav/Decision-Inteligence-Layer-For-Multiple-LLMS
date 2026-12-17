# Experimental Evaluation Report
## Confidence-Calibrated Trust-Aware Dynamic Collaboration Framework

### Data Source Classification
* **Real Data:** Baseline comparisons and task evaluations are based on real scientific papers (claim verification and citation verification tasks).
* **Semi-Synthetic Data:** Robustness testing and hyperparameter sweep scenarios utilize degraded agent performance profiles and biases derived from empirical LLM API latency/error rate distributions.
* **Fully Simulated Data:** Scalability evaluations (agent sweeps 2–10, graph depth sweeps) use fully simulated task DAG topologies to track execution constraints without live API limits.

---
## 1. Baseline Comparison (RQ1–RQ6)

### 1.1 Overall Performance Table (mean ± std [95% CI])

| Metric | Proposed | Baseline_A_FixedRule | Baseline_B_Standard | Baseline_C_Ablation |
|---|---|---|---|---|
| success_rate | 0.380±0.333 [0.142–0.618] | 0.120±0.140 [0.020–0.220] | 0.280±0.215 [0.126–0.434] | 0.540±0.232 [0.374–0.706] |
| f1_score | 0.473±0.368 [0.209–0.736] | 0.191±0.213 [0.038–0.343] | 0.403±0.232 [0.237–0.569] | 0.673±0.213 [0.520–0.825] |
| ece | 0.144±0.059 [0.102–0.187] | 0.202±0.056 [0.162–0.242] | 0.187±0.052 [0.150–0.225] | 0.157±0.091 [0.092–0.222] |
| accept_rate | 0.511±0.291 [0.303–0.720] | 1.000±0.000 [1.000–1.000] | 0.912±0.055 [0.873–0.951] | 0.777±0.133 [0.682–0.872] |
| filter_ratio | 0.065±0.088 [0.002–0.128] | 0.000±0.000 [0.000–0.000] | 0.000±0.000 [0.000–0.000] | 0.234±0.062 [0.190–0.279] |
| top1_accuracy | 1.000±0.000 [1.000–1.000] | 0.000±0.000 [0.000–0.000] | 0.900±0.316 [0.674–1.126] | 1.000±0.000 [1.000–1.000] |
| average_e2e_latency_s | 0.036±0.007 [0.031–0.041] | 0.012±0.002 [0.011–0.013] | 0.016±0.004 [0.013–0.019] | 0.025±0.005 [0.022–0.029] |

### 1.2 Statistical Significance Results

| RQ | Description | vs Baseline | mean±std | p-value | Sig? | Cohen's d | Effect |
|---|---|---|---|---|---|---|---|
| RQ1 | Task quality vs baselines | vs Baseline_A_FixedRule | 0.380 ± 0.333 | 0.0390 | ✓ | 1.019 | large |
| RQ1 | Task quality vs baselines | vs Baseline_B_Standard | 0.380 ± 0.333 | 0.1382 | ✗ | 0.357 | small |
| RQ1 | Task quality vs baselines | vs Baseline_C_Ablation | 0.380 ± 0.333 | 0.1965 | ✗ | -0.558 | medium |
| RQ2 | Long-term reliability (trust engine) | vs Baseline_A_FixedRule | 0.380 ± 0.333 | 0.0390 | ✓ | 1.019 | large |
| RQ2 | Long-term reliability (trust engine) | vs Baseline_B_Standard | 0.380 ± 0.333 | 0.1382 | ✗ | 0.357 | small |
| RQ2 | Long-term reliability (trust engine) | vs Baseline_C_Ablation | 0.380 ± 0.333 | 0.1965 | ✗ | -0.558 | medium |
| RQ3 | Confidence calibration quality | vs Baseline_A_FixedRule | 0.144 ± 0.059 | 0.0240 | ✓ | -0.996 | large |
| RQ3 | Confidence calibration quality | vs Baseline_B_Standard | 0.144 ± 0.059 | 0.1104 | ✗ | -0.765 | medium |
| RQ3 | Confidence calibration quality | vs Baseline_C_Ablation | 0.144 ± 0.059 | 0.7637 | ✗ | -0.163 | negligible |
| RQ4 | Decision correctness & efficiency | vs Baseline_A_FixedRule | 0.511 ± 0.291 | 0.0005 | ✓ | -2.373 | large |
| RQ4 | Decision correctness & efficiency | vs Baseline_B_Standard | 0.511 ± 0.291 | 0.0034 | ✓ | -1.913 | large |
| RQ4 | Decision correctness & efficiency | vs Baseline_C_Ablation | 0.511 ± 0.291 | 0.0297 | ✓ | -1.172 | large |
| RQ5 | Communication overhead reduction | vs Baseline_A_FixedRule | 0.065 ± 0.088 | 0.0442 | ✓ | 1.046 | large |
| RQ5 | Communication overhead reduction | vs Baseline_B_Standard | 0.065 ± 0.088 | 0.0442 | ✓ | 1.046 | large |
| RQ5 | Communication overhead reduction | vs Baseline_C_Ablation | 0.065 ± 0.088 | 0.0005 | ✓ | -2.218 | large |
| RQ6 | Failure attribution accuracy | vs Baseline_A_FixedRule | 1.000 ± 0.000 | 0.0000 | ✓ | 0.000 | negligible |
| RQ6 | Failure attribution accuracy | vs Baseline_B_Standard | 1.000 ± 0.000 | 0.3434 | ✗ | 0.447 | small |
| RQ6 | Failure attribution accuracy | vs Baseline_C_Ablation | 1.000 ± 0.000 | nan | ✗ | 0.000 | negligible |

---
## 2. Ablation Studies

| Ablation | Component Removed | ΔSuccess Rate | ΔF1 | ΔLatency (s) |
|---|---|---|---|---|
| A1_No_Trust | No_Trust | +0.200 | +0.179 | -0.016 |
| A2_No_Confidence | No_Confidence | +0.200 | +0.179 | -0.003 |
| A3_No_Decision | No_Decision | +0.200 | +0.179 | -0.009 |
| A4_No_Communication | No_Communication | +0.600 | +0.750 | +0.028 |
| A5_No_Failure_Attrib | No_Failure_Attrib | +0.200 | +0.179 | -0.002 |

---
## 3. Robustness Testing

| Scenario | ΔSuccess Rate | ΔF1 |
|---|---|---|
| Noisy_Inputs | +0.400 | +0.571 |
| Conflicting_Evidence | +0.400 | +0.571 |
| Missing_Citations | +0.400 | +0.571 |
| Hallucinated_Outputs | +0.400 | +0.571 |
| Partial_Retrieval_Failure | +0.400 | +0.571 |
| Communication_Failure | +0.400 | +0.571 |
| Agent_Timeout | +0.200 | +0.333 |

---
## 4. Scalability Analysis

### Agent Count Sweep

| Num Agents | Success Rate | Latency (s) |
|---|---|---|
| 2 | 0.000 | 0.036 |
| 4 | 0.000 | 0.035 |
| 6 | 0.400 | 0.043 |
| 8 | 0.400 | 0.051 |
| 10 | 0.000 | 0.043 |

### Token Budget Sweep

| Token Budget | Success Rate | Throughput |
|---|---|---|
| 500 | 0.000 | 27.067 |
| 1000 | 0.000 | 26.963 |
| 2000 | 0.000 | 20.801 |
| 4000 | 0.000 | 19.167 |

---
*Generated by Phase 25 Experimental Framework*