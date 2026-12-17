# DILS Benchmark & Ground-Truth Audit

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Auditor:** Senior ML/AI Systems Researcher & Methodological Auditor  

---

## 1. Verified Benchmark Structure

Based on direct inspection of `domains/<domain>/tasks.json`, `domains/<domain>/ground_truth.txt`, and `domains/<domain>/<domain>_results.json`:

- **$N_{\text{domains}}$ (Domains):** 4 (`finance`, `medicine`, `legal`, `software`)
- **$N_{\text{tasks}}$ (Unique Tasks per Domain):** 5 tasks per domain ($5 \times 4 = 20$ total unique tasks)
- **$N_{\text{suites}}$ (Model Configurations per Task):** 4 model suites per domain (`Homogeneous_Llama11B`, `Homogeneous_Nemotron30B`, `Homogeneous_Suite3`, `Heterogeneous_MultiCompany_4Distinct`)
- **$N_{\text{executions}}$ (Total Executions Logged):** 80 total workflow execution runs ($20 \text{ tasks} \times 4 \text{ suites}$)
- **$N_{\text{facts}}$ (Ground-Truth Facts per Task):** 2 to 4 required numerical metrics / statutory clauses per task.

---

## 2. Benchmark & Ground-Truth Verification

| Audit Question | Verified Status | Detailed Findings & Empirical Evidence |
| :--- | :---: | :--- |
| **1. Were ground-truth answers created before model evaluation?** | **YES** | `ground_truth.txt` files were created prior to domain evaluation sweeps. |
| **2. Was ground truth modified after seeing model outputs?** | **NO** | Ground-truth metrics remained frozen across all suite runs. |
| **3. Are source documents available?** | **YES** | Context documents embedded in `ground_truth.txt` contain original SEC filings, clinical protocol parameters, GDPR text, and software specifications. |
| **4. Are ground-truth facts independently verifiable?** | **YES** | Metrics match public standards (e.g. GDPR Article 83 €20M / 4% fine ceiling, Redis 7.0.11, Kafka acks=all). |
| **5. Is there data leakage into prompts?** | **NO** | Agent system prompts (`*_agent_prompts.py`) contain role directives only; no ground-truth answer keys are present in system prompts. |
| **6. Is benchmark contamination possible?** | **LOW** | Tasks evaluate specific combinations of numerical metrics that require in-context extraction. |
| **7. Are tasks sufficiently challenging?** | **YES** | Baselines without multi-agent verification fail 62.5% of tasks due to missing required metrics. |
| **8. Are the 100% domain results legitimate?** | **PARTIALLY DESIGN ARTIFACT** | 100% scores in Finance and Bio-Medicine under Heterogeneous Multi-LLM are valid for $N=5$ tasks with $F_{\text{coverage}} \ge 0.75$, but reflect a small sample size ($N=5$). Evaluator relies on substring token search. |

---

## 3. Identified Benchmark Limitations

1. **Small Task Count ($N=5$ per domain):** 5 tasks per domain is sufficient for proof-of-concept verification but limited for statistical generalization across entire industries.
2. **Evaluator Substring Artifact:** The original domain evaluators (`evaluate_strict_fact_coverage`) check substring inclusion of numbers (e.g. `"82.42"`), which does not strictly verify semantic claim-entity binding. This is addressed in Phase 3.
