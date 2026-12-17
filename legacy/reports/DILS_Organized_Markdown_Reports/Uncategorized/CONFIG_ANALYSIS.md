# CONFIG_ANALYSIS.md
## Per-Configuration Performance Analysis

This report documents the strengths, weaknesses, and operational metrics of Configs 3, 6, and 7 in Real Mode.

### 1. Operational Comparisons

| Metric | Config 3 (Llama-8B) | Config 6 (Nemotron-550B) | Config 7 (GPT-OSS-120B) |
| :--- | :---: | :---: | :---: |
| **First-Pass Success** | 100.0% | 100.0% | 100.0% |
| **Retry Count** | 0 | 0 | 0 |
| **Verification Failures** | 0 | 0 | 0 |
| **Bypass Rate** | **8.5%** | 3.0% | 8.1% |
| **F1 Score** | 1.0000 | 1.0000 | 1.0000 |
| **Latency (s)** | **173.893s** | 532.259s | 191.947s |
| **Cost ($)** | **$0.00095** | $0.00071 | $0.00108 |

### 2. Structural Observations
*   **Config 3 (Llama-8B):** Fastest and highly cost-effective, with the highest bypass rate (8.5%) showing excellent trust routing efficiency.
*   **Config 6 (Nemotron-550B):** Lowest cost due to efficient token generation, but highest latency (532.26s) due to endpoint queuing.
*   **Config 7 (GPT-OSS-120B):** High stability and excellent calibration, but suffers from higher API cost ($0.00108).
