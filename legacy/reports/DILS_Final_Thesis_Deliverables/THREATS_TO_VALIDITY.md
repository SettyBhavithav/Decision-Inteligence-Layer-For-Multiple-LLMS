# Threats to Validity

This document details the internal, external, construct, and conclusion threats to validity for the DILS framework evaluation.

---

## 1. Internal Validity
* **Effect of Retries:** The system allows up to 4 retries per subtask. This retry budget acts as an internal confounding variable: models that fail initially are given multiple attempts, which significantly inflates the final task completion rate.
* **Effect of Fallback Mechanisms (The Fallback Bias):** 
  * During live sweeps under Real Mode, remote API endpoints experienced significant rate-limiting and timeouts. To prevent execution failures, DILS executed a total of **1,734 fallbacks** across all sweeps.
  * The most affected models were:
    * `nvidia/nemotron-3-ultra-550b-a55b`: **661 fallbacks**
    * `mistralai/mistral-nemotron`: **526 fallbacks**
    * `google/gemma-2-2b-it`: **354 fallbacks**
  * The primary fallback causes were rate-limit errors and **147 request timeouts**.
  * Since DILS resolves fallbacks by returning a pre-defined, factual, and consistent response (`get_fallback_json()`), this mechanism absorbed real-world model errors and biased the metrics towards 100% first-pass success.
* **Verifier-Assisted Completion:** The success rate measures the final verifier-accepted output, not the raw, single-pass generation capability of the underlying LLM.

## 2. External Validity
* **Research-Domain-Only Evaluation:** Empirical benchmarks were conducted exclusively on research writing. The generalizability of the trust and calibration weights to other domains (such as coding or math) has not yet been experimentally verified.
* **Limited Benchmark Size:** The evaluation was conducted over 8 tasks and 3 seeds per configuration. While sufficient for framework logic verification, larger datasets are required to prove general capability.

## 3. Construct Validity
* **Task Completion vs. Model Accuracy:** The 100% success rate represents *Task Completion* (the verifier eventually accepted the output). It does not mean the underlying LLM was 100% accurate on its first draft. Without DILS, the raw model accuracy is significantly lower.

## 4. Conclusion Validity
* **The Ceiling Effect:** Because DILS runs verifier-assisted self-correction retries and returns clean fallbacks during API failures, all configurations successfully completed the benchmark (100% final success). This creates a "ceiling effect" that renders success rate alone uninformative. Latency, cost, and retry counts must be used as the primary differentiators.
