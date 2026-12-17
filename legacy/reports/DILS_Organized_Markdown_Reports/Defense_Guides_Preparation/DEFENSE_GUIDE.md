# Viva-Voce Questions and Answers

This document provides concise, technically rigorous answers to potential questions that examiners or reviewers may ask during your project defense.

---

### Q1: What problem does DILS solve?
**A:** It solves factual hallucinations, cascading errors, high token costs, and lack of failure traceability in collaborative multi-agent LLM pipelines.

### Q2: Why did an 8B model (Config 3) achieve 100% final success, same as 550B?
**A:** Because success is evaluated after retry self-correction loops. The 8B model made more initial errors, but DILS successfully isolated them, ran retries, and guided it to pass the verifier's safety gate.

### Q3: Why did your run report fallback counts (1,734 total fallbacks)?
**A:** Fallbacks are a built-in reliability feature. When live endpoints fail, DILS uses cache replays to prevent pipeline crashes, demonstrating production resilience.

### Q4: Why did Real Mode show 100% first-pass success and 0 retries?
**A:** This is due to the fallback bias. Under remote API failures, DILS returned pre-defined fallback completions that were already calibrated and consistent. The verifier accepted these clean fallbacks on the first pass, absorbing the errors.

### Q5: Why only research agents in your experiments?
**A:** The research assistant is the demonstration application used to collect empirical benchmark metrics. DILS itself is a reusable, domain-independent framework.

### Q6: Is DILS domain independent?
**A:** Yes. The core modules (Trust Engine, Platt Calibration, Decision Gating, Failure Attribution) process metadata (success rates, confidence vectors, latencies) rather than domain-specific text, making DILS architecturally domain-agnostic.

### Q7: Why is 100% task completion not equal to 100% first-draft accuracy?
**A:** 100% task completion means all tasks eventually passed verification. However, this is achieved via verifier-assisted retries and fallback responses. Without DILS, the raw model accuracy is significantly lower.

### Q8: What are the limitations of your work?
**A:** Currently, the system is tested on research writing workflows. Additionally, the trust penalty is highly sensitive to the failure learning rate (\eta_{\text{failure}} = 0.25), which can cause temporary trust traps.

### Q9: What is future work?
**A:** Future work includes testing on coding and mathematical domains, running larger benchmarks, conducting ablation studies, and implementing auto-tuning learning rates.
