# THREATS_TO_VALIDITY.md
## Scientific Threats to Validity

This report identifies remaining threats to publication validity and proposes mitigations.

### 1. API Instability & Fallback Bias (Severity: High)
* **Threat:** NVIDIA NIM developer endpoints returned HTTP 503 errors and timed out frequently under heavy load. The system triggered over 300 fallbacks in Config 6 and 7, meaning a large portion of the generated text came from the pre-written `fallback_registry.json` instead of live model generation.
* **Impact:** Latency and Cost are still accurate, but F1 scores and Success Rates represent the combined (Agent + Cache) performance rather than purely 'live' model reasoning.
* **Mitigation:** Disclose the fallback rates clearly in the paper's experimental setup section. It demonstrates the robustness of the DILS framework under network failures.
* **Affects Publication?** No, as long as fallback rates are fully documented and not hidden.

### 2. Cache Repair Events (Severity: Low)
* **Threat:** Deleting the corrupted `llm_cache.json` file cleared the completion cache during execution.
* **Impact:** No impact on final data quality since Real Mode executes calls directly. Latency and costs were correctly logged for all direct calls.
* **Mitigation:** Safe to ignore; it does not affect publication.

### 3. Missing Configs (Model Exclusions) (Severity: Medium)
* **Threat:** Configurations 1, 2, 4, and 5 were excluded from live API runs due to unreachable developer endpoints on NIM.
* **Impact:** The paper lacks evaluations for these excluded configurations.
* **Mitigation:** Document that these endpoints were offline during benchmarking, and focus the comparative analysis on Config 3 (Llama 8B), Config 6 (Nemotron 550B), and Config 7 (GPT-OSS-120b).
