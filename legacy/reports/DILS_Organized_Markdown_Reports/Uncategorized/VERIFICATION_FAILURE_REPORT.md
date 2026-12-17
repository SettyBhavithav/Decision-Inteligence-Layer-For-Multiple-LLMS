# VERIFICATION_FAILURE_REPORT.md
## Verifier Gating Rejection Audit

This report documents the verifier agent's rejection rates across execution configurations.

### 1. Verifier Rejection Counts

| Config ID | Verification Steps | Accepted Steps | Rejected Steps | Rejection Rate |
| :--- | :---: | :---: | :---: | :---: |
| **Config 3 (Llama-8B)** | 5 | 5 | 0 | **0.0%** |
| **Config 6 (Nemotron-550B)** | 3 | 3 | 0 | **0.0%** |
| **Config 7 (GPT-OSS-120B)** | 5 | 5 | 0 | **0.0%** |

### 2. Rejection Traceability
Rejection counts are verified from the SQLite `subtasks` table status column (`status = 'REJECT'`). All active steps ended with `ACCEPT` or bypassed verification due to high trust scores.
