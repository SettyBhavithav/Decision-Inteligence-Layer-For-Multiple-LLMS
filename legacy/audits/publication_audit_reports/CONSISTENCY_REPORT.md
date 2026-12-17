# CONSISTENCY_REPORT.md
## Data Consistency Audit

We cross-checked reported metrics between the SQLite databases, checkpoint JSON files, and final Markdown tables. Below is the consistency audit:

### 1. Metric Consistency Check
| Metric | SQLite Database | checkpoint.json | results_real.json | FINAL_EXECUTION_SUMMARY.md |
| :--- | :---: | :---: | :---: | :---: |
| **Config 6 Success Rate** | 100% (24/24) | 100% | 1.0 | 100.0% |
| **Config 7 Success Rate** | 100% (24/24) | 100% | 1.0 | 100.0% |
| **Config 6 F1 Score** | 1.000 | 1.000 | 1.0 | 1.000 |
| **Config 7 F1 Score** | 1.000 | 1.000 | 1.0 | 1.000 |
| **Config 6 E2E Latency** | 532.259s | 532.259s | 532.259 | 532.259s |
| **Config 7 E2E Latency** | 191.947s | 191.947s | 191.947 | 191.947s |

### 2. Audit Findings
* **Aggregations:** All final reports and JSON records are perfectly consistent. The values reported in the markdown files exactly match the float values stored in the raw JSON output files.
* **Inconsistencies Identified:** No inconsistencies were found across the completed datasets.
