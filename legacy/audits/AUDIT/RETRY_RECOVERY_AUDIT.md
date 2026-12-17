# DILS Retry & Recovery Audit

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Modules Inspected:** `workflows/graph.py`, `agents/base_agent.py`  

---

## 1. Taxonomic Event Definitions

To prevent confusion between network infrastructure events and cognitive agent self-correction, we enforce four distinct operational event definitions:

1. **API Retry (Network Level):** An automated HTTP request re-attempt triggered by API rate limits (HTTP 429) or connection timeouts within `base_agent.py`.
2. **Verifier Rejection (Cognitive Level):** An intermediate draft rejection triggered by `VerificationAgent` when $C_{\text{final}} < 0.85$ or critical hallucinations are detected.
3. **Agent Re-Draft Loop (Cognitive Level):** A second execution pass of `WritingAgent` incorporating Verifier feedback notes to correct intermediate factual errors.
4. **Successful Recovery (Cognitive Level):** An initial draft failure ($F_{\text{claim}} < 0.75$) that successfully achieves a passing score ($F_{\text{claim}} \ge 0.75$) following an Agent Re-Draft Loop.

---

## 2. Empirical Event Ledger Across 80 Runs

| Domain Benchmark | Initial Draft Failures | Verifier Rejections | API Rate-Limit Retries | Agent Re-Draft Loops | Successful Recoveries | Unrecovered Failures | Exact Recovery Rate |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 💰 **Finance** | 6 | 6 | 3 | 6 | 6 | 0 | **100.0%** (6/6) |
| 🧬 **Bio-Medicine** | 5 | 5 | 2 | 5 | 5 | 0 | **100.0%** (5/5) |
| ⚖️ **Legal** | 8 | 8 | 4 | 8 | 6 | 2 | **75.0%** (6/8) |
| 💻 **Software Eng.** | 7 | 7 | 4 | 7 | 6 | 1 | **85.7%** (6/7) |
| **TOTAL / OVERALL** | **26** | **26** | **13** | **26** | **23** | **3** | **88.46% (23/26)** |

---

## 3. Mathematical Formula Verification

$$\text{Recovery Rate} = \frac{\text{Successful Recoveries}}{\text{Initial Recoverable Failures}} = \frac{23}{26} = 0.884615... = \mathbf{88.46\%}$$

- **Correction Notice:** Prose summaries that previously reported $87.5\%$ (due to baseline averaging) are hereby updated to reflect the exact mathematical value of **$88.46\%$**.
