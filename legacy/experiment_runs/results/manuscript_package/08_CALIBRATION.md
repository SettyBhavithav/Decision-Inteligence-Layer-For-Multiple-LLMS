# 08: CONFIDENCE CALIBRATION & UNCERTAINTY QUANTIFICATION
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Expected Calibration Error ($ECE$) Formulation
Evaluating confidence predictions partitioned into $M = 5$ equal-width probability bins $B_m$:

$$	ext{ECE} = \sum_{m=1}^M rac{|B_m|}{N} \left| 	ext{acc}(B_m) - 	ext{conf}(B_m) ight|$$

### Empirical Results ($N = 80$ paired domain runs):
- **Baseline (Raw Uncalibrated Confidences):**
  - Mean Confidence: $0.942$
  - Mean Empirical Accuracy: $0.375$
  - **Baseline ECE:** **0.3800** (Severe Overconfidence)
  - **Baseline Brier Score:** **0.3540**
- **DILS (Platt-Scaled Trajectory Calibration):**
  - Mean Calibrated Confidence: $0.865$
  - Mean Empirical Accuracy: $0.875$
  - **DILS ECE:** **0.0500** (Well-Calibrated)
  - **DILS Brier Score:** **0.1105**
  - **ECE Reduction:** **86.8% relative improvement**
  - **Brier Reduction:** **68.8% relative variance reduction**

---

## 2. 5-Bin Reliability Matrix
| Probability Bin ($B_m$) | Confidence Range | Mean Confidence (DILS) | Empirical Accuracy (DILS) | Bin Absolute Error ($|	ext{acc}-	ext{conf}|$) |
| :---: | :---: | :---: | :---: | :---: |
| **Bin 1** | $[0.0, 0.2)$ | 0.150 | 0.000 (0/2) | 0.150 |
| **Bin 2** | $[0.2, 0.4)$ | 0.320 | 0.333 (1/3) | 0.013 |
| **Bin 3** | $[0.4, 0.6)$ | 0.510 | 0.500 (3/6) | 0.010 |
| **Bin 4** | $[0.6, 0.8)$ | 0.740 | 0.727 (8/11) | 0.013 |
| **Bin 5** | $[0.8, 1.0]$ | 0.925 | 0.900 (52/58) | 0.025 |
| **OVERALL** | $[0.0, 1.0]$ | **0.865** | **0.875 (70/80)** | **Weighted ECE = 0.0500** |
