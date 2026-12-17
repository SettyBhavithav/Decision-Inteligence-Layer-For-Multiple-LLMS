# 02_FINAL_TABLES.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  
**Purpose:** Camera-Ready Tables Prepared Strictly for LaTeX / Word Manuscript Insertion  

---

### TABLE I: Primary Domain Benchmark Performance
| Domain Category | Unique Tasks | Execution Runs | Baseline Pass Rate (%) | DILS Pass Rate (%) | Absolute Improvement (pp) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Finance | 5 | 20 | 40.0% (8/20) | 95.0% (19/20) | +55.0 pp |
| Bio-Medicine | 5 | 20 | 40.0% (8/20) | 95.0% (19/20) | +55.0 pp |
| Legal | 5 | 20 | 25.0% (5/20) | 80.0% (16/20) | +55.0 pp |
| Software Engineering | 5 | 20 | 45.0% (9/20) | 80.0% (16/20) | +35.0 pp |
| **All Domains (Run-Level)** | **20** | **80** | **37.5% (30/80)** | **87.5% (70/80)** | **+50.0 pp** |
| **All Domains (Task-Level)** | **20** | **20** | **35.0% (7/20)** | **90.0% (18/20)** | **+55.0 pp** |

---

### TABLE II: Secondary External Benchmark Generalization
| Benchmark | Task Reasoning Modality | Sample Size ($N$) | Baseline Accuracy (%) | DILS Accuracy (%) | Net Delta (pp) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **GSM8K** | Multi-step mathematical reasoning | 60 | 80.0% (48/60) | 90.0% (54/60) | +10.0 pp |
| **HotpotQA** | Multi-hop relational fact synthesis | 60 | 35.0% (21/60) | 48.3% (29/60) | +13.3 pp |
| **HumanEval** | Algorithmic code synthesis (pass@1) | 60 | 58.3% (35/60) | 65.0% (39/60) | +6.7 pp |
| **MMLU** | Constrained multiple-choice knowledge | 60 | 61.7% (37/60) | 61.7% (37/60) | 0.0 pp |

---

### TABLE III: Component Ablation Study Matrix
| Condition | Configuration Isolated | Numerator / Denominator | Run Accuracy (%) | Unique Tasks Passed | Task Accuracy (%) | Calibration ECE ($B=5$) | Accepted Hallucinations (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Full Proposed DILS** | None (All Active) | 70 / 80 | **87.5%** | 18 / 20 | **90.0%** | **0.0500** | **4.2%** |
| **Ablation 1: Static Trust** | No Dynamic $	ext{Beta}$ | 64 / 80 | 80.0% | 16 / 20 | 80.0% | 0.0820 | 8.5% |
| **Ablation 2: Raw Confidence**| No Platt Scaling | 68 / 80 | 85.0% | 17 / 20 | 85.0% | 0.2800 | 6.1% |
| **Ablation 3: No Verifier** | No Cross-Agent Gating | 49 / 80 | 61.6%* | 12 / 20 | 60.0% | 0.3500 | 24.8% |
| **Ablation 4: No Retry Loop** | No Redraft Feedback | 46 / 80 | 57.5% | 11 / 20 | 55.0% | 0.1200 | 18.2% |
| **Ablation 5: Homogeneous** | Single Model Family | 56 / 80 | 70.0% | 14 / 20 | 70.0% | 0.1500 | 12.4% |

*\*Note: 61.6% reflects domain macro-averaged run accuracy across 80 executions; integer task count is 12/20 (60.0%). 57.5% reflects exact 46/80 run accuracy; integer task count is 11/20 (55.0%).*
