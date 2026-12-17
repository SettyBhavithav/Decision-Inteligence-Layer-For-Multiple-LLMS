# DILS Claim-Aware Evaluator Methodology

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Module:** `evaluation/strict_claim_evaluator.py`  

---

## 1. Overview & Methodological Motivation

The legacy evaluation function (`evaluate_strict_fact_coverage`) performed basic substring searching for numeric tokens (e.g. `if "82.42" in text`). This introduced a potential evaluation artifact where a model could receive credit for mentioning a number even if bound to the wrong metric or entity.

To eliminate this flaw, we developed `evaluation/strict_claim_evaluator.py`, a deterministic **Claim-Bound Metric Evaluator**. It verifies:
1. **Entity/Metric Presence:** Alias string matching for the metric name (e.g. `"revenue"`).
2. **Context Window Extraction:** Extracts numeric tokens within a $\pm 100$-character window surrounding the metric alias.
3. **Numeric Value & Tolerance Matching:** Validates numeric equality within a $2\%$ relative tolerance or $0.05$ absolute tolerance.
4. **Format Invariance:** Supports equivalent representations (`82.42`, `$82.42B`, `82.42 billion`, `82.420`).

---

## 2. Claim Matching Decision Protocol Matrix

| Claim Scenario | Generated Model Text Example | Ground Truth Claim | Evaluator Decision | Rationale |
| :--- | :--- | :--- | :---: | :--- |
| **1. Correct Bound Claim** | *"Q4 Revenue reached $82.42B."* | Revenue = $82.42B | **CORRECT_BOUND** | Metric alias and value are in proximity window. |
| **2. Wrong Value Bound** | *"Q4 Revenue reached $95.10B."* | Revenue = $82.42B | **WRONG_VALUE_BOUND** | Metric alias found, but value extracted ($95.10$) fails tolerance check. |
| **3. Metric Swap (Wrong Entity)** | *"Total Debt reached $82.42B."* | Revenue = $82.42B | **FAIL / MISSING_REVENUE** | Number $82.42$ is present but bound to Debt, not Revenue. |
| **4. Unsupported Claim** | *"The company acquired 15 startups."* | Not in Ground Truth | **UNSUPPORTED** | Claim is ignored or flagged as extra non-ground-truth content. |
| **5. Partially Correct Claim** | *"Revenue was $82.42B, EPS was $0.50."* | Revenue = $82.42B, EPS = $0.08 | **PARTIAL (50%)** | 1 out of 2 metric claims correctly bound. |
| **6. Format Invariance** | *"Q4 revenue stood at 82.42 billion dollars."* | Revenue = $82.42B | **CORRECT_BOUND** | Regex extracts `82.42` float regardless of currency symbol or word suffix. |

---

## 3. Evaluation Formulas

- **Task Claim Coverage ($F_{\text{claim}}$):**
  $$F_{\text{claim}} = \frac{\text{Count of CORRECT\_BOUND Claims}}{\text{Total Required Ground-Truth Claims}}$$

- **Strict Q1 Pass Rule ($A_{\text{task}}$):**
  $$A_{\text{task}} = \begin{cases} 1.0 & \text{if } F_{\text{claim}} \ge 0.75 \\ 0.0 & \text{otherwise} \end{cases}$$
