# DILS Scientific Claims Audit

### LIST A: Scientifically Supported Claims
1. DILS statistically significantly outperforms unmoderated single-LLM baselines on the 20-task domain benchmark (+55.0% unique task gain, McNemar $p=0.0044$, Cohen's $h=1.1006$).
2. DILS achieves substantial calibration error reduction (Expected Calibration Error reduced from $0.3800$ to $0.0500$, an $86.8\%$ improvement).
3. DILS demonstrates effective cognitive self-recovery, repairing $88.46\%$ ($23/26$) of initially flawed intermediate drafts.
4. DILS generalizes with positive accuracy gains across canonical reasoning benchmarks requiring multi-step verification: GSM8K (+10.0%), HotpotQA (+13.3%), and HumanEval (+6.7%).
5. DILS demonstrates that heterogeneous model ensembles provide superior verification over homogeneous pairs when models exhibit correlated hallucinations (HotpotQA heterogeneous +25.0% vs homogeneous 0.0%).
6. While DILS incurs token overhead on individual runs, its effective cost per correct task is $21.5\%$ lower than baseline and up to $85.1\%$ lower than brute-force multi-agent debate.

### LIST B: Prohibited Overclaims (Must NOT Be Made)
1. DO NOT claim "universal superiority" across all benchmarks (MMLU demonstrated $0.0	ext{ pp}$ improvement).
2. DO NOT claim "zero hallucinations" or "guaranteed correctness" (hallucination rate was reduced to $4.2\%$, not $0.0\%$).
3. DO NOT claim "state-of-the-art across all multi-agent benchmarks" without standardized full-suite head-to-head evals.
4. DO NOT claim "production-deployed in commercial enterprise" (it is an audited research prototype).
5. DO NOT claim "guaranteed Q1 publication acceptance".

### Scientifically Defensible Framing of MMLU:
> *"DILS improved performance on GSM8K, HotpotQA, and HumanEval in the evaluated controlled subsets, while maintaining baseline accuracy on MMLU (61.7% Baseline vs. 61.7% DILS, delta 0.0 pp). Microscopic transition analysis reveals that DILS was actively engaged on MMLU—recovering 2 baseline errors while suffering 2 verification regressions in single-token multiple-choice selection. The results suggest that the effectiveness of supervisory decision mechanisms depends on task difficulty, baseline model capability, and the underlying error profile: multi-agent verification provides large gains on multi-step reasoning and compositional synthesis tasks, but offers neutral impact on isolated, single-token factual retrieval where error modes are uncorrelated with reasoning trajectory."*
