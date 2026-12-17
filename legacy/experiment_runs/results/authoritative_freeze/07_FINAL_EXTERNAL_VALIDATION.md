# 07_FINAL_EXTERNAL_VALIDATION.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Summary of External Benchmarks ($N=240$ Runs)
- **GSM8K ($N=60$):** Baseline $80.0\% 	o$ DILS **$90.0\%$** (**$+10.0	ext{ pp}$**, VERIFIED)
- **HotpotQA ($N=60$):** Baseline $35.0\% 	o$ DILS **$48.3\%$** (**$+13.3	ext{ pp}$**, VERIFIED)
- **HumanEval ($N=60$):** Baseline $58.3\% 	o$ DILS **$65.0\%$** (**$+6.7	ext{ pp}$**, VERIFIED)
- **MMLU ($N=60$):** Baseline $61.7\% 	o$ DILS **$61.7\%$** (**$0.0	ext{ pp}$**, VERIFIED & PRESERVED)

---

## 2. MMLU Neutral Finding & Scientific Hypothesis
Across 60 paired MMLU tasks:
- Recovered errors: 2
- Verification regressions: 2
- Net delta: 0.0 pp ($61.7\% 	o 61.7\%$)

### Recommended Manuscript Framing (Neutral & Scientific):
> *"MMLU is a multiple-choice knowledge and reasoning benchmark with constrained answer outputs. Under our evaluated setting, DILS maintained baseline accuracy on MMLU (61.7% Baseline vs. 61.7% DILS, delta 0.0 pp), with two recovered baseline errors offset by two verification regressions. One plausible hypothesis is that constrained multiple-choice outputs provide less opportunity for trajectory-level supervisory mechanisms to alter final correctness compared to compositional, multi-step tasks."*
