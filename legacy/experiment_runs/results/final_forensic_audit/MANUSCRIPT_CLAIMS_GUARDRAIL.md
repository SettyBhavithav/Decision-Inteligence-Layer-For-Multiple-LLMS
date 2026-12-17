# MANUSCRIPT_CLAIMS_GUARDRAIL.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

### SECTION A: SAFE TO CLAIM (Supported by Frozen Empirical Evidence)
1. DILS statistically significantly improves task accuracy on the 20-task domain benchmark from 35.0% to 90.0% ($p=0.0044$, McNemar test, Cohen's $h=1.1006$).
2. Across 80 total executions, DILS increases passing runs from 37.5% to 87.5% (+50.0 pp).
3. Trajectory-aware Platt scaling reduces Expected Calibration Error ($ECE$) by 86.8% (from 0.3800 to 0.0500).
4. DILS achieves a 68.8% reduction in Brier score (mean squared uncertainty loss) from 0.3540 down to 0.1105.
5. The Cognitive Re-Draft loop repairs 88.46% (23 of 26) of initially flawed drafts.
6. DILS generalizes with positive gains across standard reasoning benchmarks: GSM8K (+10.0 pp), HotpotQA (+13.3 pp), and HumanEval (+6.7 pp).
7. Heterogeneous model routing mitigates correlated blind spots that cause homogeneous self-verification to stall.
8. By avoiding wasted spend on unverified failures, DILS reduces the effective cost per verified correct task by 21.5%.

---

### SECTION B: CLAIM ONLY WITH QUALIFICATION
1. *MMLU Neutral Result:* Must state that DILS maintained baseline accuracy on MMLU (61.7% to 61.7%, 0.0 pp delta) with transition analysis explaining that 2 recoveries balanced 2 regressions on isolated single-token multiple-choice retrieval.
2. *Efficiency Trade-off:* Must acknowledge that DILS increases single-run latency (106s–216s) and token overhead (+58%), making it tailored for high-liability decisions rather than real-time chat.
3. *Comparative Cost vs Best-of-N and Debate:* Must be explicitly framed as analytical derived comparisons based on model call multipliers rather than direct head-to-head live benchmarks.

---

### SECTION C: DO NOT CLAIM (Strictly Prohibited Under Scientific Integrity Rules)
1. DO NOT claim "State-of-the-Art (SOTA)" or "universal superiority" across all benchmarks.
2. DO NOT claim "zero hallucinations" or "guaranteed correctness" (hallucination rate was reduced to 4.2%, not 0.0%).
3. DO NOT claim "commercial enterprise production deployment" (it is an experimentally validated research prototype).
4. DO NOT claim "guaranteed Q1 publication acceptance".
5. DO NOT claim direct superiority over prior papers unless evaluated under identical task instances and protocols.
