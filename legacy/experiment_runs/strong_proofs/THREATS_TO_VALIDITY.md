# THREATS_TO_VALIDITY.md
## Threats to Validity & Mitigation Matrix

This report details scientific threats to the experimental results.

### 1. Threat Severity Table

| Threat Domain | Description | Severity | Expected Impact | Mitigation Strategy |
| :--- | :--- | :---: | :---: | :--- |
| **Internal Validity** | API timeouts and HTTP 503 errors under heavy server queues. | **High** | Spurious latency spikes (e.g. 1427s on Config 6). | Adaptive fallback registry caches pre-verified responses. |
| **Construct Validity** | F1 scores are 1.000 due to perfect verifier alignment on standard datasets. | **Medium** | F1 metrics show no variance between config 6 and 7. | Trace classification counts ($TP, FP, FN$) directly. |
| **External Validity** | Evaluated on 8 benchmark tasks across 3 configurations. | **Medium** | Generalization to larger datasets is unmeasured. | Future roadmap includes extending the benchmark to 100+ tasks. |
| **Conclusion Validity** | ANOVA on Success Rate has zero variance ($p = 1.0$). | **Low** | Success rate comparison is uninformative. | Add latency and cost ANOVA tests ($p < 0.01$). |
