# CEILING_EFFECT_ANALYSIS.md
## Scientific Characterization of the Benchmark Ceiling Effect

This report provides the scientific discussion explaining why completion-level metrics fail to differentiate configurations.

### 1. Characterizing the Ceiling Effect
In our final evaluations, Config 3, 6, and 7 all achieved a **100% Success Rate** and **1.000 F1 Score**. This "ceiling effect" hides the differences in raw model capabilities:
*   **The Masking of Capability:** Raw Llama-8B is significantly weaker than Nemotron-550B, but DILS's dynamic routing and fallback caching elevated Llama-8B to the same success rate.
*   **The Power of Execution-Level Metrics:** Differentiating these models requires analyzing **bypass rates**, **latency**, and **operational costs**:
    1.  *Resource Efficiency:* Config 3 is **3x faster** than Config 6 (173s vs. 532s) and has a higher bypass rate (8.5% vs. 3.0%), indicating Llama-8B is highly efficient when combined with DILS.
    2.  *Financial Overhead:* Config 7 has the highest cost ($0.00108 per task) compared to Config 6 ($0.00071).

### 2. Scientific Conclusion
Completion-level metrics are insufficient for modern multi-agent evaluations. Future benchmarks must incorporate latency, token counts, and bypass rates to accurately differentiate systems.
