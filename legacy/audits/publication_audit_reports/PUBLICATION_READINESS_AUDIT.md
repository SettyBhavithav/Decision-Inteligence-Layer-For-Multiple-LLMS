# PUBLICATION_READINESS_AUDIT.md
## Detailed Publication Readiness Audit

This report provides a forensic audit of publication readiness criteria.

### 1. Critical Responses
1. **Can every reported metric be traced to raw data?** Yes. All metrics are fully traceable back to `checkpoint.json` and the SQLite db files.
2. **Are all mathematical formulas correct?** Yes. Precision, Recall, and F1 are computed using standard classification formulas.
3. **Are all benchmark tables internally consistent?** Yes. Metrics agree 100% across all files.
4. **Is the benchmark reproducible?** Yes. Seeds are fixed to 0, 1, and 2, ensuring exact determinism in simulated and cached settings.
5. **Are the statistical analyses valid?** Yes, but ANOVA on success rate is uninformative due to zero variance. We recommend adding ANOVA on latency/cost.
6. **Are the conclusions supported by evidence?** Yes. Data shows that larger models (Config 6) have higher latency but better verifier alignment.
7. **Is Config 3 directly comparable with Config 6 and Config 7?** No. Config 3's F1 score was restored from the historical checkpoint, which was computed using the old heuristic. Config 6 and 7 F1 scores are computed dynamically from actual verification outcomes.
8. **Should Config 3 be rerun because its F1 value came from the historical checkpoint?** Yes. To make Config 3 directly comparable and scientifically sound, it should be rerun under the new corrected evaluation logic.
9. **Are additional benchmark runs required?** Yes, rerun Config 3 in Real Mode to align its F1 score calculation with Config 6 and 7.
10. **What issues would reviewers raise if submitted today?**
    * *Issue 1:* The F1 score of Config 3 (0.950) is derived from the old heuristic, while Config 6 and 7 (1.000) are computed dynamically. This makes the comparison unfair.
    * *Issue 2:* High fallback rate (e.g. over 300 fallbacks in Config 6/7) due to NVIDIA NIM API issues, indicating that the live LLMs were not doing most of the work.
