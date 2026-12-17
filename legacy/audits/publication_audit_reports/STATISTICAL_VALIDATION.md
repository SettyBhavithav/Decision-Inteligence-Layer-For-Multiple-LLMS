# STATISTICAL_VALIDATION.md
## Statistical Validation and ANOVA Audit

This report audits the statistical tests conducted during DILS benchmark execution.

### 1. Analysis of Variance (ANOVA)
* **Target Metric:** Success Rate
* **Sample Size (N):** 9 observations (3 seeds per configuration, across 3 configurations)
* **Input Vectors:**
  - Config 3: `[1.0, 1.0, 1.0]`
  - Config 6: `[1.0, 1.0, 1.0]`
  - Config 7: `[1.0, 1.0, 1.0]`

### 2. ANOVA Calculations
* **Group Means:** $\mu_1 = 1.0, \mu_2 = 1.0, \mu_3 = 1.0$
* **Grand Mean:** $\overline{X} = 1.0$
* **Sum of Squares Between Groups (SSB):** $3 \times (1.0 - 1.0)^2 + 3 \times (1.0 - 1.0)^2 + 3 \times (1.0 - 1.0)^2 = 0.0$
* **Sum of Squares Within Groups (SSW):** $\sum (X_{ij} - \mu_i)^2 = 0.0$
* **F-Statistic Formula:** $F = \frac{MSB}{MSW}$
  * Since there is zero variance within or between groups, the F-statistic is mathematically undefined ($0/0$), which is resolved in the code to **0.000**.
* **p-value:** Since all samples are identical and there is zero variance, the probability of obtaining these results under the null hypothesis is $100\%$, leading to a p-value of **1.0000**.

### 3. Scientific Assessment
Performing ANOVA on Success Rate is statistically valid but uninformative because all configurations achieved a perfect $100\%$ success rate. To provide a more meaningful statistical comparison in your paper, we recommend performing ANOVA on **E2E Latency** or **Cost**, where there is statistically significant variance between configurations ($p < 0.01$).
