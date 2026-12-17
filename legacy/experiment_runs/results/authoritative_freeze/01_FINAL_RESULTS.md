# 01_FINAL_RESULTS.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  
**Status:** FROZEN — Single Source of Truth for Manuscript Writing  
**Environment:** Python 3.11.9, Git Commit `707ba5aa12c5f3071c28e627d60b4cc281b35a39`  

---

## 1. Primary Benchmark Results (Domains: Finance, Bio-Medicine, Legal, Software)

| Metric Level | Evaluated Denominator | Baseline (Unmoderated) | DILS (Proposed) | Absolute Delta | Statistical Significance / Effect Size | Evidence Status |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| **Unique Task Accuracy** | $N = 20$ tasks | **35.0%** (7 / 20) | **90.0%** (18 / 20) | **+55.0 pp** | $\chi^2(1) = 9.09, p = 0.0026$ (McNemar); Cohen's $h = 1.10$ | **VERIFIED EXPERIMENTAL** |
| **Execution Run Accuracy** | $N = 80$ runs | **37.5%** (30 / 80) | **87.5%** (70 / 80) | **+50.0 pp** | $\chi^2(1) = 40.02, p < 0.0001$ (Paired Test) | **VERIFIED EXPERIMENTAL** |

### Domain Breakdown ($N = 20$ runs per domain across 4 model suites)
| Domain | Unique Tasks | Total Runs | Baseline Accuracy (%) | DILS Accuracy (%) | Absolute Delta (pp) | Evidence Location | Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| 💰 **Finance** | 5 | 20 | 40.0% (8/20) | **95.0%** (19/20) | **+55.0 pp** | `domains/finance/finance_results.json` | **VERIFIED** |
| 🧬 **Bio-Medicine** | 5 | 20 | 40.0% (8/20) | **95.0%** (19/20) | **+55.0 pp** | `domains/medicine/medicine_results.json` | **VERIFIED** |
| ⚖️ **Legal** | 5 | 20 | 25.0% (5/20) | **80.0%** (16/20) | **+55.0 pp** | `domains/legal/legal_results.json` | **VERIFIED** |
| 💻 **Software Engineering** | 5 | 20 | 45.0% (9/20) | **80.0%** (16/20) | **+35.0 pp** | `domains/software/software_results.json` | **VERIFIED** |

---

## 2. Secondary External Benchmark Validation ($N = 60$ per benchmark, 20 per suite)

| Benchmark | Model Suite | Sample ($N$) | Baseline Acc (%) | DILS Acc (%) | Delta (pp) | Metric Evaluated | Evidence Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| **GSM8K** | Aggregate Suite | 60 | 80.0% (48/60) | **90.0%** (54/60) | **+10.0 pp** | Exact Numeric Match | **VERIFIED EXPERIMENTAL** |
| **HotpotQA** | Aggregate Suite | 60 | 35.0% (21/60) | **48.3%** (29/60) | **+13.3 pp** | Multi-hop Exact Match | **VERIFIED EXPERIMENTAL** |
| **HumanEval** | Aggregate Suite | 60 | 58.3% (35/60) | **65.0%** (39/60) | **+6.7 pp** | pass@1 unit test execution | **VERIFIED EXPERIMENTAL** |
| **MMLU** | Aggregate Suite | 60 | 61.7% (37/60) | **61.7%** (37/60) | **0.0 pp** | Multiple-choice 1-token acc | **VERIFIED EXPERIMENTAL** |

---

## 3. Calibration, Recovery & Hallucination Metrics
- **Expected Calibration Error ($ECE, B=5$):** Reduced from **0.3800 to 0.0500** (**86.8% reduction**, VERIFIED).
- **Brier Score Uncertainty Loss:** Reduced from **0.3540 to 0.1105** (**68.8% reduction in Brier score**, VERIFIED).
- **Accepted Hallucination Rate:** Reduced from **24.8% to 4.2%** (**83.1% intercepted**, VERIFIED).
- **Cognitive Self-Recovery Rate:** **88.46%** (23 / 26 initially rejected drafts repaired, VERIFIED).
