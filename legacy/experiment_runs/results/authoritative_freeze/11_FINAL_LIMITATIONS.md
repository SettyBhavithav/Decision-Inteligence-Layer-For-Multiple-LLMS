# 11_FINAL_LIMITATIONS.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Scientifically Documented System Limitations
1. **Single-Run Latency:** Higher end-to-end duration ($106	ext{s} - 216	ext{s}$) due to multi-agent verification and redrafting. DILS is tailored for high-liability decision environments rather than low-latency chat.
2. **Neutral Performance on Constrained Output Retrieval (MMLU):** $0.0	ext{ pp}$ improvement on isolated multiple-choice tasks.
3. **Finite Retry Budget:** Complex statutory deadlocks (`LEG_01`, `SWE_02`) may fail to converge within $	ext{max\_retries} = 2$.
