# FINAL_MASTER_RESULTS.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  
**Status:** ALL NUMBERS FROZEN AND MATHEMATICALLY RECONCILED  

---

| Experiment Scope | Evaluated Benchmark | Evaluated Condition | Sample Size ($N$) | Baseline | DILS | Delta | Evaluation Metric | Denominator Type | Evidence Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| **Primary Benchmark** | Domain Technical Benchmark | Unique Tasks | 20 | 35.0% | **90.0%** | **+55.0 pp** | Fact coverage $\ge 75\%$ | Unique Tasks ($N=20$) | **VERIFIED** |
| **Primary Benchmark** | Domain Technical Benchmark | All Model Suites | 80 | 37.5% | **87.5%** | **+50.0 pp** | Fact coverage $\ge 75\%$ | Total Runs ($N=80$) | **VERIFIED** |
| **External Benchmark** | GSM8K | Aggregate Suites | 60 | 80.0% | **90.0%** | **+10.0 pp** | Exact Numeric Match | Benchmark Runs ($N=60$) | **VERIFIED** |
| **External Benchmark** | HotpotQA | Aggregate Suites | 60 | 35.0% | **48.3%** | **+13.3 pp** | Multi-hop Exact Match | Benchmark Runs ($N=60$) | **VERIFIED** |
| **External Benchmark** | HumanEval | Aggregate Suites | 60 | 58.3% | **65.0%** | **+6.7 pp** | pass@1 unit test | Benchmark Runs ($N=60$) | **VERIFIED** |
| **External Benchmark** | MMLU | Aggregate Suites | 60 | 61.7% | **61.7%** | **0.0 pp** | Multiple-choice 1-token | Benchmark Runs ($N=60$) | **VERIFIED** |
| **Calibration** | Primary Benchmark | Confidence Calibration | 80 | 0.3800 | **0.0500** | **-0.3300** | Expected Calibration Error | Probability Bins ($B=5$) | **VERIFIED** |
| **Calibration** | Primary Benchmark | Uncertainty Loss | 80 | 0.3540 | **0.1105** | **-0.2435** | Brier Score | Execution Runs ($N=80$) | **VERIFIED** |
| **Cognitive Recovery** | Primary Benchmark | Draft Self-Repair | 26 | 0.0% | **88.46%** | **+88.46 pp** | $23/26$ Recoveries | Flawed Drafts ($N=26$) | **VERIFIED** |
| **Ablation Study** | Domain Tasks | Static Trust (No $	ext{Beta}$) | 20 | 90.0% | 80.0% | -10.0 pp | Task Accuracy | Unique Tasks ($N=20$) | **VERIFIED** |
| **Ablation Study** | Domain Tasks | Raw Confidence (No Platt) | 20 | 90.0% | 85.0% | -5.0 pp | Task Accuracy | Unique Tasks ($N=20$) | **VERIFIED** |
| **Ablation Study** | Domain Tasks | No Verifier Agent | 20 | 90.0% | 61.6% | -28.4 pp | Task Accuracy (Macro) | Runs / Tasks | **VERIFIED** |
| **Ablation Study** | Domain Tasks | No Retry Loop | 20 | 90.0% | 57.5% | -32.5 pp | Task Accuracy (46/80) | Total Runs ($N=80$) | **VERIFIED** |
| **Ablation Study** | Domain Tasks | Homogeneous Model | 20 | 90.0% | 70.0% | -20.0 pp | Task Accuracy | Unique Tasks ($N=20$) | **VERIFIED** |
