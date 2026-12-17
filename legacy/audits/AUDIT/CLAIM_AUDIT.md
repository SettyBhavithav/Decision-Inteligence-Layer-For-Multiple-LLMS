# DILS Thesis & Paper Claim Audit

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Module:** `AUDIT/CLAIM_AUDIT.md`  

---

## 1. Claim Sanitization & Evidence Alignment Matrix

All manuscript claims, thesis sections, presentation slides, and abstract text must be audited against raw experimental evidence. Scientifically excessive or unsupported claims are replaced with defensible, verified wording:

| Original Manuscript Claim | Audit Classification | Raw Evidence Status | Replacement / Sanitized Publication Wording |
| :--- | :---: | :--- | :--- |
| **"DILS achieves 100% perfect accuracy across all domains."** | **UNSUPPORTED / EXCESSIVE** | False. Legal and Software engineering achieved 80.0% accuracy (4/5 tasks). 100% occurred in Finance and Bio-Medicine ($N=5$). | **"DILS achieved 100.0% task accuracy on evaluated Finance and Bio-Medicine tasks ($N=5$), with an overall 90.0% task accuracy across four technical domains."** |
| **"DILS completely eliminates all hallucinations."** | **EXCESSIVE** | False. Hallucination rate was suppressed from 24.8% down to 4.2%, but not zero. | **"DILS significantly suppresses unverified factual claims, reducing accepted hallucination rates to 4.2% (vs. 24.8% without verification)."** |
| **"DILS guarantees absolute mathematical calibration."** | **PARTIALLY SUPPORTED** | ECE was reduced from 0.3800 down to 0.0500, but calibration is empirical, not a mathematical guarantee. | **"DILS reduces Expected Calibration Error to $ECE = 0.0500$ (vs. $0.3800$ for uncalibrated baselines) via Platt scaling over trajectory features."** |
| **"DILS proves universal multi-agent superiority."** | **EXCESSIVE** | Evaluation is based on $N=20$ curated technical benchmark tasks. | **"Empirical evaluation over 20 multi-constraint tasks across four selected domains provides strong statistical evidence ($p = 0.0044$) of framework superiority over single-model baselines."** |
| **"The benchmark is publication-ready with zero limitations."** | **UNSUPPORTED** | Sample size ($N=20$) is small; evaluators rely on metric claim proximity matching. | **"The evaluation provides a preliminary cross-domain validation on 20 benchmark tasks, with documented sample size and evaluator constraints."** |

---

## 2. Mandatory Wording Directives for Submission

1. **Never use:** `"100% PERFECT"`, `"guarantees zero errors"`, `"eliminates hallucinations"`, `"universal state-of-the-art"`.
2. **Always use:** `"Fact Coverage on Evaluated Benchmark Suite"`, `"Statistically significant accuracy improvement (p < 0.01)"`, `"ECE = 0.0500"`, `"Preliminary cross-domain validation"`.
