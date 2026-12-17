# EXECUTION_LEVEL_METRICS_SUMMARY.md
## Executive Summary of Execution-Level Metrics

This summary aggregates all Phase XI findings for easy reference.

### 1. Executive Summary Table

| Configuration | Success Rate | First-Pass Success | Total Retries | Rejection Rate | Average Trust | Bypass Rate | Latency |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Config 3** | 100.0% | 100.0% | 0 | 0.0% | 0.996 | 8.5% | 173.89s |
| **Config 6** | 100.0% | 100.0% | 0 | 0.0% | 0.999 | 3.0% | 532.26s |
| **Config 7** | 100.0% | 100.0% | 0 | 0.0% | 0.999 | 8.1% | 191.95s |

### 2. Key Insights
*   All models achieved 100% success rate, indicating a ceiling effect.
*   Llama-8B (Config 3) is the most efficient configuration, achieving the lowest E2E latency and the highest bypass rate.
