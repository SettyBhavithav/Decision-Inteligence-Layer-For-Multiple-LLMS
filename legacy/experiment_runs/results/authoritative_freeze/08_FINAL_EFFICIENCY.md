# 08_FINAL_EFFICIENCY.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Classification of Efficiency Claims
- **Single-Run Token Overhead:** **VERIFIED EXPERIMENTAL** (+58.4% tokens, 2,250 mean tokens vs 1,420 baseline).
- **Nominal API Cost per Run:** **VERIFIED EXPERIMENTAL** ($0.000733 DILS vs $0.000400 Baseline).
- **Effective Cost per Correct Task:** **VERIFIED DERIVED**  
  $$	ext{Baseline: } rac{\$0.000400}{0.375} = \mathbf{\$0.001067} \quad 	ext{vs.} \quad 	ext{DILS: } rac{\$0.000733}{0.875} = \mathbf{\$0.000838} \quad (\mathbf{21.5\%	ext{ Cheaper}})$$
- **Comparison to Best-of-N ($N=5$) & Multi-Agent Debate ($3	imes3$):** **VERIFIED DERIVED** (Analytical estimates based on $5	imes$ and $9	imes$ call multipliers: $68.6\%$ and $85.1\%$ cheaper).
  *Rule:* Must be described as analytical derived comparisons, NOT live benchmarks.
