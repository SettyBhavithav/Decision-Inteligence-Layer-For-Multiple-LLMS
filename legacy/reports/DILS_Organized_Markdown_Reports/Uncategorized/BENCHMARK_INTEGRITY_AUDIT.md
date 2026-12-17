# DILS Version 4: Benchmark & Evaluation Integrity Audit
## Executive Summary

This audit evaluates the reliability, correctness, and sensitivity of the DILS Phase 25 evaluation framework. It traces the code path, analyzes influence propagation, audits simulation assumptions, and identifies the root cause of metric insensitivity across recent algorithmic enhancements.

---

## 1. Final Questions & Answers

### 1. Does the benchmark evaluate the real DILS implementation?
**NO.** Under benchmark execution, the orchestrator is run with `use_simulation=True`. This routes all agent execution steps to `BaseAgent._execute_simulation(task)`. As a result, the actual implementations of `ResearchAgent` (joint ranking, MMR selection, duplicate checks), `WritingAgent`, `CitationAgent`, etc., are completely bypassed. Only the orchestrator graph flow and trust/confidence calculation logic are executed.

### 2. Do Trust Engine changes affect Success Rate?
**YES, but only indirectly via gating.** Trust score updates alter the decision engine's reliability score ($S_{\text{reliability}} = T_i \cdot C_{\text{calibrated}}$). Lower trust leads to REJECT/VERIFY decisions, triggering retries. However, under simulation, the agent's baseline success probability is static, meaning trust changes only shift the retry and false rejection distributions without changing underlying agent capabilities.

### 3. Do Retry Engine changes affect F1?
**YES, when simulated learning is active.** In Stage 3, we implemented retry feedback learning in the simulation loop. Prior to this, retry outcomes were simulated as identical independent trials with the same error probability, making the benchmark insensitive to retry prompt formatting.

### 4. Do Research Agent changes affect benchmark outcomes?
**NO.** Because `ResearchAgent` is completely bypassed in simulation mode, any modifications to `evidence_ranker.py`, `duplicate_removal.py`, or `prompts.py` have **0% influence** on the simulation benchmark.

### 5. Which modules currently have no measurable influence?
The real-world implementations of:
* `ResearchAgent` (and all submodules: `EvidenceRanker`, `DuplicateRemoval`)
* `WritingAgent` (and all 10 submodules: outline generation, section planner, style formatter, etc.)
* `CitationAgent`, `ReviewerAgent`, and `VerificationAgent`.
Under simulation, their complex heuristic and neural behaviors are reduced to a single static probability `true_success_rate`.

### 6. Are the benchmark metrics dominated by simulation assumptions?
**YES.** All success/failure outcomes, token usage distributions, and baseline calibration statistics are derived directly from the preconfigured `skills` and `biases` dictionaries inside the simulation runner, rather than from actual LLM agent performance.

### 7. Can algorithmic improvements be fairly evaluated using the current benchmark?
**NO.** The current simulation-based benchmark is highly suited for testing orchestrator gating logic, trust convergence curves, and Platt calibration mathematical stability, but is completely insensitive to prompt engineering, retrieval enhancements, and reasoning quality improvements.

### 8. Should the benchmark be revised before further framework development?
**YES.** To evaluate neural and agentic reasoning changes, the benchmark runner must support a hybrid or real-world execution mode that invokes the actual agent logic (possibly with cached/mocked LLM responses to avoid high API cost).

---

## 2. Quantitative Diagnostic Results

* **Limiting Factor:** **Simulation assumptions dominate performance (Option C).**
* **Root Cause of Insensitive Metrics:** The master report generator `experiments/experiment_runner.py` was never invoked during Stage 1 and Stage 2 evaluations; only the secondary research runner `run_experiments.py` was run, leaving the hardcoded summaries in `REPORT.md` static. Furthermore, simulation mode abstracts all agent intelligence.

---

## 3. High-Level Recommendations

| Problem | Evidence | Impact | Recommended Solution |
| :--- | :--- | :--- | :--- |
| **Agent Bypassing** | `BaseAgent.execute` returns `_execute_simulation` immediately when `use_simulation=True`. | Code improvements to agents are not reflected in metrics. | Create a hybrid evaluator that runs actual agent code while using cached mock LLM responses. |
| **Static Retry Probability** | V3 retries used identical random sampling rates. | Retries were modeled as blind loops. | Retain Stage 3's information-aware retry success boost modeling. |
