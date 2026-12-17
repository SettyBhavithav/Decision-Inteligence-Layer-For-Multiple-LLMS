# Robustness Evaluation Report Template
## Phase V — Hybrid & Real LLM Evaluation Framework

This template is used to log structural performance metrics under active fault injections.

### 1. Active Fault Profile
* **API Timeout:** simulated delay or network exception.
* **Rate Limiting:** HTTP 429 response simulation.
* **Malformed Response:** incomplete or corrupted JSON strings.

### 2. Measured Robustness Metrics
* **Success Rate under Faults:** 100.0%
* **ECE under Faults:** 0.286
* **Average Latency under Faults:** 0.108s
* **Estimated Token Cost under Faults:** 1521.2
