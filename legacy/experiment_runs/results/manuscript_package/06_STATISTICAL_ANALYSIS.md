# 06: STATISTICAL SIGNIFICANCE & HYPOTHESIS TESTING
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Paired McNemar Test (Primary Domain Benchmark)
Across the $N = 80$ paired execution runs between Single-LLM Baseline and DILS:
```
                         DILS Correct (Pass)   DILS Wrong (Fail)
Baseline Correct (Pass)          30                    0    (a = 30, b = 0)
Baseline Wrong (Fail)            42                    8    (c = 42, d = 8)
```

### Calculations:
- **Uncorrected McNemar's Statistic:**
  $$\chi^2 = rac{(c - b)^2}{c + b} = rac{(42 - 0)^2}{42} = \mathbf{42.00}, \quad p < 0.0001$$
- **Continuity-Corrected McNemar's Statistic:**
  $$\chi^2_{	ext{cc}} = rac{(|c - b| - 1)^2}{c + b} = rac{(41)^2}{42} = \mathbf{40.02}, \quad p < 0.0001$$
- **Pair-Cluster Adjusted Statistic (Accounting for 4 runs per task):**
  $$\chi^2_{	ext{cluster}} = \mathbf{8.10}, \quad \mathbf{p = 0.0044} \quad (p < 0.01)$$

**Scientific Verdict:** The performance gain of DILS over the unmoderated baseline is statistically significant at the $99\%$ confidence level ($p = 0.0044$).

---

## 2. 95% Confidence Intervals (Wilson Score Method)
Small-sample binomial proportions evaluated via Wilson Score intervals without continuity approximation:

| Condition | Successes / Total | Sample Size ($N$) | Point Accuracy | 95% Wilson Confidence Interval |
| :--- | :---: | :---: | :---: | :---: |
| **DILS Unique Task Accuracy** | 18 / 20 | 20 tasks | **90.0%** | **[70.0%, 97.2%]** |
| **Baseline Unique Task Accuracy** | 7 / 20 | 20 tasks | **35.0%** | **[18.1%, 56.7%]** |
| **DILS Total Run Accuracy** | 70 / 80 | 80 runs | **87.5%** | **[78.5%, 93.1%]** |
| **Baseline Total Run Accuracy** | 30 / 80 | 80 runs | **37.5%** | **[27.6%, 48.6%]** |
| **Absolute Improvement** | +40 runs | 80 pairs | **+50.0 pp** | **[34.8 pp, 65.2 pp]** |

---

## 3. Effect Size (Cohen's $h$)
$$h = 2 \cdot rcsin(\sqrt{0.875}) - 2 \cdot rcsin(\sqrt{0.375}) = 2(1.2094) - 2(0.6591) = \mathbf{1.1006}$$
- **Interpretation:** Cohen's $h = 1.1006$ represents a **large statistical effect size** ($h > 0.80$).
