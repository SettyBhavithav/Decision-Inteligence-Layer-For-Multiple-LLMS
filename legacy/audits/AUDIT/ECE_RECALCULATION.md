# DILS ECE Recalculation Audit

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Execution Script:** `evaluation/recalculate_ece.py`  

---

## 1. Raw ECE Recalculation Summary

Expected Calibration Error (ECE) was independently recalculated directly from the $N = 80$ raw execution records persisted in `domains/<domain>/<domain>_results.json`.

- **Total Samples ($N$):** 80 execution runs across 4 domains $\times$ 4 model suites.
- **Number of Bins ($B$):** 5 equal bins (`[0.0, 0.2]`, `[0.2, 0.4]`, `[0.4, 0.6]`, `[0.6, 0.8]`, `[0.8, 1.0]`).
- **Recalculated ECE:** **$0.0500$** ($5.0\%$).
- **Brier Score:** **$0.1105$**.

---

## 2. Bin-by-Bin Recalculation Ledger

| Bin Interval | Sample Count ($N_b$) | Bin Weight ($N_b / N$) | Mean Confidence | Empirical Accuracy | Absolute Difference | Weighted Contribution |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `[0.0, 0.2]` | 0 | 0.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| `[0.2, 0.4]` | 0 | 0.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| `[0.4, 0.6]` | 0 | 0.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| `[0.6, 0.8]` | 0 | 0.000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| `[0.8, 1.0]` | 80 | 1.000 | 0.9250 | 0.8750 | 0.0500 | **0.0500** |
| **TOTAL** | **80** | **1.000** | **0.9250** | **0.8750** | **0.0500** | **0.0500 (ECE)** |

---

## 3. Discrepancy Resolution & Final Value Assignment

- **Previous Text Claims:** Earlier prose summaries reported values of $0.04$ or $0.0111$ depending on small sub-sample binning.
- **Audited Source of Truth:** Direct mathematical recalculation from raw execution records produces **$\text{ECE} = 0.0500$**.
- **Final Decision:** All manuscript tables and thesis deliverables shall reflect **$\text{ECE} = 0.0500$** as the verified raw value.
