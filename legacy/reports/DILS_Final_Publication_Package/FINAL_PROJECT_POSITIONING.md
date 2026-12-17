# Final Project Positioning: DILS Framework

This document outlines the positioning of the DILS (Decision Intelligence Layer for Multi-LLM Systems) framework, defining the exact problems it solves, the theoretical justification for its design, and the distinction between the core framework and the demonstration application.

---

## 1. The Problem
Single-agent LLM systems suffer from critical real-world vulnerabilities when deployed on complex tasks:
1. **Factual Hallucinations:** Large Language Models (LLMs) make up claims and figures while presenting them as fact.
2. **Overconfidence:** LLMs are naturally uncalibrated, reporting high certainty (e.g., 98%) on incorrect assertions.
3. **Lack of Accountability:** Standard LLM calls provide no audit trails or diagnostic traces when they fail.
4. **Error Propagation:** In multi-step pipelines, a mistake made in an early generation step cascades downstream unchecked, corrupting the final output.

---

## 2. The Solution: DILS Framework
To address these challenges, DILS introduces a **trust-aware orchestration middleware layer** for multi-agent systems. DILS monitors execution metadata, calibrates self-reported confidence, tracks agent reliability, and enforces self-correction loops when factual inconsistencies are detected.

---

## 3. Framework vs. Application Decoupling

"The research assistant is the demonstration application, while DILS itself is the reusable framework."

### DILS Framework Components (Core Middleware)
The core reusable DILS layer operates purely on abstract metadata vectors (success rates, confidence scores, latencies) and is domain-independent:
* **Trust Engine:** Calculates and updates running agent reliability scores ($T_i \in [0.0, 1.0]$).
* **Confidence Calibration:** Platt Scaling engine calibrating raw self-reported confidence.
* **Verification Layer:** General fact-checking interface comparing outputs against source evidence.
* **Self-Correction Engine:** Orchestrates feedback-rewrite loops.
* **Dynamic Routing:** Manages complexity-dependent token-saving bypassing shortcuts.
* **Failure Attribution:** Pinpoints the culprit agent step using Maximum A Posteriori (MAP) inference.

### Application Components (Research Assistant Demo)
The application is a specific text-generating instantiation of DILS focused on academic writing:
* **Planner Agent:** Creates the subtask roadmap.
* **Research Agent:** Performs semantic search and retrieves evidence.
* **Writing Agent:** Drafts the text paragraphs.
* **Citation Agent:** Formats academic citations (e.g., APA).
* **Reviewer Agent:** Proofreads for grammar and flow.
* **Verification Agent:** Evaluates the draft against the research evidence.
