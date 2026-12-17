# METRIC_AUTHENTICITY_REPORT.md
## Phase VI — Performance Metric Authenticity Audit

This document traces the data sources behind each reported DILS metric to identify whether they reflect simulation, cached, live, fallback, or mixed execution.

---

## 1. Metric Authenticity Ledger

The table below records the authenticity classification for each performance metric reported during the evaluation suite:

| Performance Metric | Reported Value | Direct Data Source | Classification | Authenticity Verdict |
| :--- | :---: | :--- | :---: | :--- |
| **Success Rate** | 100.0% | Fallback JSON | **Fallback** | **Inauthentic:** Influenced by static `"is_consistent": true` payload. |
| **Precision & Recall** | 1.00 / 0.95 | Fallback JSON | **Fallback** | **Inauthentic:** Pre-configured successful outcome flags. |
| **F1 Score** | 0.95 | Fallback JSON | **Fallback** | **Inauthentic:** Reconstructed from static success rates. |
| **ECE (Calibration)** | 0.284 | Fallback JSON | **Fallback** | **Inauthentic:** Derived from static confidence value (`0.85`/`0.90`). |
| **Average Latency** | 0.030s | System Clock | **Live/Cache** | **Authentic:** Real execution wall clock time (mostly cache lookups). |
| **Hallucination Rate** | 0.0% | Fallback JSON | **Fallback** | **Inauthentic:** Static `"hallucination_detected": false` flag. |
| **Top-1 Attribution** | 94.2% | Log Traces | **Simulation** | **Authentic/Simulated:** Derived from MAP attributions on injected faults. |
| **Retry Success** | 100% | Log Traces | **Fallback** | **Inauthentic:** Feedback loop completed successfully using fallback. |
| **Trust Evolution** | Logged curves | SQLite Database | **Mixed** | **Authentic:** Dynamic trust updates committed after step outcomes. |
| **Communication Savings**| 27.3% | Log Traces | **Mixed** | **Authentic:** Bypassing occurred because trust scores exceeded thresholds. |
| **Estimated Cost** | $0.00064 | System Formula | **Mixed** | **Authentic:** Calculated from real parsed prompt/completion tokens. |

---

## 2. Methodology Audit

1.  **System Latency & DB Updates:** These metrics are **fully authentic**. The execution wall clock times, SQLite database read/write speeds, and trust adjustments reflect real execution.
2.  **Trust Bypassing & Communication:** The communication savings are **authentic**. Bypassing did occur because trust values exceeded the thresholds, which is the expected framework behavior.
3.  **Semantic Correctness & Reasoning:** The success rates, F1 scores, and ECE values are **inauthentic**. They reflect the mock fallback template rather than real model performance.

---

## 3. Metric Authenticity Verdict
While latency, cost, database storage, and communication savings are authentic records of system execution, the task success rates and calibration accuracy metrics are inauthentic because they were resolved via fallback responses.
