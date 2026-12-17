# Formal Hallucination Classification Protocol

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Module:** `evaluation/HALLUCINATION_PROTOCOL.md`  

---

## 1. Formal Definition of Hallucination

In the DILS framework audit, a **Hallucination** is formally defined as:
> *A generated factual claim that is either directly contradicted by verified ground-truth evidence (REFUTED) or entirely unsupported by the provided context and ground-truth specifications (UNSUPPORTED).*

---

## 2. Claim Classification Taxonomy

Every atomic claim $c \in Y$ extracted from generated text $Y$ is classified into one of four mutually exclusive operational categories against ground-truth evidence $E$:

| Taxonomy Category | Operational Definition | Verifier Action | Scoring Impact |
| :--- | :--- | :--- | :---: |
| **SUPPORTED** | Claim $c$ aligns factually and contextually with evidence $E$. | **ACCEPT** | $+1.0$ Coverage Contribution |
| **REFUTED** | Claim $c$ directly contradicts numerical values or statutory terms in $E$. | **REJECT / RE-DRAFT** | Hallucination Flagged ($0.0$ Score) |
| **UNSUPPORTED** | Claim $c$ asserts a specific metric or assertion not present anywhere in $E$. | **REJECT / RE-DRAFT** | Hallucination Flagged ($0.0$ Score) |
| **AMBIGUOUS** | Claim $c$ lacks sufficient detail or numerical precision to verify against $E$. | **FLAG FOR AUDIT** | Partial Credit ($0.0$ to $0.5$) |

---

## 3. Concrete Empirical Examples from Raw Experiments

### Example 1: Refuted Claim (Legal Task `LEG_02`)
- **Generated Model Draft:** *"Commercial NDA counterparty breach notification window is 15 business days."*
- **Ground-Truth Evidence $E$:** *"Mandatory breach notification window is 72 hours."*
- **Classification:** **REFUTED (Hallucination)**
- **Framework Action:** `VerificationAgent` flagged numeric contradiction ($15 \text{ days} \neq 72 \text{ hours}$), rejected draft, and triggered Writer re-draft.
- **Final Result:** Re-draft corrected notification window to 72 hours.

### Example 2: Unsupported Claim (Software Engineering Task `SW_01`)
- **Generated Model Draft:** *"Backing Redis cluster version is Redis 6.2 standalone deployment."*
- **Ground-Truth Evidence $E$:** *"Redis cluster version 7.0.11."*
- **Classification:** **REFUTED / UNSUPPORTED (Hallucination)**
- **Framework Action:** `VerificationAgent` rejected Redis version discrepancy.
- **Final Result:** Re-draft corrected cluster version to Redis 7.0.11.

### Example 3: Refuted Metric Claim (Finance Task `FIN_04`)
- **Generated Model Draft:** *"SEC disclosures indicate an interest coverage ratio of 5.50."*
- **Ground-Truth Evidence $E$:** *"Interest coverage ratio is 3.12."*
- **Classification:** **REFUTED (Hallucination)**
- **Framework Action:** `VerificationAgent` detected ratio discrepancy ($5.50 \neq 3.12$) and triggered self-correction.
- **Final Result:** Re-draft corrected ratio to 3.12.
