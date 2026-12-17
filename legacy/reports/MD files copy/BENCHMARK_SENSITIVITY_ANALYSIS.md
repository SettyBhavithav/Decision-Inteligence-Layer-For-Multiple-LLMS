# DILS Version 4: Benchmark Sensitivity Analysis

This report evaluates how changes in different subsystems propagate to final benchmark metrics.

---

## 1. Sensitivity Analysis Matrix

| Subsystem | Target Metric | Sensitivity Level | Execution Evidence & Justification |
| :--- | :--- | :---: | :--- |
| **Trust Engine** | Success Rate | **Low** | Modifying `eta_success` or recovery formulas changes the rate at which agent trust returns to baseline. This alters the frequency of task verification retry loops, but because agent success rates are fixed in the simulation, it does not improve underlying agent correctness. |
| **Confidence Engine** | ECE | **High** | Turning off calibration (`use_calibration=False`) causes ECE to spike from 14.4% to 18.7%–20.2% (Baseline B vs. Proposed). This shows high metric sensitivity to calibration algorithms. |
| **Retry Engine** | Latency / Success | **High** | Introducing retry learning in Stage 3 boosts success rates on subsequent attempts, reducing execution time by shortening long retry loops. |
| **Research Agent** | Success / F1 | **None** | Any optimizations in the Research Agent are completely bypassed under simulation mode (`use_simulation=True`), registering a 0.0% sensitivity. |
| **Communication Manager** | Filter Ratio | **High** | Turning off communication bypasses (`bypass_comm=False`) changes the `filter_ratio` from 6.5% down to 0.0% (Baseline A/B vs. Proposed), indicating perfect sensitivity. |
| **Failure Attribution (FAE)** | Attribution Accuracy | **High** | Turning FAE off (`use_fae=False` in Baseline C) drops Top-1 Attribution Accuracy to 0% when using baseline heuristics. |

---

## 2. Conclusion
The current benchmark is **highly sensitive** to orchestrator routing and confidence calibration, but **completely blind** to reasoning and retrieval quality improvements in individual agents.
