# Paper Positioning: Scientific Wording Guidelines

To ensure the DILS paper is accepted by Q1-grade reviewers, we must avoid overclaiming and use precise, scientifically conservative language. This document maps out exact wording transformations.

---

## Wording Mappings

### 1. Factual Accuracy vs. Task Completion
* ❌ **Bad Wording (Overclaiming):** "Our models achieved perfect accuracy."
*  **Good Wording (Scientific):** "The DILS framework achieved complete benchmark task completion under verifier-assisted execution."
* **Justification:** "Perfect accuracy" implies that the underlying language models never make mistakes. In reality, the models did make mistakes, but the DILS verification and self-correction loops successfully detected and repaired them, leading to 100% final task completion.

### 2. Domain Scope
* ❌ **Bad Wording (Overclaiming):** "DILS works in every domain."
*  **Good Wording (Scientific):** "DILS is architecturally domain-agnostic but experimentally validated on research-oriented workflows."
* **Justification:** We cannot claim a system works in every domain without empirical data for all domains. Describing it as "architecturally domain-agnostic" highlights its modular design while honestly stating the scope of our experiments.

### 3. Trust System Capability
* ❌ **Bad Wording (Overclaiming):** "DILS completely eliminates agent errors and trust issues."
*  **Good Wording (Scientific):** "The dynamic trust engine models agent reliability to mitigate cascading errors in sequential workflows."
* **Justification:** Reviewers reject absolute terms like "completely eliminates." Describing it as "mitigating cascading errors" is accurate, measurable, and scientifically sound.
