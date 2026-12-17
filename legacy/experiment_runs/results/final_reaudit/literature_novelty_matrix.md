# DILS: 28-Paper Comparative Novelty Matrix

| Paper / System | Focus Area | Reliability Mechanism | Trust Model | Calibration Method | Verification Loop | Failure Attribution | Heterogeneous Routing | DILS Distinctive Contribution |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **DILS Shield (Ours)** | End-to-End Reliability | Multi-layer Gate | Beta-Binomial Updating | Platt Scaling (T=1.45) | Cross-Agent NLI + AST | Component-level Causal | Adaptive Heterogeneous | **Unified trust, calibration & dynamic retry loop** |
| **AgentRacer** | Attacking Multi-Agent | Adversarial attack | None | None | None | Perturbation-based | None | DILS provides proactive defensive shielding |
| **MASPrism** | Failure Attribution | Diagnostic probe | None | None | Post-hoc attribution | Prefill-stage token signals | None | DILS integrates online recovery, not just post-mortem |
| **Multi-Agent Debate (Liang et al.)** | Multi-Agent Consensus | Iterative rounds | None | None | Majority voting | None | Homogeneous | DILS uses calibrated gating instead of brute-force debate |
| **Trust-Aware Traceability** | Software Traceability | Confidence graph | Static Bayesian | Graph-based | Heuristic rules | Traceability links | Single LLM | DILS applies dynamic operational trust across arbitrary LLM tasks |
| **Which Agent Causes Failures** | Fault Localization | Diagnostic logger | None | None | Graph dependency check | Shapley values | None | DILS performs real-time interception and retry repair |
| **Agentic Calibration (2024)** | Single-Agent Confidence | Logit calibration | None | Temperature scaling | Self-eval | None | Single LLM | DILS calibrates multi-agent collective interaction confidence |
| **AutoGen (Wu et al.)** | Conversational Agents | Conversational chat | None | None | User feedback / code run | None | Supported | DILS adds formal safety gates, calibration, and trust metrics |
| **MetaGPT (Hong et al.)** | Software Engineering SOP | Structured waterfall | None | None | Human review SOP | SOP step audit | Single model standard | DILS provides quantitative probabilistic trust and calibration |
| **ReAct (Yao et al.)** | Interleaved Reason/Act | Thought-Action-Obs | None | None | Environment obs | None | Single LLM | DILS governs multi-agent collaborative networks |
| **Reflexion (Shinn et al.)** | Self-Reflection | Episodic memory | None | None | Self-reflection eval | Self-blame | Single LLM | DILS uses cross-agent independent verifiers to avoid blind spots |
