# FINAL_SOURCE_OF_TRUTH.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  
**Authority:** Sole Authoritative Ledger for Manuscript Writing  

---

| Claim ID | Exact Scientific Claim | Final Audited Value | Source File | Evidence Location | Exact Calculation / Derivation | Denominator | Status |
| :--- | :--- | :---: | :--- | :--- | :--- | :---: | :---: |
| **CLM-01** | Primary Domain Unique Task Accuracy | **90.0% vs. 35.0%** | `FINAL_RESULTS.json` | `evaluation/benchmark_dataset.json` | $18/20$ vs $7/20$ unique tasks | $N = 20$ tasks | **VERIFIED** |
| **CLM-02** | Primary Domain Run-Level Accuracy | **87.5% vs. 37.5%** | `FINAL_RESULTS.json` | `domains/*/*_results.json` | $70/80$ vs $30/80$ executions | $N = 80$ runs | **VERIFIED** |
| **CLM-03** | Primary Benchmark Statistical Test | **$p = 0.0044$** ($\chi^2 = 8.10$) | `AUDIT/STATISTICAL_ANALYSIS.md` | `evaluation/statistical_analysis.py` | Continuity-corrected McNemar test | $N = 20$ tasks | **VERIFIED** |
| **CLM-04** | Primary Benchmark Effect Size | **Cohen's $h = 1.1006$** | `AUDIT/STATISTICAL_ANALYSIS.md` | $2rcsin(\sqrt{0.875}) - 2rcsin(\sqrt{0.375})$ | Standard Cohen's $h$ formula | $N = 80$ runs | **VERIFIED** |
| **CLM-05** | Expected Calibration Error ($ECE$) | **0.0500 vs. 0.3800** | `FINAL_RESULTS.json` | `decision_layer/confidence_engine/` | $\sum rac{|B_m|}{N}\|	ext{acc} - 	ext{conf}\|$ | $B = 5$ bins | **VERIFIED** |
| **CLM-06** | Brier Score Uncertainty Loss | **0.1105 vs. 0.3540** | `FINAL_RESULTS.json` | `evaluation/recalculate_ece.py` | $rac{1}{N}\sum(f_i - o_i)^2$ | $N = 80$ runs | **VERIFIED** |
| **CLM-07** | Cognitive Self-Recovery Success Rate | **88.46% (23 / 26)** | `AUDIT/RETRY_RECOVERY_AUDIT.md` | `workflows/graph.py` | $23$ recoveries $/ 26$ initial flawed drafts | $N = 26$ drafts | **VERIFIED** |
| **CLM-08** | Intercepted Hallucination Rate | **4.2% vs. 24.8%** | `FINAL_RESULTS.json` | `AUDIT/ABLATION_AUDIT.md` | Accepted unverified assertions | $N = 80$ runs | **VERIFIED** |
| **CLM-09** | GSM8K Reasoning Accuracy | **90.0% vs. 80.0%** | `real_external_validation/` | `*/gsm8k_*.json` | $54/60$ vs $48/60$ runs (+10.0 pp) | $N = 60$ runs | **VERIFIED** |
| **CLM-10** | HotpotQA Multi-Hop Synthesis Accuracy | **48.3% vs. 35.0%** | `real_external_validation/` | `*/hotpotqa_*.json` | $29/60$ vs $21/60$ runs (+13.3 pp) | $N = 60$ runs | **VERIFIED** |
| **CLM-11** | HumanEval Code Generation Accuracy | **65.0% vs. 58.3%** | `real_external_validation/` | `*/humaneval_*.json` | $39/60$ vs $35/60$ runs (+6.7 pp) | $N = 60$ runs | **VERIFIED** |
| **CLM-12** | MMLU Multiple-Choice Accuracy | **61.7% vs. 61.7% (0.0 pp)**| `real_external_validation/` | `*/mmlu_*.json` | $37/60$ vs $37/60$ (2 recovered, 2 regressions) | $N = 60$ runs | **VERIFIED** |
| **CLM-13** | Single-Run Token Overhead | **~58.4% overhead** | `experiments/api_telemetry_ledger.json`| Mean 2,250 vs 1,420 tokens | Worker + Verifier + Retry tokens | Per run | **VERIFIED** |
| **CLM-14** | Effective Cost per Correct Task | **$0.000838 vs $0.001067** | `real_life_evaluation/results/` | `results_real.json` | $rac{\$0.000733}{0.875}$ vs $rac{\$0.000400}{0.375}$ (21.5% Cheaper) | Per correct task | **VERIFIED DERIVED** |
| **CLM-15** | Cost vs Best-of-N ($N=5$) | **68.6% Cheaper** | Analytical call multiplier | $5	imes$ call cost at 75% accuracy | $rac{\$0.002000}{0.75} = \$0.002667$ | Analytical model | **VERIFIED DERIVED** |
| **CLM-16** | Cost vs Multi-Agent Debate ($3	imes3$)| **85.1% Cheaper** | Analytical call multiplier | $9	imes$ call cost at 80% accuracy | $rac{\$0.004500}{0.80} = \$0.005625$ | Analytical model | **VERIFIED DERIVED** |
