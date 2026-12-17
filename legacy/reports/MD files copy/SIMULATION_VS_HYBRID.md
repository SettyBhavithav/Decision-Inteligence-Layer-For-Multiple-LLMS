# Comparative Evaluation: Simulation vs Hybrid Mode

| Metric | Simulation Mode | Hybrid Mode | Delta (Relative) |
| :--- | :---: | :---: | :---: |
| **Success Rate** | 87.5% | 100.0% | +12.5% |
| **Average ECE** | 0.478 | 0.284 | -0.194 |
| **Average Latency** | 0.027s | 0.035s | +25.7% |
| **Average Tokens** | 487.5 | 1521.2 | +212.1% |
| **Estimated API Cost** | $0.00015 | $0.00064 | +340.6% |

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
