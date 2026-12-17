# 15: CLAIMS GUARDRAIL FOR MANUSCRIPT WRITING
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

### LIST A: SAFE TO CLAIM (Directly Supported by Frozen Evidence)
1. DILS statistically significantly improves task accuracy on the primary domain benchmark from 35.0% to 90.0% ($p=0.0044$, McNemar paired test, Cohen's $h=1.1006$).
2. Across 80 total executions, DILS increases passing runs from 37.5% to 87.5% (+50.0 pp).
3. Trajectory-aware Platt scaling reduces Expected Calibration Error ($ECE$) by 86.8% (from 0.3800 to 0.0500).
4. The Cognitive Re-Draft loop successfully recovers 88.46% (23 of 26) of initially flawed drafts.
5. DILS demonstrates positive generalization across standard reasoning benchmarks: GSM8K (+10.0 pp), HotpotQA (+13.3 pp), and HumanEval (+6.7 pp).
6. Heterogeneous model routing outperforms homogeneous verifiers on tasks prone to correlated blind spots.
7. Under audited pricing, DILS reduces the effective cost per verified correct task by 21.5% compared to unmoderated baselines.

---

### LIST B: CLAIM WITH QUALIFICATION (Context Required)
1. *MMLU Performance:* Must be reported as neutral (61.7% Baseline vs. 61.7% DILS, 0.0 pp delta) with transition analysis explaining that DILS recovered 2 errors and suffered 2 regressions.
2. *Token Efficiency:* Must acknowledge that DILS increases single-run token overhead by ~58%, but achieves net economic savings due to higher task success rates.
3. *Latency:* Must state that end-to-end latency is higher (106s - 216s) due to iterative cross-verification.

---

### LIST C: DO NOT CLAIM (Strictly Prohibited Under Scientific Integrity Rules)
1. DO NOT claim "universal superiority" or "state of the art (SOTA)" across all AI benchmarks.
2. DO NOT claim "zero hallucinations" or "guaranteed correctness" (hallucination rate was reduced to 4.2%, not 0.0%).
3. DO NOT claim "commercial enterprise production deployment" (it is an experimentally validated research prototype).
4. DO NOT claim "guaranteed Q1 publication acceptance".
5. DO NOT claim direct superiority over prior papers unless evaluated on identical task instances and protocols.
