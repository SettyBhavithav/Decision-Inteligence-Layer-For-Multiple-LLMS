# DILS Version 4: Simulation Model Analysis

This document audits the simulation engine (`SimulationSuite` in [simulator.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/evaluation/simulator.py)) to identify where fixed probabilities, random sampling, and hardcoded assumptions dominate the benchmark.

---

## 1. Simulation Dominated Parameters

The evaluation outcomes are heavily governed by the following simulation configurations:

### 1.1 Hardcoded Success Rates (Skills)
* **Configuration:**
  ```python
  skills = {
      "research": 0.82,
      "writing": 0.70,
      "citation": 0.88,
      "reviewer": 0.68,
      "verification": 0.95
  }
  ```
* **Impact:** Every agent execution's success is determined by a random sample against these static probabilities. These numbers act as a ceiling; the framework cannot exceed these success limits unless the retry mechanism rescues them.

### 1.2 Constant Confidence Biases
* **Configuration:**
  ```python
  biases = {
      "research": 0.06,
      "writing": 0.0,
      "citation": -0.05,
      "reviewer": 0.12,
      "verification": 0.0
  }
  ```
* **Impact:** Distorts self-reported agent confidences to test calibration filters. ECE scores are highly dependent on correcting these fixed shifts.

### 1.3 Predetermined Failure Windows (Fault Injection)
* **Configuration:**
  ```python
  degraded_role = random.choice(["research", "writing", "citation", "reviewer", "verification"])
  fail_start = random.randint(2, max(2, num_runs - 5))
  fail_duration = random.randint(2, 4)
  ```
* **Impact:** Automatically forces a specific agent's success rate to fall to 10%–20% for a fixed duration of runs. The FAE attribution accuracy is tested solely against this artificial degradation window.

---

## 2. Quantitative Metric Origins

| Metric | Source of Truth |
| :--- | :--- |
| **Success Rate** | Governed by agent `skills` and retry success probability. |
| **Expected Calibration Error (ECE)** | Derived from `biases` and the calibration adjustments of the Confidence Engine. |
| **Attribution Accuracy** | Determined by the FAE attributing the artificial fault injection. |
| **Token Usage** | Hardcoded token additions per agent step: Prompt = 100, Completion = 50. |
| **Latency** | Simulates small sleep times (e.g., `time.sleep(0.01)`) for degraded agents. |
