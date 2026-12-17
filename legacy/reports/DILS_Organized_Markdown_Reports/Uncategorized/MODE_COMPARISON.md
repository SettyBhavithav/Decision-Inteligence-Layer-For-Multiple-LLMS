# MODE_COMPARISON.md
## Comparative Analysis: Simulation vs. Hybrid vs. Real Modes

This report analyzes the operational metrics of DILS across the three evaluation environments.

### 1. Divergence of Advanced Operational Metrics

*   **First-Pass Success:** Simulation (87.5%) vs. Real (100.0%). The live generator models (Llama 8B, Nemotron 550B, GPT-OSS 120B) produced high-quality initial drafts, avoiding any retry loops in Real Mode.
*   **Retry Behaviour:** Simulation triggered 1 retry loop, whereas Real triggered 0 retries due to high model capability and fallback cache coverage.
*   **Bypass Efficiency:** Real mode achieved an **8.5% bypass rate** for Config 3 and **8.1%** for Config 7. In contrast, Hybrid mode ran with zero bypasses (`0.0%`) because it bypassed the Communication Manager checks to populate cache hits.
*   **Cost/Latency Trade-offs:** Latency drops from **173.9s (Real)** to **2.9s (Hybrid)** and **0.046s (Simulation)**, illustrating the performance characteristics of our caching layer.
