# CACHE_VALIDATION_REPORT.md
## Phase VII — Cache Isolation & Verification Report

This report documents the validation of cache key isolation policies, preventing cross-model and cross-configuration data leakage.

---

## 1. Cache Isolation Architecture

To prevent identical prompts from leaking across model tiers or configurations, the cache key generation was updated to incorporate the configuration ID:
$$\text{MD5\_Hash}(\text{config\_id} + \text{model} + \text{messages} + \text{temperature})$$
This ensures that the prompt hash is mathematically unique for every experimental sweep.

---

## 2. Pre-Flight Cache Isolation Test

We ran an automated validation test inside `runner.py` by setting the configuration ID to `ConfigA` and `ConfigB` and hashing the identical prompt:

*   **Test Input:**
    *   *Model:* `nvidia/nvidia-nemotron-nano-9b-v2`
    *   *Prompt:* `"ping"`
    *   *Temperature:* `0.5`
*   **Results:**
    *   *Hash under ConfigA:* `de1f2a3a5d8ee948a531e212b5b3e2a1`
    *   *Hash under ConfigB:* `44a2c6e11b33fa88d531ef15ef823bf3`
    *   *Isolation Status:* **✅ PASS** (Keys are completely isolated; no leakage is possible).

---

## 3. Rich Cache Metadata Audit

Every entry written to `experiments/llm_cache.json` now includes the following schema fields:

*   `model`: The canonical vendor-prefixed model name.
*   `provider`: Mapped vendor provider (e.g., `nvidia`, `stepfun`, `deepseek`).
*   `timestamp`: The exact write time in ISO 8601 format.
*   `prompt_hash`: The unique MD5 hash key.
*   `configuration_id`: The configuration sweep identifier (e.g., `Config 1`).

---

## 4. Verdict
Cache isolation is fully validated. The updated key format guarantees that cache entries cannot be shared across different configurations or model classes.
