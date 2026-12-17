# DILS: Scientific Hypotheses for Live LLMs
## Phase I — Design Specification (Research-Grade)

This document formalizes the hypotheses and expected empirical behaviors for the 7 live LLM configurations.

---

## 1. Core Hypotheses (H1 - H5)

* **Hypothesis 1 (Adaptive Trust Recovery):** Prior-modulated learning rates accelerate trust recovery for high-performing models (Configs 3, 6, 7) post-transient API failures while preventing trust spikes for models with low logical consistency (Configs 1, 5).
* **Hypothesis 2 (Autoregressive Calibration):** Integrating confidence history ($C_{\text{history}}$) into the Platt calibrator reduces ECE by more than 15% under heterogeneous networks (Config 1) compared to uncalibrated baselines.
* **Hypothesis 3 (Dynamic Retry Gating):** Extending the retry budget dynamically for high-complexity subtasks rescues at least 10% of tasks from premature failures, particularly for models with high parameter counts (Configs 3, 4, 6).
* **Hypothesis 4 (Complexity-Aware Bypassing):** Lowering bypass thresholds to 0.78 for low-complexity steps yields at least 15% execution speedups and 10% token savings without compromising final output safety.
* **Hypothesis 5 (Maximum A Posteriori Failure Attribution):** Jointly minimizing the product of calibrated confidence and agent trust correctly attributes faults to the root cause agent in Configs 1–7 with $\ge 95\%$ diagnostic accuracy under single-point failures.

---

## 2. Model-Specific Expected Performance & Sensitivity

We hypothesize specific behaviors across the 7 configurations:

### Configuration 1: Mixed-Model DILS Implementation
* *Expectation:* Optimal cost-performance trade-off. Bypassing non-essential verification (Citation/Reviewer) saves significant token count because the cheaper flash models (`deepseek-v4-flash` and `step-3.7-flash`) are audited by the robust Nemotron verify agent.
* *Sensitivity:* Highly dependent on the correctness of `nvidia-nemotron-nano-9b-v2` as a verifier.

### Configuration 2: All deepseek-v4-flash
* *Expectation:* Lowest latency and token cost, but vulnerable to reasoning-depth hallucinations.
* *Sensitivity:* High retry counts are expected under complex logic.

### Configuration 3: All llama-3.3-70b-instruct
* *Expectation:* Stable success rates and high calibration alignment. Very low ECE due to strong instruction-following capabilities.
* *Sensitivity:* Moderate latency overhead.

### Configuration 4: All qwen3.5-122b-a10b
* *Expectation:* High factual accuracy on scientific tasks, but high API token latency.
* *Sensitivity:* Vulnerable to minor formatting variations requiring JSON parser retries.

### Configuration 5: All gemma-4-31b-it
* *Expectation:* High factual retrieval recall, but trust recovery will be highly volatile due to a higher frequency of transient failures.
* *Sensitivity:* Platt scaling calibration will show wider confidence intervals.

### Configuration 6: All nemotron-3-ultra-550b-a55b
* *Expectation:* Maximum success rate and F1 scores. Low hallucination rate due to high parameter capacity.
* *Sensitivity:* Highest execution cost and token latency.

### Configuration 7: All gpt-oss-120b
* *Expectation:* High writing flow and logical reasoning depth.
* *Sensitivity:* Success rate will be comparable to Configuration 3, but trust scores will converge more slowly post-failure.
