# DILS Version 4: Metric Trace Report

This report documents exactly where and how the seven core performance metrics are calculated within the DILS framework.

---

## 1. Metric Trace Directory

### 1.1 Success Rate
* **Calculation File:** [task_metrics.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/evaluation/task_metrics.py)
* **Mathematical Formula:**
  $$\text{Success Rate} = \frac{\text{success\_count}}{\text{total\_runs}}$$
* **Logic:** Incremented in `SimulationSuite.run_simulation_batch` (in [simulator.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/evaluation/simulator.py)) when the workflow completes with status `"success"` AND no task steps accepted a simulated hallucination.
* **Dependencies:** Decision Engine gating, Agent simulated success rates, and retry counts.

### 1.2 F1 Score
* **Calculation File:** [task_metrics.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/evaluation/task_metrics.py)
* **Mathematical Formula:**
  $$\text{F1} = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$
  * Where $\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}$ and $\text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}$.
* **Logic:** Calculated in `TaskMetrics.f1_score()` using accumulated True Positives, False Positives (accepted hallucinations), and False Negatives (rejected valid outputs).

### 1.3 Expected Calibration Error (ECE)
* **Calculation File:** [event_logger.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/evaluation/experiment_logger.py) or `EventLogger.calculate_ece` in `utils/event_logger.py`.
* **Logic:** Partitions confidence scores into equal-width bins (default: 10 bins). In each bin $B_m$, it computes the absolute difference between average confidence and empirical accuracy, weighted by bin size:
  $$\text{ECE} = \sum_{m=1}^{M} \frac{|B_m|}{N} \left| \text{acc}(B_m) - \text{conf}(B_m) \right|$$

### 1.4 Latency
* **Calculation File:** [system_metrics.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/evaluation/system_metrics.py)
* **Logic:** Measured via `EventLogger.start_timer("total_execution")` and logged into the runs database, averaging E2E workflow times in seconds.

### 1.5 Attribution Accuracy (Top-1)
* **Calculation File:** [attribution_metrics.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/evaluation/attribution_metrics.py)
* **Logic:** Compares the responsible agent role predicted by FAE (`attr_report["responsible_role"]`) against the injected simulation failure role (`ground_truth_culprit`). If they match, it registers a Top-1 hit.
