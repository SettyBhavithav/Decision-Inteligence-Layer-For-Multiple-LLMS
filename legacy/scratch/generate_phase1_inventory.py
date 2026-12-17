import os

base_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project"
final_dir = os.path.join(base_dir, "DILS_FINALIZATION")
inv_path = os.path.join(final_dir, "audit", "PROJECT_INVENTORY.md")

inventory_content = """# DILS Complete Project Component Inventory

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\\Users\\setty\\OneDrive\\Desktop\\Final Year Project`  
**Location:** `DILS_FINALIZATION/audit/PROJECT_INVENTORY.md`  

---

## 1. Project Component Inventory Ledger

| Component Category | File / Path Location | Actual Discovered Implementation | Dependencies | Primary Input | Primary Output | Implementation Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **LLM Client Wrapper** | `agents/base_agent.py` | `CachingOpenAIClient` over NVIDIA NIM & OpenRouter with multi-key failover, 6s exponential backoff, prompt hashing, and telemetry logging. | `openai`, `json`, `hashlib` | Messages, Model Name | API Response / Cached Payload | **COMPLETE & VERIFIED** |
| **Agent Registry** | `agents/registry.py` | Singleton thread-safe mapping for registering and retrieving active agents by role string. | `threading` | Role String, Agent Instance | Agent Instance | **COMPLETE & VERIFIED** |
| **Planner Agent** | `agents/planner/planner_agent.py` | Goal decomposition agent generating structured sub-tasks. | `agents/base_agent.py` | User Query | Sub-task List (JSON) | **COMPLETE & VERIFIED** |
| **Research Agent** | `agents/research/research_agent.py` | Evidence extraction agent retrieving facts from reference context. | `agents/base_agent.py` | Sub-tasks, Context | Extracted Evidence | **COMPLETE & VERIFIED** |
| **Writing Agent** | `agents/writing/writing_agent.py` | Technical document synthesizer generating draft reports. | `agents/base_agent.py` | Evidence, Context | Draft Markdown Report | **COMPLETE & VERIFIED** |
| **Citation Agent** | `agents/citation/citation_agent.py` | Reference validation agent checking bibliography placeholders. | `agents/base_agent.py` | Draft Text | Citation Verification Pkg | **COMPLETE & VERIFIED** |
| **Reviewer Agent** | `agents/reviewer/reviewer_agent.py` | Structural QA agent rating draft coherence and completeness. | `agents/base_agent.py` | Draft Text | QA Rating & Feedback | **COMPLETE & VERIFIED** |
| **Verification Agent** | `agents/verification/verification_agent.py` | Modular verifier running claim extraction, evidence matching, NLI fact checking, and hallucination detection. | 10 verification submodules | Draft Text, Context | Verification Verdict & Score | **COMPLETE & VERIFIED** |
| **Dynamic Task Scheduler**| `agents/scheduler/scheduler_agent.py` | Topological task graph ordering scheduler. | `networkx` / `json` | Task List | Execution Schedule | **COMPLETE & VERIFIED** |
| **Trust Engine** | `decision_layer/trust_engine/trust_engine.py` | Dynamic trust tracking orchestrating Rule-Based, Bayesian, and Proposed EMA+Quadratic penalty calculators. | `trust_store.py` | Verification Metrics | Serialized TrustPackage | **COMPLETE & VERIFIED** |
| **Confidence Engine** | `decision_layer/confidence_engine/confidence_estimator.py` | Platt scaling calibrator (`LogisticRegression`) over trajectory features `[self_conf, structural_conf, step_index, accum_failures, history_mean]`. | `scikit-learn` | Trajectory Features | Calibrated Probability $C_{\\text{calibrated}}$ | **COMPLETE & VERIFIED** |
| **Decision Engine** | `decision_layer/decision_engine/decision_engine.py` | Threshold gating module evaluating $C_{\\text{final}}$: ACCEPT ($\ge 0.85$), RE-DRAFT ($[0.60, 0.85)$), REJECT ($< 0.60$). | `confidence_estimator.py` | Calibrated Score | Decision Verdict | **COMPLETE & VERIFIED** |
| **Failure Attribution (FAE)**| `decision_layer/failure_attribution/failure_attribution.py` | Maximum A Posteriori (MAP) failure attribution pinpointing faulty agents in task graphs. | `numpy`, `json` | Trajectory Logs | Attributed Faulty Agent | **COMPLETE & VERIFIED** |
| **Communication Manager**| `decision_layer/communication_manager/communication_manager.py` | Channel manager controlling inter-agent message routing and bypass options. | `json` | Inter-agent Messages | Routed Payload | **COMPLETE & VERIFIED** |
| **Framework Orchestrator**| `workflows/graph.py` | Main orchestrator managing 4-stage execution, ablation flags (`static_trust`, `use_calibration`, `use_fae`, `no_decision`), and retry loops. | All agents & DILS modules | User Query | Final System Response | **COMPLETE & VERIFIED** |
| **SQLite DB Connection** | `database/connection.py` | Database wrapper managing `metadata.db`, `evaluation_metadata.db`, `simulation_metadata.db`. | `sqlite3` | SQL Queries | Query Result Rows | **COMPLETE & VERIFIED** |
| **Domain Sub-frameworks** | `domains/finance/`<br>`domains/medicine/`<br>`domains/legal/`<br>`domains/software/` | Domain-specific task definitions (`tasks.json`), ground truth (`ground_truth.txt`), base agents (`*_base_agent.py`), evaluators (`*_evaluator.py`), and result ledgers (`*_results.json`). | Domain Agents & OpenRouter/NIM APIs | Domain Query | Execution Results JSON | **COMPLETE & VERIFIED** |
| **Baselines Suite** | `baselines/` | Comparative baselines (Vanilla MetaGPT, AutoGen, Unsupervised Control). | `openai` | Task Query | Baseline Response | **COMPLETE & VERIFIED** |
"""

with open(inv_path, "w", encoding="utf-8") as f:
    f.write(inventory_content)

print("PHASE 1 Complete. Project inventory written to DILS_FINALIZATION/audit/PROJECT_INVENTORY.md.")
