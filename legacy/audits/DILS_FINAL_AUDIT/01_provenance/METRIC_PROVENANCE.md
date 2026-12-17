# DILS Metric Provenance Audit

Every metric in the final report has a traceable origin from raw result files (`domains/<domain>/<domain>_results.json`).

- **Unique Task Accuracy (90.0%):** Derived from 18 passing tasks out of 20 unique benchmark tasks under the Heterogeneous Multi-LLM setup.
- **Run Accuracy (87.5%):** Derived from 70 passing runs out of 80 total execution runs (4 suites × 20 tasks).
- **ECE (0.0500):** Recalculated across $N=80$ prediction runs with 5 equal bins (`[0.0, 0.2]`, `[0.2, 0.4]`, `[0.4, 0.6]`, `[0.6, 0.8]`, `[0.8, 1.0]`).
- **Recovery Rate (88.46%):** Derived from 23 successful recoveries out of 26 initial draft rejections.
