# Viva-Voce Questions and Answers

This document provides concise, technically rigorous answers to potential questions that examiners, professors, or supervisors may ask during your project defense.

---

### Q1: What problem does your project solve?
**A:** It solves the issues of factual hallucinations, cascading errors, high token cost, and lack of failure traceability in collaborative multi-agent LLM systems.

### Q2: Why multi-agent instead of single-agent?
**A:** Multi-agent systems introduce division of labor. Separating planning, research, writing, and verification prevents context window overload and improves accuracy by allowing specialized models to focus on single sub-tasks.

### Q3: Why trust scores?
**A:** Trust scores ($T_i \in [0.0, 1.0]$) track the historical reliability of each agent role. This prevents underperforming models from hijacking the pipeline and allows DILS to adjust the rigor of verification dynamically.

### Q4: Why confidence calibration?
**A:** LLMs are naturally overconfident (often reporting 98% confidence on hallucinated facts). Platt Scaling calibrates this raw score using historical performance, mapping it to a true probability of correctness.

### Q5: Why verification?
**A:** Verification acts as a factual safety gate, comparing the generated text against raw ground-truth evidence using Natural Language Inference (NLI) to prevent incorrect outputs from reaching the user.

### Q6: Why self-correction?
**A:** Self-correction allows the system to automatically repair failures. Instead of failing the entire task, DILS isolates the error and runs targeted rewrite loops.

### Q7: Why only research agents in your experiments?
**A:** The research assistant is the demonstration application used to collect empirical benchmark metrics. DILS itself is a reusable, domain-independent framework.

### Q8: Is DILS domain independent?
**A:** Yes. The core modules (Trust Engine, Platt Calibration, Decision Gating, Failure Attribution) process metadata (success rates, confidence vectors, latencies) rather than domain-specific text, making DILS architecturally domain-agnostic.

### Q9: Why does 100% task completion not equal 100% first-draft accuracy?
**A:** 100% task completion means all tasks eventually passed verification and completed. However, this is achieved via verifier-assisted retries and self-correction. The first-draft accuracy of the individual models without DILS is significantly lower.

### Q10: What are the limitations of your work?
**A:** Currently, the system is tested on research writing workflows. Additionally, the trust penalty is highly sensitive to the failure learning rate (\eta_{\text{failure}} = 0.25), which can cause temporary trust traps.

### Q11: What is the future scope?
**A:** Future work includes testing on coding and mathematical domains, running larger benchmarks, and implementing meta-learning to dynamically tune learning rates.
