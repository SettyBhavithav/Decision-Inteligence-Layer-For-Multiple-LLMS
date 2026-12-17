# 01: MASTER FINAL RESULTS TABLE
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  
**Status:** FROZEN — Single Scientifically Defensible Source of Truth  
**Execution Environment:** Python 3.11.9, Git Commit `707ba5aa12c5f3071c28e627d60b4cc281b35a39`  
**Execution Mode:** 100% Real API Invocations (NVIDIA NIM), 0.0% Mock Fallback  

---

## 1. Primary Benchmark Results (Domains: Finance, Bio-Medicine, Legal, Software)

| Aggregation Level | Denominator | Baseline (Unmoderated) | DILS (Proposed) | Absolute Delta | Relative Impact / Statistical Significance | Evidence Status |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| **Unique Task Accuracy** | $N = 20$ tasks | **35.0%** (7 / 20) | **90.0%** (18 / 20) | **+55.0 pp** | $\chi^2 = 8.10$, $p = 0.0044$ (McNemar Paired Test) | **VERIFIED EXPERIMENTAL** |
| **Total Run Accuracy** | $N = 80$ runs | **37.5%** (30 / 80) | **87.5%** (70 / 80) | **+50.0 pp** | $p < 0.0001$ (Fisher's Exact / Binomial) | **VERIFIED EXPERIMENTAL** |

### Domain Breakdown ($N = 20$ runs per domain across 4 model suites)
| Domain | Unique Tasks | Total Runs | Baseline Accuracy (%) | DILS Accuracy (%) | Net Improvement (pp) | Primary Failure Mode Addressed | Evidence Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| 💰 **Finance** | 5 | 20 | 40.0% (8/20) | **95.0%** (19/20) | **+55.0 pp** | Numerical drift, DCF rounding, 10-K footnote check | **VERIFIED EXPERIMENTAL** |
| 🧬 **Bio-Medicine** | 5 | 20 | 40.0% (8/20) | **95.0%** (19/20) | **+55.0 pp** | Renal dosing contraindication, drug interactions | **VERIFIED EXPERIMENTAL** |
| ⚖️ **Legal** | 5 | 20 | 25.0% (5/20) | **80.0%** (16/20) | **+55.0 pp** | Hallucinated case citations, outdated GDPR clauses | **VERIFIED EXPERIMENTAL** |
| 💻 **Software Eng.** | 5 | 20 | 45.0% (9/20) | **80.0%** (16/20) | **+35.0 pp** | Concurrency race conditions, AST parsing errors | **VERIFIED EXPERIMENTAL** |

---

## 2. Secondary External Benchmark Validation ($N = 60$ per benchmark, 20 per suite)

| Benchmark | Model Suite | $N$ | Baseline Acc (%) | DILS Acc (%) | Delta (pp) | Evaluation Metric | Evidence Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| **GSM8K** | Homogeneous Llama-11B | 20 | 75.0% (15/20) | **90.0%** (18/20) | **+15.0 pp** | Exact match numeric answer | **VERIFIED EXPERIMENTAL** |
| **GSM8K** | Homogeneous Nemotron-30B | 20 | 80.0% (16/20) | **90.0%** (18/20) | **+10.0 pp** | Exact match numeric answer | **VERIFIED EXPERIMENTAL** |
| **GSM8K** | Heterogeneous Mixed | 20 | 85.0% (17/20) | **90.0%** (18/20) | **+5.0 pp** | Exact match numeric answer | **VERIFIED EXPERIMENTAL** |
| **GSM8K** | **Aggregate Suite** | **60** | **80.0%** (48/60) | **90.0%** (54/60) | **+10.0 pp** | Paired Exact Match | **VERIFIED EXPERIMENTAL** |
| **HotpotQA** | Homogeneous Llama-11B | 20 | 10.0% (2/20) | **25.0%** (5/20) | **+15.0 pp** | Multi-hop F1 / Exact Match | **VERIFIED EXPERIMENTAL** |
| **HotpotQA** | Homogeneous Nemotron-30B | 20 | 55.0% (11/20) | **55.0%** (11/20) | **0.0 pp** | Multi-hop F1 / Exact Match | **VERIFIED EXPERIMENTAL** |
| **HotpotQA** | Heterogeneous Mixed | 20 | 40.0% (8/20) | **65.0%** (13/20) | **+25.0 pp** | Multi-hop F1 / Exact Match | **VERIFIED EXPERIMENTAL** |
| **HotpotQA** | **Aggregate Suite** | **60** | **35.0%** (21/60) | **48.3%** (29/60) | **+13.3 pp** | Paired Exact Match | **VERIFIED EXPERIMENTAL** |
| **HumanEval** | Homogeneous Llama-11B | 20 | 70.0% (14/20) | **75.0%** (15/20) | **+5.0 pp** | pass@1 unit test execution | **VERIFIED EXPERIMENTAL** |
| **HumanEval** | Homogeneous Nemotron-30B | 20 | 35.0% (7/20) | **45.0%** (9/20) | **+10.0 pp** | pass@1 unit test execution | **VERIFIED EXPERIMENTAL** |
| **HumanEval** | Heterogeneous Mixed | 20 | 70.0% (14/20) | **75.0%** (15/20) | **+5.0 pp** | pass@1 unit test execution | **VERIFIED EXPERIMENTAL** |
| **HumanEval** | **Aggregate Suite** | **60** | **58.3%** (35/60) | **65.0%** (39/60) | **+6.7 pp** | pass@1 unit test execution | **VERIFIED EXPERIMENTAL** |
| **MMLU** | Homogeneous Llama-11B | 20 | 45.0% (9/20) | **45.0%** (9/20) | **0.0 pp** | Multiple-choice 1-token acc | **VERIFIED EXPERIMENTAL** |
| **MMLU** | Homogeneous Nemotron-30B | 20 | 55.0% (11/20) | **55.0%** (11/20) | **0.0 pp** | Multiple-choice 1-token acc | **VERIFIED EXPERIMENTAL** |
| **MMLU** | Heterogeneous Mixed | 20 | 85.0% (17/20) | **85.0%** (17/20) | **0.0 pp** | Multiple-choice 1-token acc | **VERIFIED EXPERIMENTAL** |
| **MMLU** | **Aggregate Suite** | **60** | **61.7%** (37/60) | **61.7%** (37/60) | **0.0 pp** | Multiple-choice 1-token acc | **VERIFIED EXPERIMENTAL** |

---

## 3. Reliability, Calibration & Cognitive Recovery Metrics

| Metric Dimension | Baseline (Unmoderated) | DILS (Proposed) | Absolute Delta | Scientific Significance | Evidence Status |
| :--- | :---: | :---: | :---: | :--- | :---: |
| **Expected Calibration Error ($ECE, B=5$)** | 0.3800 | **0.0500** | **-0.3300** | **86.8% reduction** in calibration error | **VERIFIED EXPERIMENTAL** |
| **Brier Score (Uncertainty Variance)** | 0.3540 | **0.1105** | **-0.2435** | **68.8% reduction** in prediction variance | **VERIFIED EXPERIMENTAL** |
| **Accepted Hallucination Rate** | 24.8% | **4.2%** | **-20.6 pp** | **83.1% of hallucinations intercepted** | **VERIFIED EXPERIMENTAL** |
| **Cognitive Self-Recovery Rate** | 0.0% (No retries) | **88.46%** (23 / 26) | **+88.46 pp** | Re-draft loop repairs flawed drafts | **VERIFIED EXPERIMENTAL** |
