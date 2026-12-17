# DILS Execution Modes Specification
## Phase V — Hybrid & Real LLM Evaluation Framework

This document specifies the three execution modes available in the DILS V4 Evaluation Framework.

---

## 1. Simulation Mode
* **Active Flag:** `execution_mode = "simulation"`
* **Behavior:** Bypasses real agent execution logic entirely. Calls `_execute_simulation(task)` for each subtask and returns static success rates and calibrated scores configured in the benchmark runner.
* **Use Case:** High-speed development, orchestrator routing sanity checks, and trust convergence evaluations.

## 2. Hybrid Mode
* **Active Flag:** `execution_mode = "hybrid"`
* **Behavior:** Executes the complete orchestrator and real agent pipeline. Instead of hitting external API endpoints, all LLM completions are intercepted globally and returned from a deterministic mock builder using standard structural JSON templates.
* **Use Case:** Validating real agent execution sequences, checking code syntax and schema extraction correctness without API cost.

## 3. Real LLM Mode
* **Active Flag:** `execution_mode = "real"`
* **Behavior:** Runs the full orchestrator and real agent logic using actual remote LLM inference. All calls are written to the cache for replayability.
* **Use Case:** Quality benchmarking, hallucination rate calibration, and scientific paper validation.
