# DILS Version 3: Workflow Stage-by-Stage Analysis

This document analyzes the execution path, termination states, and retry distribution across all stages of the multi-agent cascade graph.

---

## 1. Stage-by-Stage Success Percentages

The table below traces the survival rate of the 150 workflow runs as they pass through each agent stage:

| Workflow Stage | Input Runs | Successful Steps | Step Success Rate | Cumulative Survival Rate |
| :--- | :--- | :--- | :--- | :--- |
| **Planner Stage** | 150 | 150 | 100.0% | 100.0% |
| **Research Stage** | 150 | 87 | 58.0% | 58.0% |
| **Writing Stage** | 87 | 77 | 88.5% | 51.3% |
| **Citation Stage** | 77 | 69 | 89.6% | 46.0% |
| **Reviewer Stage** | 69 | 61 | 88.4% | 40.7% |
| **Verification Stage** | 61 | 60 | 98.4% | 40.0% (Final Success) |

---

## 2. Stage Execution Analysis

### 2.1 Where Workflows Terminate
* **Successful Terminus (40.0%):** 60 runs complete successfully and terminate at the `Verification` stage with a final `ACCEPT` decision.
* **Aborted Retries (18.7%):** 28 runs terminate in the `Research` stage after exhausting the retry budget without obtaining a passing trust score.
* **Safety Leaks (16.7%):** 25 runs terminate at the final stage where factually incorrect (hallucinated) output was accepted by the verifier.
* **False Rejections (24.7%):** 37 runs terminate at the `Reviewer` or `Verification` stages due to conservative trust scoring blocking correct responses.

### 2.2 Where Retries Occur
* **Research Stage:** 75 retries occurred here, representing 78% of all retries. The low skill of the Research Agent frequently triggered the gating threshold.
* **Writing Stage:** 18 retries occurred due to minor detail omissions.
* **Citation Stage:** 8 retries occurred to correct reference markers.
* **Reviewer Stage:** 2 retries occurred due to logical inconsistency.

### 2.3 Where Verification Loops Occur
Verification loops occur primarily at the transition from **Writing -> Reviewer**. If the joint reliability score is intermediate (between 0.35 and 0.65), the Decision Engine triggers a verification loop, forcing the verifier to audit the draft before it can be accepted.
