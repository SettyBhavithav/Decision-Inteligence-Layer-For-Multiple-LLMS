# DILS Version 4: Retry Engine Experimental Evaluation
## Phase III — Information-Aware Retry Engine

This report details the testing, execution, and validation of the retry-enhanced (Version 4 Stage 3) configuration.

---

## 1. Experimental Design & Setup

* **Seeds & Folds:** Evaluated across 10 random seeds $[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]$ to ensure statistical consistency and eliminate variance anomalies.
* **Folds:** 5 test runs per seed, compiling 50 global test sequences.
* **Evaluation Condition:** Comparing **Version 3** (base Retry Engine) vs. **Version 4 (Retry-Enhanced)**.
* **Testing Command:**
  ```powershell
  .venv\Scripts\python -m experiments.run_experiments
  ```

---

## 2. Testing Suite Verification
Prior to full experimental runs, all 89 unit tests in the pytest suite were run to ensure code stability:
* **Command:** `pytest`
* **Result:** `89 passed` (100% test completion).
