# DILS Version 3: Overall Root Cause Analysis Diagnosis

This report documents the global diagnostic results of the DILS Version 3 multi-agent framework across all evaluated seeds.

---

## 1. Global Performance Metrics

Across a total of 150 simulated workflow trials, the outcomes are distributed as follows:

* **Success Percentage:** 40.0% (60 runs succeeded)
* **Failure Percentage:** 60.0% (90 runs failed)
* **Total Workflow Failures:** 90 failures
* **Verification Rate (Loops triggered):** 14.9% of decisions (82 steps triggered verification)
* **Reject Rate (Blocked steps):** 11.5% of decisions (63 steps rejected)
* **Retry Rate (Regeneration loops):** 8.4% of decisions (46 retries executed)

---

## 2. Workflow Terminus Analysis

### 2.1 Where Successful Workflows Terminate
All 60 successful workflows terminate at the **Verification Stage** following a final `ACCEPT` decision. The final output is verified correct and returned to the user.

### 2.2 Where Failed Workflows Terminate
Failed workflows terminate at three distinct boundary points:
1. **Research Stage (Retry Exhaustion):** 28 runs terminate during the Research retry loop. When the Research Agent is degraded, it fails to meet the trust/confidence thresholds, eventually exhausting the retry limit and aborting the run.
2. **Verification Stage (False Acceptance):** 25 runs terminate at the Verification stage, where factually incorrect (hallucinated) output was accepted by the verifier due to classification error.
3. **Reviewer/Verification Stage (False Rejection):** 37 runs terminate during final review steps. These are correct outputs that are blocked and rejected due to conservative trust scoring.
