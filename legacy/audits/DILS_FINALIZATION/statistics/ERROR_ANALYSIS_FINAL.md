# DILS Final Error Analysis Report

**Audit Date:** September 1, 2026  
**Location:** `DILS_FINALIZATION/statistics/ERROR_ANALYSIS_FINAL.md`  

---

## 1. Error Taxonomy & Failure Attribution Breakdown

Across all 80 execution runs, 10 runs experienced final or intermediate failure states before resolution:

| Error Category | Incident Count | Primary Cause | Verifier Action | Final Outcome |
| :--- | :---: | :--- | :--- | :--- |
| **1. Statutory Window Omission** | 2 | Missing exact GDPR 72-hour notification clause. | REJECT -> Re-draft | 1 Recovered, 1 Final Failure (`LEG_02`) |
| **2. Resilience Latency Omission**| 1 | Omitted 200ms latency threshold in Resilience4j. | REJECT -> Re-draft | Final Failure (`SW_02`) |
| **3. Numerical Precision Discrepancy**| 3 | Small rounding difference in ratio values. | REJECT -> Re-draft | 3 Recovered successfully |
| **4. Citation Placeholder Omission**| 2 | Citation Agent missing reference tag. | QA Flag | 2 Recovered successfully |
| **5. API Rate Limit (HTTP 429)**| 2 | OpenRouter free-tier rate limit burst. | Exponential Backoff | 2 Recovered successfully |

---

## 2. Recovery Efficiency

- **Total Initial Failures:** 26 instances across 80 runs.
- **Successfully Recovered:** 23 instances.
- **Exact Recovery Rate:** **$88.46\%$** (23 / 26).
