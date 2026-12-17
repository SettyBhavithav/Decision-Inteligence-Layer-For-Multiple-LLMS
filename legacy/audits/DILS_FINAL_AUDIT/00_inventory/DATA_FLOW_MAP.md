# DILS Data Flow Map

**Location:** `DILS_FINAL_AUDIT/00_inventory/DATA_FLOW_MAP.md`  

---

```text
User Query
   ↓
Planner Agent (Task Decomposition)
   ↓
Researcher Agent (Context Fact Extraction)
   ↓
Writer Agent (Draft Document Synthesis)
   ↓
Verification Agent (Claim & Hallucination Audit)
   ↓
Decision Engine (Platt Scaled Confidence Gating: C_final >= 0.85)
   ├─► ACCEPT -> Output Delivery to User
   ├─► RE-DRAFT -> Re-route to Writer Agent with Feedback Log
   └─► REJECT -> API Failure / Safe Payload Termination
   ↓
Post-Hoc Evaluator (evaluate_task_claims) -> Json Logged Results
```
