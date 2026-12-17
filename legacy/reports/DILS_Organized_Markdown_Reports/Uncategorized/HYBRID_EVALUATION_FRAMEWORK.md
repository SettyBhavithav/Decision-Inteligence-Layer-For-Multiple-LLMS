# DILS Hybrid Evaluation Framework
## Phase V — Hybrid & Real LLM Evaluation Framework

This report documents the architectural design and operations of the hybrid evaluation framework, which enables running real agent implementations under mocked or cached LLM API outputs.

---

## 1. Technical Architecture & Mocking Strategy

The hybrid framework allows the specialist agent scripts (`ResearchAgent`, `WritingAgent`, etc.) to run their real Python logic end-to-end, while intercepting downstream completions calls at the source:

* **Global Mock Client Injection:** The raw `OpenAI` client is replaced with `MockOpenAIClient` at the header of `agents/base_agent.py`.
* **Submodule Interception:** Any submodule calling `client.chat.completions.create` is redirected to our mock completions handler whenever the global execution mode is set to `"hybrid"`.
* **Universal JSON Completion Schema:** To prevent submodules from crashing, the mock client returns a universal JSON completion response containing all expected structural keys (e.g. `is_valid`, `sections`, `draft`, `claims`, `provenance`, etc.).

---

## 2. Dynamic Routing Flow
* **Mode 1 (Simulation):** Agents evaluate `_execute_simulation(task)` immediately.
* **Mode 2 (Hybrid):** Agents run their real code logic. `client.chat.completions.create` intercepts and returns the universal mock response.
* **Mode 3 (Real LLM):** Agents run their real code logic. `client` performs actual NVIDIA NIM API calls, and automatically writes the outputs into `experiments/llm_cache.json` to enable future offline hybrid evaluations.
