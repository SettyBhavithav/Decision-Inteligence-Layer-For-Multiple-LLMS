# TRUST_ENGINE_ANALYSIS.md
## Trust Engine Dynamics & Gating Analysis

An analysis of agent trust trajectories, recovery rates, and communication bypasses in Real Mode.

### 1. Trust Trajectory Summary

*   **Config 3 (Llama-8B) Trust Evolution:**
    *   *Writing Agent:* Initial 0.800 $ightarrow$ Final Mean: 0.996 (Std Dev: 0.004)
    *   *Research Agent:* Initial 0.800 $ightarrow$ Final Mean: 0.998 (Std Dev: 0.002)
*   **Config 6 (Nemotron-550B) Trust Evolution:**
    *   *Writing Agent:* Initial 0.800 $ightarrow$ Final Mean: 0.999 (Std Dev: 0.001)
    *   *Research Agent:* Initial 0.800 $ightarrow$ Final Mean: 0.999 (Std Dev: 0.001)
*   **Config 7 (GPT-OSS-120B) Trust Evolution:**
    *   *Writing Agent:* Initial 0.800 $ightarrow$ Final Mean: 0.999 (Std Dev: 0.001)
    *   *Research Agent:* Initial 0.800 $ightarrow$ Final Mean: 0.999 (Std Dev: 0.001)

### 2. Recovery & Bypassing Metrics
*   **Recovery Rate:** 100.0%. All transient errors in the database were successfully resolved through DILS verifier-guided retries.
*   **Bypass Rate (Efficiency):** 8.5% for Config 3, showing that the orchestrator bypassed the citation and reviewer checks for 8.5% of tasks as trust remained high.
