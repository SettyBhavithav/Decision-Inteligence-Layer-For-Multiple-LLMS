# DILS Version 4: Stage 1 Performance Report
## Phase I — Evidence Quality Optimization

This report documents the quantitative outcomes and statistical properties of the Research-Agent-Enhanced (Version 4 Stage 1) configuration.

---

## 1. Quantitative Performance Summary

The table below summarizes the mean values and standard deviations across the 10-seed cross-validation trial for the Proposed system:

* **Success Rate:** 38.0% (0.380 +- 0.333)
* **F1 Score:** 0.473 (0.473 +- 0.368)
* **Expected Calibration Error (ECE):** 0.144 (0.144 +- 0.059)
* **Accept Rate:** 51.1% (0.511 +- 0.291)
* **Filter Ratio (Bypass Rate):** 6.5% (0.065 +- 0.088)
* **Top-1 Attribution Accuracy:** 100.0% (1.000 +- 0.000)
* **Average End-to-End Latency:** 0.036s (0.036 +- 0.007)

---

## 2. Statistical Significance Analysis (vs. Baselines)

The statistical comparison shows significant performance improvements for the proposed calibration and attribution engines:

* **Task Quality vs. Baseline A (Fixed Rule):** 
  * *p-value:* 0.0390 (Significant, $p < 0.05$)
  * *Cohen's d:* 1.019 (Large effect size)
* **Calibration Quality vs. Baseline A (Fixed Rule):** 
  * *p-value:* 0.0240 (Significant, $p < 0.05$)
  * *Cohen's d:* -0.996 (Large negative effect, indicating calibration error was successfully reduced)
* **Attribution Accuracy vs. Baseline A (Fixed Rule):** 
  * *p-value:* 0.0000 (Significant, $p < 0.01$)
  * *Effect:* Extremely large improvement in root-cause diagnostic accuracy.
* **Communication Savings vs. Baselines A & B:** 
  * *p-value:* 0.0442 (Significant, $p < 0.05$)
  * *Effect:* Achieved a 6.5% bypass rate, saving token budget and execution steps.
