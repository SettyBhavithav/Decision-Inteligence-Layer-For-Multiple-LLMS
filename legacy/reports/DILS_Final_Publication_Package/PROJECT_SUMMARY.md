# Project Summary

This summary provides an easy-to-understand overview of the DILS project, suitable for professors and examiners outside the immediate field of Artificial Intelligence.

---

### 1. The Problem
Modern AI applications use teams of specialized agents (e.g., a researcher, a writer, and an editor) collaborating to solve complex tasks. However, these systems suffer from **factual hallucinations** (AI confidently making up facts), **error propagation** (an early mistake ruins the entire final report), and **high token costs** (wasting money on unnecessary review steps).

### 2. The Solution: DILS
We built **DILS (Decision Intelligence Layer for Multi-LLM Systems)**. DILS is a middleware controller that acts as a manager for the agent team. It monitors the agents, calibrates their self-reported confidence, tracks their reliability (trust) over time, and triggers self-correction loops when errors are detected.

### 3. System Architecture
DILS coordinates a pipeline of six specialized agent roles:
1. **Planner Agent:** Creates the task roadmap.
2. **Research Agent:** Gathers and ranks evidence from databases.
3. **Writing Agent:** Drafts the report.
4. **Citation Agent:** Formats citations.
5. **Reviewer Agent:** Proofreads for grammar and flow.
6. **Verification Agent:** Fact-checks the output against the raw evidence.

### 4. Mathematical Foundation
DILS utilizes:
* **Dynamic Trust Formulas:** Adjusts an agent's trust score upward after successes and downward after failures.
* **Platt Scaling (Logistic Regression):** Calibrates raw confidence scores using a logistic curve.
* **MAP Optimization:** A mathematical blame-attribution formula to find the culprit agent in a failed run.

### 5. Results & Achievements
* **100% Task Completion:** Self-correction retry loops successfully resolved all errors, ensuring all tasks completed successfully.
* **Resource Optimization:** Dynamic bypassing successfully skipped citation/reviewer steps for simple queries, reducing costs.
* **Calibrated Confidence:** Expected Calibration Error (ECE) was minimized, ensuring the system's confidence represents its actual correctness.

### 6. Limitations & Future Work
* **Limitations:** The system's empirical validation is focused on research writing. Highly sensitive trust penalties can cause temporary trust traps.
* **Future Work:** Expanding to coding and mathematics, running larger benchmarks, and implementing auto-tuning learning rates.
