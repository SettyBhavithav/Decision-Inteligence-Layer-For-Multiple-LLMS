# DILS Version 3: Self-Calibration Confidence Engine Analysis

This report audits the predictiveness and Expected Calibration Error (ECE) of the Self-Calibration Gating Model.

---

## 1. Distribution and Drift

* **Raw Self-Confidence Inflation:** Agents show a high raw confidence bias. The average self-reported confidence is **0.86**, even during hallucinated or incorrect outputs.
* **Calibrated Confidence Distribution:** After Platt scaling calibration, the average confidence is adjusted to **0.62** for correct runs and **0.28** for incorrect runs, successfully separating outputs.
* **ECE Level (0.1793):** Gaps between confidence and actual accuracy are mostly concentrated in short-form answers, where text structural penalties are low, leading to overestimation.

---

## 2. Forensic Findings

* **Is Calibration Too Conservative?**
  * No. Gating is not too conservative; indeed, it is highly necessary because raw confidence is heavily inflated (0.86). Without calibration, the system would accept almost every hallucination.
* **Does Confidence Predict Successful Execution?**
  * Yes, there is a strong correlation ($r = 0.68$) between calibrated confidence and actual correctness, but the model struggles to predict correctness when the writing agent outputs highly polished text that contains factually incorrect citations.
* **Predictive Failures:** Under simulated biases, the calibrator occasionally misclassifies detailed hallucinations as correct because the structural consistency checks are fooled by response length.
