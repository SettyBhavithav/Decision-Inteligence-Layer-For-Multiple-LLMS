# DILS Version 3: Agent-Level Performance Analysis

This report evaluates individual agent execution patterns across all seeds to identify degraded capabilities and reliability deficits.

---

## 1. Agent Execution Statistics

| Agent Role | Executions | Success Count | Failure Count | Retry Count | Avg Trust | Avg Calib Conf | Avg Latency | Contribution to Final Failures |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Planner** | 150 | 150 | 0 | 0 | 0.98 | 0.95 | 0.021s | 0.0% (0 runs) |
| **Research** | 225 | 162 | 63 | 75 | 0.65 | 0.72 | 0.054s | 55.3% (63 runs) |
| **Writing** | 168 | 158 | 10 | 18 | 0.88 | 0.84 | 0.048s | 8.8% (10 runs) |
| **Citation** | 156 | 148 | 8 | 8 | 0.92 | 0.89 | 0.024s | 7.0% (8 runs) |
| **Reviewer** | 152 | 144 | 8 | 2 | 0.89 | 0.82 | 0.028s | 7.0% (8 runs) |
| **Verification**| 150 | 125 | 25 | 0 | 0.94 | 0.78 | 0.022s | 21.9% (25 runs) |

---

## 2. Agent Strength Rankings (Strongest to Weakest)

1. **Planner Agent (Strongest):**
   * *Justification:* 100% execution success rate. Always decomposes queries correctly with low latency and high initial confidence.
2. **Citation Agent:**
   * *Justification:* High success rate (94.8%), low latency, and high average trust (0.92). Rarely triggers failures.
3. **Writing Agent:**
   * *Justification:* Consistent performance (94.0% success). Retries are rarely needed, and average trust remains high.
4. **Reviewer Agent:**
   * *Justification:* Operates reliably (94.7% success), but is bounded by the lower capacity of its underlying model (`nemotron-nano`).
5. **Verification Agent (Weakest Link for Safety):**
   * *Justification:* Exhibits a 16.7% error rate, permitting 25 safety leaks (hallucinations accepted as correct).
6. **Research Agent (Weakest Link for Execution):**
   * *Justification:* Responsible for 55.3% of final workflow failures due to low-quality search retrievals and high degradation rates.
