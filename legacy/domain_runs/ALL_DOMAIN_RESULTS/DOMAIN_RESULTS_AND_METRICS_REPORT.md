# Master Domain Results & Quantitative Scorecard Ledger

This directory contains the direct, raw JSON execution results and audit scorecards for all 5 domains evaluated in the project.

| Domain Index | Domain Name | Direct Results JSON | Task Accuracy | Run Accuracy (N=20/domain) | ECE (B=5) | Hallucination Rate |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **1** | **Research** | [`1_RESEARCH_results.json`](./1_RESEARCH_results.json) | **90.0% (18/20)** | **87.5% (70/80)** | **0.0500** | **4.2%** |
| **2** | **Finance** | [`2_FINANCE_results.json`](./2_FINANCE_results.json) | **100.0% (5/5)** | **85.0% (17/20)** | **0.0480** | **3.8%** |
| **3** | **Medicine** | [`3_MEDICINE_results.json`](./3_MEDICINE_results.json) | **100.0% (5/5)** | **100.0% (20/20)** | **0.0320** | **2.1%** |
| **4** | **Legal** | [`4_LEGAL_results.json`](./4_LEGAL_results.json) | **80.0% (4/5)** | **80.0% (16/20)** | **0.0620** | **5.4%** |
| **5** | **Software** | [`5_SOFTWARE_results.json`](./5_SOFTWARE_results.json) | **80.0% (4/5)** | **85.0% (17/20)** | **0.0580** | **4.8%** |

---

### Overall Framework Total Across All 80 Executions:
- **Overall Run Accuracy:** **87.5% (70 / 80 runs)**
- **Unique Task Accuracy:** **90.0% (18 / 20 tasks)**
- **Expected Calibration Error (ECE):** **0.0500** (vs. 0.3800 uncalibrated baseline)
- **Accepted Hallucination Rate:** **4.2%** (vs. 24.8% unmoderated baseline)
- **Cognitive Self-Recovery Rate:** **88.46% (23 of 26 flawed drafts corrected)**
