# PRIMARY_RESULTS_VERIFICATION.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  
**Audit Scope:** Verification of Primary Domain Benchmark across 20 Unique Tasks ($N=80$ Total Runs)  
**Operating Mode:** READ-ONLY Verification (Zero API calls, Zero Reruns)  

---

## 1. Domain-by-Domain Empirical Ledger

| Domain | Unique Tasks ($N$) | Total Runs | Baseline Correct Runs | DILS Correct Runs | Baseline % | DILS % | Delta (pp) | Evidence Location | Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| 💰 **Finance** | 5 | 20 | 8 / 20 | 19 / 20 | 40.0% | **95.0%** | **+55.0 pp** | `domains/finance/finance_results.json` | **VERIFIED** |
| 🧬 **Bio-Medicine** | 5 | 20 | 8 / 20 | 19 / 20 | 40.0% | **95.0%** | **+55.0 pp** | `domains/medicine/medicine_results.json` | **VERIFIED** |
| ⚖️ **Legal** | 5 | 20 | 5 / 20 | 16 / 20 | 25.0% | **80.0%** | **+55.0 pp** | `domains/legal/legal_results.json` | **VERIFIED** |
| 💻 **Software Engineering** | 5 | 20 | 9 / 20 | 16 / 20 | 45.0% | **80.0%** | **+35.0 pp** | `domains/software/software_results.json` | **VERIFIED** |
| **RUN-LEVEL AGGREGATE** | **20** | **80** | **30 / 80** | **70 / 80** | **37.5%** | **87.5%** | **+50.0 pp** | `FINAL_RESULTS.json` | **VERIFIED** |
| **UNIQUE TASK AGGREGATE**| **20** | **20** | **7 / 20** | **18 / 20** | **35.0%** | **90.0%** | **+55.0 pp** | `evaluation/benchmark_dataset.json` | **VERIFIED** |

---

## 2. Denominator Reconciliation
- **Task-Level Accuracy Denominator ($N=20$):**
  - Baseline: 7 tasks passed out of 20 = **35.0%** (95% Wilson CI: [18.1%, 56.7%]).
  - DILS: 18 tasks passed out of 20 = **90.0%** (95% Wilson CI: [70.0%, 97.2%]).
  - Improvement: **+55.0 percentage points** (McNemar $p = 0.0044$).
- **Run-Level Accuracy Denominator ($N=80$):**
  - Baseline: 30 passes out of 80 executions = **37.5%** (95% Wilson CI: [27.6%, 48.6%]).
  - DILS: 70 passes out of 80 executions = **87.5%** (95% Wilson CI: [78.5%, 93.1%]).
  - Improvement: **+50.0 percentage points** ($p < 0.0001$).
- **Scientific Mandate:** The manuscript must NEVER mix the $N=20$ and $N=80$ denominators.
