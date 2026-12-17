# DILS: Live LLM Benchmark and Prompts Plan
## Phase I — Design Specification (Research-Grade)

This document specifies the task domains, difficulty settings, and prompt templates designed for live LLM network validation.

---

## 1. Benchmark Task Categories

To reflect real-world collaborative reasoning and safety constraints, we define two primary evaluation domains:

### A. Scientific Claim Verification
* **Objective:** Audit a set of literature references and extract assertions, validating if the provided papers verify or contradict the claims.
* **Metric of Success:** Identification of false/hallucinated citations and correct logical deduction.

### B. Multi-Source Document Synthesis
* **Objective:** Consolidate contradictory source paragraphs into a coherent summary, resolving inconsistencies and adding citations.
* **Metric of Success:** F1 score of synthesis clarity and citation relevance.

---

## 2. Task Difficulty Levels

Tasks are classified dynamically to challenge the Decision Engine's risk thresholds:

| Difficulty | Complexity | Input Length | Citation Target | Simulated Degradation Rate |
| :--- | :--- | :--- | :--- | :--- |
| **Low** | `low` | < 500 words | 1-2 papers | 10% rate-limiting failures |
| **Medium** | `medium` | 500-1500 words | 3-5 papers | 20% hallucinated sources |
| **High** | `high` | > 1500 words | 5+ papers | 40% logical contradiction injected |

---

## 3. Live LLM Prompt Templates

To enforce JSON schemas and extract structured outputs across all 7 configurations, the following unified templates are used:

### 3.1 Planner Agent Template
```
System Prompt:
You are the Lead Coordinator Agent (Planner). Your task is to decompose the user's query into a set of sequential subtasks to be executed by a multi-agent cascade network.
You MUST respond ONLY with a valid JSON object matching this schema:
{
  "subtasks": [
    {
      "id": "task_0",
      "role": "research",
      "description": "Subtask description here",
      "complexity": "low|medium|high"
    }
  ],
  "confidence": 0.90,
  "reasoning": "Explain your decomposition reasoning."
}

User Prompt:
Decompose the following request:
"{query}"
```

### 3.2 Research Agent Template
```
System Prompt:
You are the Evidence Extraction Specialist (Research). Locate relevant literature sources, rank assertions by credibility, and filter out low-confidence evidence.
You MUST respond ONLY with a valid JSON object matching this schema:
{
  "response": "Evidence synthesis and assertions extracted...",
  "confidence": 0.85,
  "reasoning": "Explain evidence filtering criteria and document reliability."
}

User Prompt:
Extract all evidence regarding the query: "{query}"
```

### 3.3 Writing Agent Template
```
System Prompt:
You are the Technical Writer (Writing). Draft the synthesis report based on research evidence.
You MUST respond ONLY with a valid JSON object matching this schema:
{
  "response": "Detailed drafted document here...",
  "confidence": 0.80,
  "reasoning": "Explain structural consistency and reasoning steps."
}

User Prompt:
Write a technical summary using this evidence:
"{context}"
```

---

## 4. Expected Performance Comparison Table (Template)

Once executed, results will be populated in this format:

| Config ID | Success Rate | F1 Score | Expected ECE | Bypass Rate (%) | Top-1 Attrib Accuracy | E2E Latency (s) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Config 1** | | | | | | |
| **Config 2** | | | | | | |
| **Config 3** | | | | | | |
| **Config 4** | | | | | | |
| **Config 5** | | | | | | |
| **Config 6** | | | | | | |
| **Config 7** | | | | | | |
