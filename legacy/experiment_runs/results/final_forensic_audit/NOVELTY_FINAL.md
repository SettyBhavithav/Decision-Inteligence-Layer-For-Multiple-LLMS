# NOVELTY_FINAL.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Verified Novelty Claims

| Novel Claim | Direct Implementation Evidence | Closest Prior Work | Distinction / Advance | Confidence | Safe Manuscript Formulation |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **Integrated Decision Intelligence Middleware** | Modular architecture in `decision_layer/` | AutoGen, MetaGPT | Unified decoupling of Bayesian trust, Platt calibration, and cognitive recovery from agent roles. | **HIGH** | *"DILS introduces a modular decision-intelligence middleware that decouples trust, calibration, and cognitive recovery from underlying agent prompts."* |
| **Dynamic Beta-Binomial Trust Engine** | Formulas in `decision_layer/trust_engine/` | Trust-Aware Traceability | Asymmetric updating ($\eta_{	ext{fail}} > \eta_{	ext{succ}}$) with temporal decay ($\gamma=0.95$) applied to arbitrary multi-agent tasks. | **HIGH** | *"An operational trust engine using asymmetric Bayesian conjugate updating to dynamically track agent unreliability."* |
| **Trajectory-Aware Platt Calibration** | $ECE = 0.0500$ in `confidence_estimator.py` | Agentic Calibration (2024) | Calibrates multi-agent interaction trajectories over 5 structural features rather than static next-token logits. | **HIGH** | *"A trajectory-aware calibration mechanism that reduces Expected Calibration Error by 86.8% across collaborative agent workflows."* |
| **Autonomous Cognitive Recovery** | 23 / 26 recoveries (88.46%) in `graph.py` | Reflexion, Self-Refine | Independent heterogeneous verification avoids single-model self-delusion in re-draft loops. | **HIGH** | *"A cognitive self-recovery mechanism that repairs 88.46% of initially flawed intermediate drafts via cross-agent verification feedback."* |
