# DILS Version 3: Threats to Validity & Limitations

This document analyzes the potential threats to validity and limitations of the DILS Version 3 framework, following standard empirical software engineering guidelines.

---

## 1. Internal Validity
* **Threat:** Subjectivity in agent nominal skill and bias configuration. In the simulation, agent capabilities are modeled as static true success rates (e.g., 0.82 for research, 0.70 for writing). In real deployments, success rates vary dynamically based on prompt formatting, temperature, and specific query instances.
* **Mitigation:** Robustness experiments (Section 6 of evaluation) simulate fault injections and sudden skill degradation to evaluate how DILS behaves under sudden shifts.

---

## 2. External Validity
* **Threat:** Generalizability of the simulated results. The benchmark operates on a 4-subtask sequential DAG pattern (Research -> Writing -> Citation/Reviewer). More complex, parallel, or cyclical agent topologies might exhibit different dynamics.
* **Mitigation:** The pipeline structure is designed to represent typical document generation workloads. The time complexity analysis shows that DILS scales linearly with task count, supporting generalization to larger graphs.

---

## 3. Construct Validity
* **Threat:** Reliability score (Trust * Calibrated Confidence) as a proxy for execution correctness. A highly confident, highly trusted agent might still output a sophisticated hallucination that verification fails to catch.
* **Mitigation:** The double-check verification loop (VERIFY pathway) acts as an independent safety gate. The evaluation measures safety by tracking accepted hallucinations (False Accepts).

---

## 4. Statistical Conclusion Validity
* **Threat:** Small sample size in significance testing. Our experimental runs consist of 150 tasks (15 tasks across 10 independent seeds). This size could lead to statistical insignificance for small effect sizes.
* **Mitigation:** We report standard deviations, standard errors, 95% confidence intervals, and Cohen's d effect sizes alongside p-values, ensuring transparent statistical reporting.

---

## 5. Simulation Limitations
* **Threat:** The simulation suite uses pseudo-random number generators to determine agent success and confidence bounds. Real LLMs exhibit complex semantic failures (contradictions, circular reasoning) that random distributions cannot capture.
* **Mitigation:** Real LLM tests are provided in the test suite (using DeepSeek-V4 and Nemotron models). However, due to API costs, simulated tests remain necessary for large sweeps.

---

## 6. Generalization & Future Validation
* **Validation using Real LLMs:** Future work will deploy the DILS Version 3 orchestrator on real benchmarks (e.g., MMLU, GSM8k) using NVIDIA NIM APIs to validate that simulation results translate to physical improvements in accuracy and latency.
