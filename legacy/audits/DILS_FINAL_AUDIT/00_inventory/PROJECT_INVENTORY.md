# DILS Master Project Inventory

**Audit Date:** September 1, 2026  
**Location:** `DILS_FINAL_AUDIT/00_inventory/PROJECT_INVENTORY.md`  

---

## 1. Primary Source Component Inventory

| File Path | Component Name | Actual Implementation | Dependencies | Primary Input | Primary Output | Verification Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `agents/base_agent.py` | LLM Base Agent | OpenAI client wrapper over NVIDIA NIM & OpenRouter with caching and telemetry. | `openai`, `json` | Prompt Messages | API Completion Payload | **VERIFIED** |
| `agents/planner/planner_agent.py` | Planner Agent | Sub-task goal decomposition generator. | `agents/base_agent.py` | User Query | Sub-task JSON | **VERIFIED** |
| `agents/research/research_agent.py` | Research Agent | Facts and evidence extractor. | `agents/base_agent.py` | Sub-tasks | Evidence Text | **VERIFIED** |
| `agents/writing/writing_agent.py` | Writer Agent | Technical document synthesizer. | `agents/base_agent.py` | Evidence | Draft Document | **VERIFIED** |
| `agents/verification/verification_agent.py` | Verification Agent | Claim extractor, NLI fact checker, hallucination detector. | 10 submodules | Draft Text, Context | Verification Verdict | **VERIFIED** |
| `decision_layer/trust_engine/trust_engine.py` | Trust Engine | EMA + quadratic penalty dynamic trust tracker. | `trust_store.py` | Verification Metrics | Serialized TrustPackage | **VERIFIED** |
| `decision_layer/confidence_engine/confidence_estimator.py` | Confidence Engine | Platt scaling calibrator (`LogisticRegression`). | `scikit-learn` | Trajectory Features $X$ | $C_{\text{calibrated}}$ | **VERIFIED** |
| `decision_layer/decision_engine/decision_engine.py` | Decision Engine | Gating module for output delivery ($0.85, 0.60$). | `confidence_estimator.py` | Calibrated Confidence | ACCEPT / RE-DRAFT / REJECT | **VERIFIED** |
| `workflows/graph.py` | Orchestrator DAG | 4-stage execution graph manager. | All agents & DILS | User Query | Final System Output | **VERIFIED** |
