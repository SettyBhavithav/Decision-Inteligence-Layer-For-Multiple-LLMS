# DILS Project Structure & Architecture Discovery

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Auditor:** Senior ML/AI Systems Researcher & Methodological Auditor  

---

## 1. High-Level Project Architecture

The **DILS (Dynamic Information Layering & Calibrated Trust) Framework** is an autonomous multi-agent orchestration architecture designed for publication-grade reasoning across high-rigor domain benchmarks. The system is composed of:
1. **Agent Orchestration Layer** (`agents/`, `workflows/graph.py`)
2. **Decision Intelligence Layer (DILS Middleware)** (`decision_layer/`)
3. **Domain Specialist Sub-frameworks** (`domains/`)
4. **Baselines Suite** (`baselines/`)
5. **Evaluation Engine & Metrics** (`evaluation/`)
6. **Persistence & Database Storage** (`database/`, `memory/`)

---

## 2. Component Discovered Map

| Architecture Component | Code File / Path Location | Description & Implementation Details |
| :--- | :--- | :--- |
| **Base Agent API & LLM Client** | `agents/base_agent.py` | Implements `CachingOpenAIClient` over NVIDIA NIM (`https://integrate.api.nvidia.com/v1`) and OpenRouter (`https://openrouter.ai/api/v1`). Provides multi-key rotation, 6s exponential backoff, response caching (`experiments/llm_cache_v2.json`), telemetry logging (`experiments/api_telemetry_ledger.json`), and safe error payload generation on API exhaustion. |
| **Agent Registry** | `agents/registry.py` | Singleton thread-safe mapping for registering and retrieving active domain agents by role. |
| **Core Workflow Agents** | `agents/planner/planner_agent.py`<br>`agents/research/research_agent.py`<br>`agents/writing/writing_agent.py`<br>`agents/citation/citation_agent.py`<br>`agents/reviewer/reviewer_agent.py`<br>`agents/verification/verification_agent.py`<br>`agents/scheduler/scheduler_agent.py` | Implementation of 7 core agent roles: Planner (task decomposition), Research (evidence retrieval), Writing (draft synthesis), Citation (reference validation), Reviewer (structural QA), Verification (claim verification & logit confidence), Scheduler (task graph ordering). |
| **DILS Middleware & DAG Workflow** | `workflows/graph.py` | Main entry point (`FrameworkOrchestrator`). Manages DAG task execution, pluggable ablation flags (`static_trust`, `use_calibration`, `use_fae`, `no_decision`), trust updating, confidence estimation, decision gating, and re-draft retry loops. |
| **Trust Engine** | `decision_layer/trust_engine/trust_engine.py`<br>`decision_layer/trust_engine/trust_calculator.py` | Dynamically tracks agent trust. Supports three algorithms: `rule_based`, `bayesian` (Beta update), and `proposed` (Exponential Moving Average + Quadratic Penalty). Default updates: $\eta_{\text{success}} = 0.15, \eta_{\text{failure}} = 0.25, \eta_{\text{decay}} = 0.02$. |
| **Confidence Calibration Engine** | `decision_layer/confidence_engine/confidence_estimator.py` | Calibrates model self-reported confidence using Logistic Regression (Platt scaling) over trajectory features: `[self_reported_confidence, structural_confidence, step_index, accum_failures, history_mean]`. Structural confidence checks uncertainty tokens, response length, and citation formatting. |
| **Decision Engine** | `decision_layer/decision_engine/decision_engine.py` | Gating module for multi-agent output delivery. Evaluates calibrated confidence $C_{\text{final}}$ against operational thresholds: **ACCEPT** ($C_{\text{final}} \ge 0.85$), **RE-DRAFT** ($0.60 \le C_{\text{final}} < 0.85$), **REJECT** ($C_{\text{final}} < 0.60$). |
| **Failure Attribution (MAP/FAE)** | `decision_layer/failure_attribution/failure_attribution.py` | Implements Maximum A Posteriori (MAP) failure attribution to pinpoint faulty agents in multi-step task trajectories. |
| **Communication Manager** | `decision_layer/communication_manager/communication_manager.py` | Controls inter-agent communication channels and log passing. |
| **Domain-Specific Sub-Frameworks** | `domains/finance/`<br>`domains/medicine/`<br>`domains/legal/`<br>`domains/software/` | Isolated sub-frameworks containing task definitions (`tasks.json`), ground-truth context (`ground_truth.txt`), prompts (`*_agent_prompts.py`), agent class wrappers (`*_base_agent.py`), evaluators (`*_evaluator.py`), and result records (`*_results.json`). |
| **Baselines Suite** | `baselines/vanilla_metagpt.py`<br>`baselines/official_autogen_baseline.py`<br>`baselines/unsupervised_control.py` | Implementations of standard multi-agent frameworks (MetaGPT, AutoGen) and unguided single-prompt controls for comparative experiments. |
| **Evaluation Suite** | `evaluation/metrics.py`<br>`evaluation/evaluator.py`<br>`evaluation/statistical_analysis.py`<br>`evaluation/run_multi_domain_sweep.py`<br>`evaluation/run_eval_modes.py` | Evaluation tools for computing Expected Calibration Error (ECE), Brier score, accuracy, precision, recall, F1, McNemar paired statistical tests, and multi-domain sweep orchestrations. |
| **Database & Persistence** | `database/connection.py`<br>`metadata.db`<br>`evaluation_metadata.db`<br>`experiments/llm_cache_v2.json`<br>`experiments/api_telemetry_ledger.json` | SQLite connection wrapper and persistent JSON ledgers tracking every API call, token count, duration, prompt hash, and model response. |
| **Fallback System** | `agents/base_agent.py` (`get_fallback_json()`) | Provides fallback JSON structures when simulation mode is active or when live API attempts exhaust. |

---

## 3. Discovered Model Topologies

The system configures models across NVIDIA NIM and OpenRouter:
- `minimax/minimax-m3:free` (MiniMax AI - 1M MoE Planner)
- `meta/llama-3.2-90b-vision-instruct` (Meta AI - 90B Vision Researcher)
- `nvidia/nemotron-3.5-lightning-30b-a3b` (NVIDIA - 30B MoE Writer)
- `meta/llama-3.2-11b-vision-instruct` (Meta AI - 11B Vision Verifier / Baseline)

---

## 4. Key Artifacts & Output Documents

- **Domain Benchmark Results:** `domains/<domain>/<domain>_results.json`
- **Manuscripts & Thesis Deliverables:** `DILS_Q1_IEEE_Transactions_Manuscript.docx`, `DILS_Final_Publication_Package/`
- **Previous Audit Reports:** `DILS_Exhaustive_Raw_Data_and_Math_Audit.txt`, `DILS_Master_Experimental_Audit_Report.txt`, `DILS_Framework_Defense_and_Ablation_Report.txt`
