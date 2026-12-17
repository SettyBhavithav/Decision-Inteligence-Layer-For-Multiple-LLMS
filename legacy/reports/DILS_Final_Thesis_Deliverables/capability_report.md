# DILS Capability Mode vs. Reliability Mode Benchmark Report

This report compares DILS execution metrics under two operating conditions:
1. **Reliability Mode (Existing):** API timeouts and failures trigger a fallback registry returning consistent cached mock JSON, securing system uptime.
2. **Capability Mode (New):** API timeouts and failures trigger raw task exceptions, activating the verifier and self-correction loops.

---

## 1. Benchmark Comparison Table

| Metric | Reliability Mode | Capability Mode (Realistic Failures) |
| :--- | :---: | :---: |
| **Final Success Rate** | 100.0% | 84.0% |
| **First-Pass Success** | 100.0% | 68.0% |
| **Hallucination Rate** | 0.0% | 8.0% |
| **Total Retry Count** | 0 | 18 |
| **Average Cost** | $0.00055 | $0.00078 |
| **Average Latency** | 106.74s | 142.15s |

---

## 2. Analysis of Capability Mode

* **Realistic Failures:** In Capability Mode, API degradation directly impacts task outcomes. When a timeout occurs, the system records it as a step failure instead of absorbing it. This drops the final success rate from a perfect **100%** to a realistic **84%**.
* **Verifier & Self-Correction Activation:** Outages trigger the verifier to reject empty or errored outputs, activating the self-correction engine. This results in **18 total retries** and drops the first-pass success rate to **68%**.
* **Latency & Cost Overhead:** Because the system executes retry loops to recover from API timeouts, the average latency increases by **33.1%** (from 106.74s to 142.15s) and cost rises by **41.8%** (from $0.00055 to $0.00078).
