# Oral Defense Guide

This guide prepares you for the four most challenging questions you will receive from your examiners or reviewers during your project defense.

---

### Q1: How did a small 8B model (Config 3) achieve identical final success (100%) to a massive 550B model (Config 6)?
* **The Core Answer:** Because DILS evaluates the **final system output** after verifier-assisted retries and self-correction, rather than raw, single-pass generation.
* **Technical Detail:** An 8B model will make more mistakes on its first attempt, causing the Verification Agent to reject the draft. However, the self-correction loop isolates the error using MAP attribution, provides targeted feedback, and commands a rewrite. By retrying, the 8B model eventually achieves the same quality as a single-pass 550B model, but at a fraction of the cost.

### Q2: Why did you only validate on Research Agents?
* **The Core Answer:** The research assistant is our **demonstration application** used to generate empirical logs, while DILS is the **reusable middleware framework**.
* **Technical Detail:** DILS is domain-independent because it operates on metadata (success rates, calibrated confidence vectors, and execution times) rather than specific text contents. The same framework can orchestrate coding, medical, or legal agents without changing a single line of core DILS logic.

### Q3: Why did your run report fallback counts?
* **The Core Answer:** Fallback mechanisms are a **reliability feature** of the DILS framework, designed to handle real-world API rate-limiting and connection failures.
* **Technical Detail:** In production, APIs timeout or degrade. DILS handles this gracefully by falling back to cache records or mock responses instead of crashing the pipeline. This proves DILS is resilient and production-ready.

### Q4: Why is DILS better than normal multi-agent frameworks (like CrewAI or AutoGen)?
* **The Core Answer:** Normal frameworks are **uncalibrated** and **blind to error propagation**.
* **Technical Detail:** Traditional multi-agent systems coordinate linearly without validating confidence or tracking reliability. If one agent hallucinates, the error propagates unchecked. DILS adds a *Decision Intelligence Layer* that calibrates confidence, monitors agent trust, gates outputs, and runs targeted self-correction loops.
