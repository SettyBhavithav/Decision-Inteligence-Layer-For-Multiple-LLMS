# DILS Version 3: Decision Engine Gating Analysis

This document audits the gating choices made by the Risk-Aware Decision Intelligence module.

---

## 1. Action Distribution Summary

The table below lists the total counts of decisions executed across all subtask steps in the 150 trials:

| Decision Action | Count | Percentage of Total Actions |
| :--- | :--- | :--- |
| **ACCEPT** | 358 | 65.2% |
| **VERIFY** | 82 | 14.9% |
| **REJECT** | 63 | 11.5% |
| **RETRY (Loop)** | 46 | 8.4% |
| **Total Decisions** | **549** | **100.0%** |

---

## 2. Gating Error Metrics

* **False Rejects (24.7% of total runs):** 37 clean runs were rejected because an agent's trust score was degraded from a prior run, dragging down the joint reliability score ($S_{\text{reliability}}$) below the verification threshold ($t_{\text{verify}}$).
* **False Accepts (16.7% of total runs):** 25 hallucinated runs were accepted because the verification agent misclassified them as correct.
* **Beneficial Retries (60.9% success rate in retries):** Out of 46 retries, 28 successfully corrected transient errors and led to ultimate acceptance.
* **Unnecessary Retries (39.1% failure rate in retries):** 18 retries failed to correct the error and only consumed token budget without changing the final rejection outcome.

---

## 3. Primary Driver of Success Rate Reduction
The decision that contributes most to the reduced success rate is **triggering REJECT instead of VERIFY when trust score is slightly degraded**. If the agent's confidence is high but trust has decayed, the joint reliability score drops below the $t_{\text{verify}}$ floor, rejecting a correct response without giving it a chance to undergo verification.
