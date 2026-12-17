# COMPLETE_RESULTS.md
## Overall DILS Benchmark Metrics

This report documents the absolute performance of the DILS framework across Simulation, Hybrid, and Real execution modes, incorporating advanced operational metrics.

### 1. Comprehensive Performance Ledger

| Mode | Config | Success Rate | First-Pass Success | Retry Count | Avg Retries/Task | Verification Failures | Trust Evolution (Mean) | Recovery Rate | Hallucination Rate | Bypass Rate | Latency (s) | Cost ($) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Sim** | Config 3 | 87.5% | 87.5% | 1 | 0.125 | 1 | 0.901 | 0.0% | 12.5% | 26.1% | 0.046s | $0.00013 |
| **Sim** | Config 6 | 87.5% | 87.5% | 1 | 0.125 | 1 | 0.901 | 0.0% | 12.5% | 26.1% | 0.046s | $0.00013 |
| **Sim** | Config 7 | 87.5% | 87.5% | 1 | 0.125 | 1 | 0.901 | 0.0% | 12.5% | 26.1% | 0.046s | $0.00013 |
| **Hybrid** | Config 3 | 100.0% | 100.0% | 0 | 0.000 | 0 | 0.999 | 100.0% | 0.0% | 0.0% | 2.880s | $0.00064 |
| **Hybrid** | Config 6 | 100.0% | 100.0% | 0 | 0.000 | 0 | 0.999 | 100.0% | 0.0% | 0.0% | 2.810s | $0.00064 |
| **Hybrid** | Config 7 | 100.0% | 100.0% | 0 | 0.000 | 0 | 0.999 | 100.0% | 0.0% | 0.0% | 2.720s | $0.00064 |
| **Real** | Config 3 | 100.0% | 100.0% | 0 | 0.000 | 0 | 0.996 | 100.0% | 0.0% | 8.5% | 173.893s | $0.00095 |
| **Real** | Config 6 | 100.0% | 100.0% | 0 | 0.000 | 0 | 0.999 | 100.0% | 0.0% | 3.0% | 532.259s | $0.00071 |
| **Real** | Config 7 | 100.0% | 100.0% | 0 | 0.000 | 0 | 0.999 | 100.0% | 0.0% | 8.1% | 191.947s | $0.00108 |

### 2. Metric Explanations & Scientific Value
*   **First-pass success:** Evaluates the model's raw capability on its first draft.
*   **Retry count:** Tracks the exact frequency of verifier rejections.
*   **Average retries per task:** Distinguishes weaker vs. stronger models in baseline trials.
*   **Verification failures:** Highlights the frequency of style, factual, or formatting rejections.
*   **Recovery rate:** Measures the verifier-gated self-correction success rate.
*   **Hallucination rate:** Measures the frequency of accepted hallucinated text.
*   **Bypass rate:** Highlights efficiency gains from Communication routing.
