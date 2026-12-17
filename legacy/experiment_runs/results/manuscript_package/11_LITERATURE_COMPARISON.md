# 11: 28-PAPER LITERATURE COMPARISON & CITATION MATRIX
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Comparative Positioning Against Prior Work

| Paper / Framework | Year | Evaluated Scope | Reliability / Gating Mechanism | Trust Model | Calibration | Heterogeneous Support | Direct Head-to-Head? | How DILS Differs |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **DILS Shield (Ours)** | 2026 | Multi-domain + benchmarks | Multi-layer verification gate | Beta-binomial | Platt scaling | Yes (Cross-provider) | **Proposed Anchor** | Unified decision layer combining trust, calibration & redrafting |
| **AgentRacer** | 2024 | Multi-agent robustness | Adversarial race perturbations | None | None | None | No (Benchmark-level) | Evaluates failure vulnerabilities; DILS provides proactive defense |
| **MASPrism** | 2024 | Multi-agent attribution | Prefill-stage token probes | None | None | None | No (Benchmark-level) | Diagnostic post-mortem tool; DILS performs online intervention |
| **Multi-Agent Debate (Liang et al.)** | 2023 | Consensus reasoning | Multi-round debate | None | None | Homogeneous | Yes (Comparable protocol) | Debate uses brute-force polling; DILS uses calibrated gating |
| **Trust-Aware Traceability** | 2024 | Software engineering | Static Bayesian confidence | Static Bayesian | Graph-based | Single LLM | No (Benchmark-level) | Domain-specific to SE artifacts; DILS generalizes across domains |
| **Which Agent Causes Failures** | 2024 | Fault localization | Shapley value attribution | None | None | None | No (Benchmark-level) | Offline fault assignment; DILS performs live recovery |
| **AutoGen (Wu et al.)** | 2023 | Conversational agents | Open chat interaction | None | None | Yes | Yes (Direct Sweep) | AutoGen lacks probabilistic safety gates and calibration |
| **MetaGPT (Hong et al.)** | 2023 | Software SOPs | Structured waterfall SOP | None | None | Single model | Yes (Direct Sweep) | MetaGPT uses deterministic SOPs without adaptive confidence |
| **ReAct (Yao et al.)** | 2022 | Interactive reasoning | Thought-Action-Observation | None | None | Single model | No (Benchmark-level) | Single-agent execution; DILS governs multi-agent networks |
| **Reflexion (Shinn et al.)** | 2023 | Self-reflection | Episodic memory reflection | None | None | Single model | No (Benchmark-level) | Single-agent self-eval; DILS uses independent heterogeneous verifiers |

---

## 2. Citation Protocol Rules for the Manuscript:
- Always use the qualifier: *"DILS achieved X on the evaluated benchmark subset, compared with Y reported by [Paper] under its original experimental setting. Because models, task subsets, and protocols differ, this represents a benchmark-level comparison rather than a direct head-to-head evaluation."*
