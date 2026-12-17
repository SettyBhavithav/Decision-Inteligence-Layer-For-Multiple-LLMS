# DILS: Real-World LLM Evaluation Protocol
## Phase I — Design Specification (Research-Grade)

This document specifies the research protocol for evaluating the DILS framework against live Large Language Models (LLMs) via the NVIDIA NIM Integration API.

---

## 1. Experimental Objectives
The primary objectives of this evaluation are:
1. **Empirical Validation:** Verify that DILS improves multi-agent task correctness and safety when deployed on live model APIs.
2. **Cross-Model Robustness:** Evaluate DILS performance across homogeneous and heterogeneous LLM network configurations.
3. **Statistical Validity:** Quantify the significance of reliability improvements, token bandwidth savings, and diagnostic correctness across all evaluated configurations.

---

## 2. Research Questions (RQs)
* **RQ1: Task Synthesis Quality:** Does the DILS decision gating mechanism significantly increase the task success rate and F1 scores of live multi-agent collaborative networks compared to unmitigated baselines?
* **RQ2: Calibration Efficacy:** Does the autoregressive 5-feature Platt scaling model maintain low Expected Calibration Error (ECE) across different model classes under varying degradation rates?
* **RQ3: Communication Efficiency:** How much token bandwidth and API execution latency are saved by complexity-aware verification bypassing?
* **RQ4: Failure Attribution Accuracy:** How accurately does the joint MAP failure attribution algorithm isolate the true culprit role under simultaneous or cascaded live API timeouts/failures?

---

## 3. Evaluated Model Configurations

The protocol requires evaluating the following exactly defined network configurations:

| Configuration | Role: Planner | Role: Research | Role: Writing | Role: Citation | Role: Reviewer | Role: Verification |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Config 1** | `nvidia-nemotron-nano-9b-v2` | `deepseek-v4-flash` | `step-3.7-flash` | `step-3.7-flash` | `nvidia-nemotron-nano-9b-v2` | `nvidia-nemotron-nano-9b-v2` |
| **Config 2** | `deepseek-v4-flash` | `deepseek-v4-flash` | `deepseek-v4-flash` | `deepseek-v4-flash` | `deepseek-v4-flash` | `deepseek-v4-flash` |
| **Config 3** | `llama-3.3-70b-instruct` | `llama-3.3-70b-instruct` | `llama-3.3-70b-instruct` | `llama-3.3-70b-instruct` | `llama-3.3-70b-instruct` | `llama-3.3-70b-instruct` |
| **Config 4** | `qwen3.5-122b-a10b` | `qwen3.5-122b-a10b` | `qwen3.5-122b-a10b` | `qwen3.5-122b-a10b` | `qwen3.5-122b-a10b` | `qwen3.5-122b-a10b` |
| **Config 5** | `gemma-4-31b-it` | `gemma-4-31b-it` | `gemma-4-31b-it` | `gemma-4-31b-it` | `gemma-4-31b-it` | `gemma-4-31b-it` |
| **Config 6** | `nemotron-3-ultra-550b-a55b` | `nemotron-3-ultra-550b-a55b` | `nemotron-3-ultra-550b-a55b` | `nemotron-3-ultra-550b-a55b` | `nemotron-3-ultra-550b-a55b` | `nemotron-3-ultra-550b-a55b` |
| **Config 7** | `gpt-oss-120b` | `gpt-oss-120b` | `gpt-oss-120b` | `gpt-oss-120b` | `gpt-oss-120b` | `gpt-oss-120b` |

---

## 4. Evaluation Metrics
The protocol tracks the following metrics programmatically:
1. **Success Rate:** $\text{Success} = \frac{N_{\text{correct}}}{N_{\text{total}}}$ where correctness is audited against ground truth benchmarks.
2. **F1 Score:** Harmonic mean of precision and recall based on accept/reject decisions.
3. **Expected Calibration Error (ECE):** Sample-weighted average deviation between self-reported confidence intervals and correctness rates.
4. **Hallucination Rate:** Frequency of accepted responses containing ungrounded or contradicted assertions.
5. **Trust Evolution:** Trajectory logs of trust scores $T_i^{(t)}$ over consecutive queries.
6. **Latency:** End-to-end processing execution wall time.
7. **Communication Savings (Filter Ratio):** Percentage of bypassed verification steps.
8. **Failure Attribution Accuracy:** Top-1 diagnosis accuracy mapping detected faults to ground-truth failure-injected steps.
9. **Retry Count:** Number of feedback loop retries consumed per subtask.
10. **Decision Distribution:** The ratio of ACCEPT, VERIFY, and REJECT actions.

---

## 5. Statistical Analysis Plan
* **Pairwise t-tests:** Run paired two-sample t-tests comparing Proposed vs. Baselines for every model configuration to determine statistical significance (threshold $\alpha = 0.05$).
* **ANOVA & Kruskal-Wallis:** Apply one-way Analysis of Variance (ANOVA) across the 7 configurations to determine if DILS improvements generalize across model classes. Use non-parametric Kruskal-Wallis test if normality assumptions fail.
* **Cohen's d:** Quantify effect size for all comparisons (small: $0.2$, medium: $0.5$, large: $0.8$).

---

## 6. Project Folder Structure

The real-life evaluation suite must be organized under the `real_life_evaluation/` folder as follows:
```
real_life_evaluation/
├── REAL_LLM_EVALUATION_PROTOCOL.md  # Experimental spec
├── REAL_LLM_BENCHMARK_PLAN.md      # Tasks and prompts
├── REAL_LLM_HYPOTHESES.md          # Gating hypotheses
├── REAL_LLM_REPRODUCIBILITY.md     # Seed and API details
├── runner.py                        # Live script runner (DO NOT IMPLEMENT YET)
├── results/                         # Live logs and reports
│   ├── config_1_raw.json
│   ├── config_2_raw.json
│   └── final_comparative_table.md
```

---

## 7. Execution Workflow
1. **Pre-Flight Check:** Verify `NIM_API_KEY` is loaded and test a 1-query ping to the NVIDIA NIM integration servers.
2. **Data Loading:** Load the ground-truth benchmark tasks defined in `REAL_LLM_BENCHMARK_PLAN.md`.
3. **Serial Sweeps:** Run each of the 7 configurations sequentially. Maintain strict API cooldown delays (e.g., 2.0s) to prevent rate-limiting bias.
4. **Attribution Audits:** Inject synthetic API errors (timeouts) during pre-designated step intervals to evaluate MAP failure attribution.
5. **Statistical Output:** Export the final results directly to `real_life_evaluation/results/` and render comparison markdown tables.
