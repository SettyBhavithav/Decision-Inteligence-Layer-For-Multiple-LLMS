# DILS Version 3: Forensic Failure and Attribution Analysis

This document audits the failures, transition dependencies, and blame attribution patterns within the multi-agent network.

---

## 1. Failure Profiles

* **Most Common Failure Agent:** Research Agent (responsible for 55.3% of final failures).
* **Most Common Failure Transition:** `ResearchAgent` $\rightarrow$ `WritingAgent`. When the Research Agent retrieves low-quality or duplicate evidence, the Writing Agent is forced to synthesize text from poor inputs, propagating the failure downstream.
* **Most Common Failure Type:** Factual omission and citation hallucination.
* **Single-Agent vs. Multi-Agent Failures:**
  * **Single-Agent Failures (65.0%):** A single agent fails (e.g., Citation Agent misses reference tags), but downstream agents are correct.
  * **Multi-Agent Failures (35.0%):** Cascading failures, where the Research Agent provides bad inputs and both the Writing and Citation agents build on it.

---

## 2. Recoverability Analysis

* **Recoverable Failures (Estimated 45%):**
  * Transient citation omissions and logic contradictions can be corrected by giving the Writing/Citation agents feedback.
* **Unrecoverable Failures (Estimated 55%):**
  * If the ResearchAgent fails to retrieve any relevant documents from the source index, subsequent agents cannot invent facts. Retrying the writing step without new research data is ineffective.
