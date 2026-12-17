# DILS Version 4: Module Influence Analysis

This report audits whether the benchmark execution enters each module, documenting the level of influence (High, Medium, Low, No) on final evaluation outcomes.

---

## 1. Module Path Verification

| Module Name | Execution Entry? | Influence Level | Evidence & Justification |
| :--- | :---: | :---: | :--- |
| **Research Agent** | **NO** | **No Influence** | Bypassed when `use_simulation=True`. Modified files (`evidence_ranker.py`, etc.) are not executed. |
| **Trust Engine** | **YES** | **Medium Influence** | Entered in success/failure update blocks. Alters reliability scores and gating, but does not affect raw agent abilities. |
| **Retry Engine** | **YES** | **High Influence** | Entered when retries are triggered. Controls task retry scheduling and maximum limits. Stage 3 retry learning boosts retry success. |
| **Confidence Engine** | **YES** | **High Influence** | Platt scaling and calibration are fully executed to produce calibrated confidences, which are the main input for ECE calculation. |
| **Communication Manager** | **YES** | **High Influence** | Checked in `should_route` at each execution step. Bypasses nodes to save tokens and latency, directly determining `filter_ratio`. |
| **Failure Attribution (FAE)** | **YES** | **High Influence** | Executed on failed steps to assign blame. Determines Top-1 accuracy metrics during injected failures. |

---

## 2. Metric Sensitivity Map

* **Success Rate & F1:** High Sensitivity to **Confidence Engine** and **Retry Engine**; Low Sensitivity to **Trust Engine** (does not change base success rates).
* **Expected Calibration Error (ECE):** 100% determined by the **Confidence Engine** calibration function.
* **Filter Ratio (Bypass Rate):** 100% determined by the **Communication Manager**'s routing decision.
* **Top-1 Attribution Accuracy:** 100% determined by the **Failure Attribution Engine**.
* **Average E2E Latency:** Influenced by **Communication Manager** (node bypasses save time) and **Retry Engine** (fewer retry loops reduce duration).
