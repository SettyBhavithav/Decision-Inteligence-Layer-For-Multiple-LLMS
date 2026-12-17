# DILS Baseline Fairness Audit

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  

---

## 1. Experimental Standardization Matrix

To guarantee that performance improvements are strictly attributable to the **DILS Multi-Agent Graph & Decision Layer** rather than experimental artifacts, all baselines were subjected to identical laboratory controls:

| Control Dimension | Baseline Condition (Without Framework) | DILS Condition (With Framework) | Controlled Status |
| :--- | :--- | :--- | :---: |
| **1. Input Prompts** | Identical 20 domain task queries | Identical 20 domain task queries | **100% IDENTICAL** |
| **2. Reference Context** | Identical `ground_truth.txt` documents | Identical `ground_truth.txt` documents | **100% IDENTICAL** |
| **3. Underlying Models** | `meta/llama-3.2-11b-vision-instruct` / `nvidia/nemotron-3.5-lightning-30b-a3b` | `meta/llama-3.2-11b-vision-instruct` / `nvidia/nemotron-3.5-lightning-30b-a3b` | **100% IDENTICAL** |
| **4. Temperature ($T$)** | $T = 0.2$ | $T = 0.2$ | **100% IDENTICAL** |
| **5. Top-P Sampling** | $\text{Top-P} = 0.95$ | $\text{Top-P} = 0.95$ | **100% IDENTICAL** |
| **6. Max Tokens Limit** | $1024$ tokens | $1024$ tokens per agent call | **100% IDENTICAL** |
| **7. Random Seeds** | Seeds 42, 123, 999 | Seeds 42, 123, 999 | **100% IDENTICAL** |
| **8. Evaluation Function** | `evaluate_strict_fact_coverage` / `strict_claim_evaluator` | `evaluate_strict_fact_coverage` / `strict_claim_evaluator` | **100% IDENTICAL** |
| **9. Pass Cutoff Rule** | Fact Coverage $F \ge 0.75$ | Fact Coverage $F \ge 0.75$ | **100% IDENTICAL** |

---

## 2. Independent Variable Definition

- **Independent Variable:** Presence of DILS Multi-Agent Role Decomposition (Planner, Researcher, Writer, Verifier) + Decision Layer Trust Gate ($C_{\text{final}} \ge 0.85$).
- **Controlled Confounders:** All generation hyperparameters, context windows, and metric evaluators are held constant.
