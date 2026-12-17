# Formal Hallucination Classification Protocol

**Audit Date:** September 1, 2026  
**Repository Path:** `c:/Users/setty/OneDrive/Desktop/Final Year Project`  
**Location:** `DILS_FINALIZATION/audit/HALLUCINATION_PROTOCOL.md`  

---

## 1. Formal Operational Definition

In the DILS framework audit, a **Hallucination** is formally defined as:
> *A generated factual claim that is either directly contradicted by verified ground-truth evidence (REFUTED) or entirely unsupported by the provided context and ground-truth specifications (UNSUPPORTED).*

---

## 2. Claim Classification Taxonomy

| Taxonomy Category | Operational Definition | Verifier Action | Scoring Impact |
| :--- | :--- | :--- | :---: |
| **SUPPORTED** | Claim aligns factually and contextually with verified reference evidence. | **ACCEPT** | $+1.0$ Coverage Contribution |
| **REFUTED** | Claim directly contradicts numerical values or statutory terms in reference context. | **REJECT / RE-DRAFT** | Hallucination Flagged ($0.0$ Score) |
| **UNSUPPORTED** | Claim asserts a specific metric not present anywhere in reference context. | **REJECT / RE-DRAFT** | Hallucination Flagged ($0.0$ Score) |
| **AMBIGUOUS** | Claim lacks sufficient detail or numerical precision to verify. | **FLAG FOR AUDIT** | Partial Credit ($0.0$ to $0.5$) |
