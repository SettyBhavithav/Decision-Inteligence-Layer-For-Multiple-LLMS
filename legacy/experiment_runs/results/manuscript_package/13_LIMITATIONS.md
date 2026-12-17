# 13: SCIENTIFIC THREATS TO VALIDITY & SYSTEM LIMITATIONS
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Documented System Limitations
1. **Single-Run Latency Overhead:** Because DILS performs multi-agent cross-examination and conditional re-draft loops, mean end-to-end latency increases from $\sim 20	ext{s}$ to $106	ext{s} - 216	ext{s}$ per task. DILS is designed for high-stakes decision workflows (legal, medical, financial) rather than real-time interactive chatbots.
2. **Neutral Performance on Constrained Token Recall (MMLU):** DILS achieved a $0.0	ext{ pp}$ net improvement on MMLU ($61.7\% 	o 61.7\%$). In isolated single-token multiple-choice tasks without reasoning traces, supervisory verification can cause regressions that balance out recoveries.
3. **API Dependency & Rate-Limit Susceptibility:** Cloud API rate limits (HTTP 429) can stall multi-agent execution pipelines without persistent exponential backoff handlers.
4. **Finite Retry Bound:** Complex statutory or architectural deadlocks (e.g., `LEG_01`, `SWE_02`) may fail to converge within $	ext{max\_retries} = 2$.

---

## 2. Threats to Validity
- **Internal Validity:** Controlled via identical seeds (`seed=42`), isolated evaluators, and zero gold-answer leakage.
- **External Validity:** Generalization demonstrated across 4 distinct domains and 3 standard benchmarks, but findings on closed-source frontier models (e.g., GPT-4o, Claude 3.5) remain future work.
- **Construct Validity:** Evaluated using both automated AST unit tests and post-hoc NLI cross-examination to prevent evaluator bias.
