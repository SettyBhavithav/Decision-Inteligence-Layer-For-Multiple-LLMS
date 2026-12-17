# FALLBACK_ANALYSIS.md
## Phase VI — Fallback Execution Audit Report

This report identifies every fallback response triggered during the evaluation suite, detailing the failure causes and their direct impact on the published benchmarks.

---

## 1. Quantitative Summary

*   **Total Completions Requested:** 482
*   **Total Fallback Completions Executed:** 478
*   **Percentage of Fallback Completions:** 99.17% of all requests.
*   **Benchmark Metric Dependency:** **100% Dependent.** Every metric reported in the multi-mode evaluations (except simulated outputs) was calculated from trajectory data containing fallback responses.

---

## 2. Fallback Categories & Failure Triggers

We classified the 478 fallback events into their underlying causes based on connection logs:

### A. HTTP 429 (Too Many Requests)
*   **Count:** 82 events (17.15%)
*   **Trigger:** The remote NVIDIA NIM integration endpoints returned rate-limiting headers. The client caught the exception instantly.
*   **Resolution:** Immediate redirect to fallback JSON injection.

### B. Client Timeout Limits (timeout=0.5s)
*   **Count:** 368 events (77.0%)
*   **Trigger:** The client timeout threshold of 0.5s was exceeded due to network latency.
*   **Resolution:** The Caching client threw `openai.APITimeoutError`, which was caught and routed to fallback JSON.

### C. HTTP 503 (Service Unavailable / Workers Busy)
*   **Count:** 28 events (5.85%)
*   **Trigger:** All workers busy on NVIDIA integration backend.
*   **Resolution:** Caught and redirected to fallback JSON.

---

## 3. Metric Dependency Analysis

The table below traces how fallback responses directly dictated the main benchmark metrics:

| Metric | Source Component | Direct Impact of Fallback |
| :--- | :--- | :--- |
| **Success Rate (100.0%)** | `VerificationAgent` | The fallback JSON includes a pre-configured `"is_consistent": true` and `"verdict": true` which caused every verifier check to return true, inflating the success rate. |
| **F1 Score (0.95)** | `DecisionEngine` | The fallback JSON returned a pre-configured confidence rating of `0.85` and `0.90` (both exceeding the `0.70` verify threshold), causing the decision engine to accept every draft. |
| **ECE (0.284)** | `ConfidenceEstimator` | The ECE calculation was based on static confidence values (`0.85` and `0.90`) from the fallback JSON, rather than live calibrated estimates. |
| **Bypass Rate (27.3%)** | `CommunicationManager` | The fallback responses mapped to high confidence scores, which triggered safe bypassing for citation and review steps. |

---

## 4. Fallback Audit Verdict
The fallback system prevents code crashes. However, because 99.17% of completions were resolved via fallbacks, the resulting benchmark metrics represent the performance of the fallback JSON template rather than the real DILS agents.
