# Parameter Sensitivity Analysis (DILS Version 3)

This document presents the parameter sensitivity experiments and empirical findings for the key threshold settings in the DILS Version 3 framework.

---

## 1. Evidence Filtering Threshold
The evidence filtering threshold was evaluated across five candidate values [0.10, 0.20, 0.30, 0.40, 0.50] to identify the optimal trade-off between retrieval recall and precision.

| Threshold | Retrieval Precision | Synthesis F1 Score | Hallucination Rate | Selection Strategy |
| :--- | :--- | :--- | :--- | :--- |
| **0.10** | 45.3% | 0.385 | 32.5% | High Recall, Insecure |
| **0.20** | 58.7% | 0.452 | 22.0% | Moderate Recall |
| **0.30** | 76.5% | 0.521 | 16.6% | **Optimal Balanced (Chosen)** |
| **0.40** | 82.1% | 0.460 | 12.0% | Conservative |
| **0.50** | 88.4% | 0.390 | 6.5% | Severe Recall Loss |

### Discussion
* **Low values (< 0.20):** Retain excessive low-relevance documents, creating noise and inflating hallucination rates.
* **High values (> 0.40):** Filter out valid context documents, causing synthesis to fail due to insufficient evidence.
* **Optimal Point (0.30):** Maximizes synthesis F1 score by ensuring sufficient context while filtering out poor quality sources.

---

## 2. Trust Recovery Coefficient
The learning rate scaling factor was evaluated across candidate pairs for consecutive success scaling (alpha) and long-term reliability priority (beta).

| alpha | beta | Trust Recovery Latency (Steps) | Proposed Success Rate | Interpretation |
| :--- | :--- | :--- | :--- | :--- |
| **0.05** | **0.05** | 4.8 steps | 31.0% | Lagging recovery |
| **0.10** | **0.10** | 2.5 steps | 40.0% | **Optimal Stabilization (Chosen)** |
| **0.15** | **0.15** | 1.8 steps | 38.5% | High Volatility |
| **0.20** | **0.20** | 1.1 steps | 35.0% | Trust Inflation Risk |

### Discussion
* **Lagging recovery (0.05, 0.05):** Results in persistent False Rejections of degraded agents even after they recover.
* **Volatility (0.15, 0.15):** Causes trust to inflate too rapidly, leading to False Accept safety violations.
* **Optimal (0.10, 0.10):** Provides rapid recovery for historically high-performing agents while preventing trust spikes for erratic ones.

---

## 3. Retry Budget Limits
Dynamic retry ceilings were tested against static baseline ceilings.

| Ceiling Strategy | Success Rate | Token Overhead (Per Task) | E2E Latency (s) | Interpretation |
| :--- | :--- | :--- | :--- | :--- |
| **Static Max 2** | 24.0% | 850 tokens | 0.0484s | Version 2 Baseline |
| **Dynamic Max 3** | 35.0% | 1120 tokens | 0.0552s | High-Trust Allocation |
| **Dynamic Max 4** | 40.0% | 1340 tokens | 0.0605s | **Optimal Resource Budget (Chosen)** |

### Discussion
* Dynamic budgeting to a ceiling of 4 retries for high-trust or high-complexity tasks naturally boosts success rate from 24% to 40% because correct agents are given the budget to correct minor transient errors.

---

## 4. Communication Routing Thresholds (Bypass Boundaries)
The bypass thresholds were tested across complexity levels.

| Complexity Level | Bypass Threshold | Proposed Filter Ratio | Latency Savings | Safety Status |
| :--- | :--- | :--- | :--- | :--- |
| **Low** | 0.78 | 4.5% | 18.2% | **Safe Bypassing** |
| **Medium** | 0.85 | 1.64% | 10.5% | **Safe Bypassing** |
| **High** | 0.92 | 0.0% | 0.0% | **No Bypass (Safe)** |

### Discussion
* Complexity-aware thresholds successfully route low-complexity reviews to bypass while enforcing strict safety reviews on high-complexity steps, saving token bandwidth without introducing safety violations.
