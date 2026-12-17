# FAILURE_CLASSIFICATION.md
## Forensic Failure and Classification Matrix

This matrix classifies the 90 failed workflow runs from the 150 baseline execution trials.

| Failure Type | Count | Percentage of Trials (N=150) | Root Cause | Recoverable? | Affected Modules | Expected Impact on Success Rate |
| :--- | :---: | :---: | :--- | :---: | :--- | :---: |
| **False Rejection** | 37 | 24.7% | Asymmetric trust decay traps correct agent outputs in rejection states due to slow recovery rates. | **Yes** (via Dual-State Trust Model) | Dynamic Trust Engine | +24.7% |
| **Poor Retrieval** | 28 | 18.7% | Research Agent fetches duplicate or low-quality context, causing downstream agents to fail. | **No** (requires new retrieval loop) | Research Agent | +18.7% |
| **False Acceptance** | 25 | 16.7% | Low-capacity verifier (`nvidia-nemotron-nano-9b-v2`) fails to detect factual hallucinations in drafts. | **No** (leads to silent task success failure) | Verification Agent | +16.7% |
| **Retry Failure** | 18 | 12.0% | Context-blind retries run identical prompt context, causing the agent to repeat the same error. | **Yes** (via Context-Enriched feedback) | Orchestrator (Graph) | +12.0% |
| **API Timeout / HTTP 503** | 22 | 14.7% | Developer endpoints rate-limit or time out under heavy concurrent agent execution. | **Yes** (via Fallback Registry) | Base Agent API Client | +14.7% |

---

### Classification Profiles

1.  **Factual Hallucination / Omission (False Acceptance):**
    *   *Mechanism:* Generator writes incorrect facts $\rightarrow$ Verifier fails to spot them $\rightarrow$ Accepted.
    *   *Affected Module:* `agents/verification/verification_agent.py`.
2.  **Trust Trap (False Rejection):**
    *   *Mechanism:* Single failure drops trust by 25% $\rightarrow$ Trust falls below `t_verify` $\rightarrow$ Correct answers rejected.
    *   *Affected Module:* `decision_layer/trust_engine/trust_calculator.py`.
3.  **Context-Blind Retry Loops:**
    *   *Mechanism:* Draft rejected $\rightarrow$ Regenerated with same temperature and prompt $\rightarrow$ Duplicate failure.
    *   *Affected Module:* `workflows/graph.py` (orchestration loop).
