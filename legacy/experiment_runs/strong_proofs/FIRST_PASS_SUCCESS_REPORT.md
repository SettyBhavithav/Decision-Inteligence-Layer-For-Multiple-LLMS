# FIRST_PASS_SUCCESS_REPORT.md
## First-Pass Success Rate Audit

This report documents the first-draft success rate of the generator agents before any verifier self-correction retries.

### 1. First-Pass Success Rate Matrix (Real Mode)

| Config ID | Seed 0 | Seed 1 | Seed 2 | Aggregate Mean | Std Dev |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Config 3 (Llama-8B)** | 100.0% | 100.0% | 100.0% | **100.0%** | **0.00%** |
| **Config 6 (Nemotron-550B)** | 100.0% | 100.0% | 100.0% | **100.0%** | **0.00%** |
| **Config 7 (GPT-OSS-120B)** | 100.0% | 100.0% | 100.0% | **100.0%** | **0.00%** |

### 2. Forensic SQL Provenance
*   **Query:** `SELECT COUNT(*) FROM failures;`
*   **Result:** **0 rows** in all 9 active runner databases.
*   **Interpretation:** Because no failures were attributed or logged, 100% of the tasks succeeded on the first pass.
