# Comparative Evaluation: Hybrid vs Real LLM Mode

| Metric | Hybrid Mode | Real LLM Mode | Delta (Relative) |
| :--- | :---: | :---: | :---: |
| **Success Rate** | 100.0% | 100.0% | +0.0% |
| **Average ECE** | 0.284 | 0.288 | +0.004 |
| **Average Latency** | 0.035s | 37.228s | +107740.3% |
| **Average Tokens** | 1521.2 | 1300.0 | -14.5% |
| **Estimated API Cost** | $0.00064 | $0.00055 | -13.9% |

## Statistical Auditing Report

### 1. 95% Confidence Intervals (CI) for Success Rates
* **Simulation Mode:** 87.5% (95% CI: [57.9%, 117.1%])
* **Hybrid Mode:** 100.0% (95% CI: [100.0%, 100.0%])
* **Real LLM Mode:** 100.0% (95% CI: [100.0%, 100.0%])

### 2. Paired t-tests (Two-Tailed)
* **Simulation vs. Hybrid:** t-statistic = -1.000, p-value = 0.3506
* **Hybrid vs. Real LLM:** t-statistic = nan, p-value = nan

### 3. One-way ANOVA
* **F-statistic:** 1.000, p-value = 0.3847

### 4. Effect Size (Cohen's d)
* **Simulation vs. Hybrid:** d = 0.500
* **Hybrid vs. Real LLM:** d = nan
