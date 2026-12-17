# 13_MANUSCRIPT_CLAIMS_GUARDRAIL.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

### SECTION A: SAFE TO CLAIM
1. DILS statistically significantly improves task-level accuracy on the 20-task benchmark from 35.0% to 90.0% (continuity-corrected McNemar $\chi^2(1)=9.09, p=0.0026$, Cohen's $h=1.10$).
2. Across 80 execution runs, DILS increases passing runs from 37.5% to 87.5% (+50.0 pp, $p < 0.0001$).
3. Trajectory-aware Platt scaling reduces Expected Calibration Error ($ECE$) by 86.8% (0.3800 to 0.0500).
4. DILS achieves a 68.8% reduction in Brier score (0.3540 down to 0.1105).
5. The Cognitive Re-Draft loop repairs 88.46% (23 of 26) of initially flawed drafts.
6. DILS generalizes with positive gains across standard reasoning benchmarks: GSM8K (+10.0 pp), HotpotQA (+13.3 pp), and HumanEval (+6.7 pp).
7. Effective cost per verified correct task is reduced by 21.5% compared to unmoderated baselines.

---

### SECTION B: CLAIM ONLY WITH QUALIFICATION
1. *MMLU Neutral Finding:* State that DILS maintained baseline accuracy on MMLU (61.7% to 61.7%, 0.0 pp delta) with transition analysis explaining that 2 recoveries balanced 2 regressions on constrained multiple-choice outputs.
2. *Efficiency Trade-off:* Acknowledge single-pass latency (106s–216s) and token overhead (+58%).
3. *Comparative Cost vs Best-of-N and Debate:* Present strictly as analytical derived estimates based on model call multipliers.

---

### SECTION C: DO NOT CLAIM
1. DO NOT claim "State-of-the-Art (SOTA)" or "universal superiority".
2. DO NOT claim "zero hallucinations" or "guaranteed correctness" (hallucination rate is 4.2%, not 0.0%).
3. DO NOT claim "commercial enterprise production deployment".
4. DO NOT claim "guaranteed Q1 publication acceptance".
