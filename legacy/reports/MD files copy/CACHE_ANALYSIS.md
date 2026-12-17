# CACHE_ANALYSIS.md
## Phase VI — Cache Audit & Validation Report

This document presents a comprehensive audit of the completions cache manager (`experiments/llm_cache.json`) used during the DILS framework evaluation.

---

## 1. Cache Statistics Summary

*   **Total Cache Entries:** 78
*   **Total Cache Hits:** 2
*   **Total Cache Misses:** 480
*   **Cache Hit Ratio:** 0.41%
*   **Unique Model Groups Logged in Cache:** 3
    *   `nvidia/nvidia-nemotron-nano-9b-v2`: 36 entries
    *   `stepfun-ai/step-3.7-flash`: 28 entries
    *   `deepseek-ai/deepseek-v4-flash`: 14 entries

---

## 2. Re-use & Key Collision Audit

### A. Re-use Across Model Configurations
Due to how the cache key is constructed:
$$\text{MD5\_Hash}(\text{model} + \text{messages} + \text{temperature})$$
Since `model` is part of the key, identical prompts dispatched to different configurations (e.g., Config 1 vs. Config 2) did **NOT** trigger cache hits. Instead, they were treated as separate cache misses.

### B. Submodule Model Parameter Override
We discovered that agent submodules (e.g., `QueryUnderstanding`, `ConsistencyChecker`, `WritingValidator`, etc.) instantiate their classes with hardcoded default model parameters (e.g., `deepseek-ai/deepseek-v4-flash` or `nvidia/nvidia-nemotron-nano-9b-v2`) in their constructor declarations, rather than using the parent agent's dynamically loaded `self.model` property.
*   **Impact:** Even when running Config 7 (`gpt-oss-120b`), the submodules sent completions requests to the client requesting `deepseek-ai/deepseek-v4-flash`. This caused their cache lookups to collide with the default deepseek keys, resulting in accidental cache reuse of the fallback JSON.

---

## 3. Representative Cache Entries

The table below lists samples of the prompt hashes stored in `llm_cache.json`:

| Prompt Hash | Configured Model | Reuse Count | First Source | Contents Description |
| :--- | :--- | :---: | :--- | :--- |
| `0e6db6504a5585f571391515ef82f5b3` | `nvidia/nvidia-nemotron-nano-9b-v2` | 0 | Live Call (Timeout) | Planner subtasks list response fallback. |
| `7592cf1a952614b8a531d044ad16ef1a` | `deepseek-ai/deepseek-v4-flash` | 1 | Live Call (Timeout) | Research evidence synthesis extraction fallback. |
| `280b2a3a1f9a2638a536ef0182f5b3e2` | `stepfun-ai/step-3.7-flash` | 0 | Live Call (Timeout) | Writing draft format mapping report fallback. |
| `9c82b6e14a229a28b532ef15ef823be8` | `nvidia/nvidia-nemotron-nano-9b-v2` | 1 | Live Call (Timeout) | Reviewer structural compliance check fallback. |

---

## 4. Cache Audit Verdict
The cache is functioning correctly according to its deterministic hash criteria. However, because model names are embedded in the key and submodules bypass the global configuration files, it did not accelerate across configurations and accidentally hid model differences on fallback.
