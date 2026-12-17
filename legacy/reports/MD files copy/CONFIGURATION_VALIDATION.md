# CONFIGURATION_VALIDATION.md
## Phase VI — Model Configuration Verification & Integrity Audit

This report validates whether the 7 evaluation configurations (Config 1 to Config 7) defined in the protocol were correctly mapped and isolated during runner execution.

---

## 1. Model Configuration Mappings Verification

The table below audits how model changes were handled during the runner sweeps:

| Configuration ID | Intended Role Model | Written to config file? | Loaded by Agent? | Used by Submodules? | Unique Cache Key Generated? |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Config 1** | Mixed Flash/Nemotron | **YES** | **YES** | Partial (Default overrides) | **YES** (For planner/agents) |
| **Config 2** | `deepseek-v4-flash` | **YES** | **YES** | **YES** (Matches default) | **YES** |
| **Config 3** | `llama-3.3-70b-instruct`| **YES** | **YES** | **NO** (Overridden by submodules)| **NO** (Overridden by submodules)|
| **Config 4** | `qwen3.5-122b-a10b` | **YES** | **YES** | **NO** (Overridden by submodules)| **NO** (Overridden by submodules)|
| **Config 5** | `gemma-4-31b-it` | **YES** | **YES** | **NO** (Overridden by submodules)| **NO** (Overridden by submodules)|
| **Config 6** | `nemotron-3-ultra-550b` | **YES** | **YES** | **NO** (Overridden by submodules)| **NO** (Overridden by submodules)|
| **Config 7** | `gpt-oss-120b` | **YES** | **YES** | **NO** (Overridden by submodules)| **NO** (Overridden by submodules)|

---

## 2. Detailed Verification Findings

### 1. Did the configuration file change correctly?
*   **Verdict: YES.** During runner execution, `LiveLLMRunner.write_model_config` successfully overwrote `config/model_config.json` before each config sweep with the exact model names.

### 2. Did every agent receive the intended model?
*   **Verdict: YES.** The agent constructors successfully loaded the model configurations via `self.load_model_from_config(self.role, model)`. The parent agents (Planner, Research, etc.) had the correct model names set on their `self.model` property.

### 3. Did the cache accidentally hide model differences?
*   **Verdict: YES.** Because the submodules (such as `ConsistencyChecker`, `WritingValidator`, `FactChecker`) bypass the config file and load default model names, they made completions requests with `deepseek-ai/deepseek-v4-flash` and `stepfun-ai/step-3.7-flash` regardless of the configuration.
*   The cache checked the requested model name. Since the submodules sent the same default model names across all configs, the cache lookups matched the same keys and returned the same fallback responses. This hid all model variations across Configs 3-7.

---

## 3. Configuration Validation Verdict
The model configuration file updated correctly. However, the model variations were hidden from actual execution because of hardcoded model defaults in the agent submodules, combined with uniform fallback responses from cache lookups.
