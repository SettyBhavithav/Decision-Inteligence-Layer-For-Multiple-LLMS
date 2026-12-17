# Core Scientific Contributions

This document lists the actual, verified contributions of the DILS framework project:

1. **Trust-Aware Orchestration:** Designed and implemented a dynamic trust engine that updates agent reliability scores ($T_i \in [0.0, 1.0]$) based on success streaks and long-term historical performance.
2. **Confidence Calibration:** Built an online Platt Scaling confidence calibration model using a 5-feature logistic regression to correct LLM overconfidence.
3. **Verification-Driven Self-Correction:** Developed a fact-checking safety gate that evaluates drafts against ground-truth evidence using LLM-as-a-Judge instruction prompting (functionally equivalent to Natural Language Inference contradiction detection), triggering self-correction when errors are found.
4. **Dynamic Routing:** Created a complexity-aware bypassing manager that skips citation and reviewer steps for simple tasks, reducing latency and cost.
5. **Failure Attribution:** Implemented a Maximum A Posteriori (MAP) failure attribution engine to pinpoint the original culprit agent in a failed execution trajectory.
6. **Multi-Model Evaluation Framework:** Built an evaluation rig running across Simulation, Hybrid, and Real modes to benchmark heterogeneous agent teams.
