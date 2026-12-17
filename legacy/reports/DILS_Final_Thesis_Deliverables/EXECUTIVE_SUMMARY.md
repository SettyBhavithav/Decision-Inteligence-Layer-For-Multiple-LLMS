# Executive Summary

This executive summary provides an overview of the DILS project, structured to be easily understood by academic board professors outside the field of Artificial Intelligence.

---

### 1. Problem
Modern AI applications use teams of specialized agents (e.g., a planner, a researcher, and a writer) collaborating to solve complex tasks. However, these systems suffer from **factual hallucinations** (AI confidently making up facts), **error propagation** (an early mistake cascades downstream and ruins the final report), and **high token costs** (wasting money on redundant steps).

### 2. Motivation
In critical domains (like medicine, law, or engineering), AI cannot be deployed if it presents false facts with high confidence. We need a middleware manager layer that calibrates AI confidence, tracks agent reliability, and catches errors before delivery.

### 3. Architecture
DILS coordinates a pipeline of six specialized agent roles (Planner, Researcher, Writer, Citation, Reviewer, Verifier). It acts as a middleware supervisor, intercepting all agent outputs and making routing decisions.

### 4. Mathematics
DILS utilizes:
* **Dynamic Trust Updates:** Adjusts an agent's trust score upward after successes and downward after failures.
* **Platt Scaling (Logistic Regression):** Calibrates raw confidence scores using a logistic curve.
* **MAP Optimization:** A mathematical blame-attribution formula to find the culprit agent in a failed run.

### 5. Experiments
We executed the framework across 7 configurations, 3 seeds, and 8 tasks under three modes: Simulation (offline logic testing), Hybrid (cache replay), and Real (live API calls using Gemma, Llama, Stepfun, and GPT-OSS).

### 6. Results
* **100% Task Completion:** Self-correction retry loops successfully resolved all errors, ensuring all tasks completed successfully.
* **Resource Optimization:** Dynamic bypassing successfully skipped citation/reviewer steps for simple queries, reducing costs.
* **Calibrated Confidence:** ECE was minimized, ensuring the system's confidence represents its actual correctness.

### 7. Limitations
The empirical evaluation was conducted on research-oriented writing workflows. Highly sensitive trust penalties can cause temporary trust traps.

### 8. Future Work
Future research will validate DILS on coding and medical datasets, run larger benchmark sweeps, and conduct component ablation studies.
