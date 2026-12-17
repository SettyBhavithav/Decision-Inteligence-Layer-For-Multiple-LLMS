# RESULT_VALIDATION.md
## Phase VI — Result Validation & Forensic Diagnosis

This document investigates why all seven configurations (Config 1 to Config 7) reported identical success rates, ECE, bypass rates, and costs during the runner execution.

---

## 1. Forensic Root Cause Analysis

We identified three primary factors that caused the configurations to report identical metrics:

### A. Submodule Model Parameter Lock-in (Primary Code Issue)
*   **The Bug:** In the agent classes (e.g., `ResearchAgent`, `WritingAgent`, etc.), the constructors instantiate their helper submodules using the default class parameter `model` rather than `self.model` (the value loaded from `config/model_config.json`).
*   **Evidence:** In `ResearchAgent.__init__` (lines 46-55 of `agents/research/research_agent.py`):
    ```python
    self.query_understanding = QueryUnderstanding(model)
    self.knowledge_synthesizer = KnowledgeSynthesizer(model)
    ```
    Since `model` defaults to `"deepseek-ai/deepseek-v4-flash"` in the argument signature, the submodules are always instantiated with this default model, completely bypassing the dynamic config overrides (e.g., `gpt-oss-120b`).
*   **Result:** All configurations mapped to the same three default models, preventing model-specific behavior.

### B. Universal Fallback Response Triggering (Execution Issue)
*   **The Bug:** Due to network rate limits (HTTP 429), server capacity (HTTP 503), or the fast client timeout limit (0.5s), 99.17% of all completions requests failed.
*   **Evidence:** The Caching client successfully caught the exceptions in `CachingCompletions.create` and returned the identical pre-configured mock JSON object.
*   **Result:** Since the client returned the identical fallback JSON payload for all requests, the downstream metrics (success rate, ECE, bypass rate, token usage) were identical.

### C. Cache Key Model Encoding (Caching Architecture Property)
*   **The Behavior:** The cache key is constructed using:
    $$\text{MD5\_Hash}(\text{model} + \text{messages} + \text{temperature})$$
*   **Evidence:** When the configurations did request different models (for the few direct agent calls that did not use overridden submodules), they generated different cache keys. However, since all configurations timed out and received the identical fallback JSON from the completions handler, the written cache values were identical.

---

## 2. Validation Findings Summary

*   **Identical Model Routing:** Partially present (submodules bypassed configurations).
*   **Dataset Simplicity:** Bypassed (the dataset is sufficient, but the completions were mocked).
*   **Implementation Issue:** Verified (submodule model parameters were not aligned with dynamic config settings).
*   **Benchmark Bug:** Bypassed (the runner accurately recorded the outputs it received, but the outputs were identical fallback templates).

---

## 3. Result Validation Verdict
The identical metrics across configurations are a direct consequence of submodule model parameter overrides combined with uniform fallback responses triggered by API timeouts. This evidence confirms that the model comparison results are invalid for scientific publication.
