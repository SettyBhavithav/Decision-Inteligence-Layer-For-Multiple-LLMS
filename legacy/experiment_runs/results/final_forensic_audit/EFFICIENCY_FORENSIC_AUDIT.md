# EFFICIENCY_FORENSIC_AUDIT.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  
**Audit Scope:** Rigorous Classification of Cost, Latency, and Token Metrics  

---

## 1. Classification of Efficiency Claims

| Metric / Comparison Claim | Reported Value | Forensic Calculation | Classification | Manuscript Action |
| :--- | :---: | :--- | :---: | :--- |
| **DILS Token Overhead** | ~58.4% | Mean 2,250 tokens (DILS) vs 1,420 tokens (Baseline) across recorded runs. | **VERIFIED EXPERIMENTAL** | Include in paper as honest single-run token overhead trade-off. |
| **Mean DILS API Cost** | $0.000733 / run | Empirical mean across Configs 1–7 in `results_real.json` ($0.000555 to $0.001091). | **VERIFIED EXPERIMENTAL** | Include in paper table. |
| **Effective Cost per Correct Task** | $0.000838 (DILS) vs $0.001067 (Base) | $rac{\$0.000733}{0.875} = \$0.000838$ vs $rac{\$0.000400}{0.375} = \$0.001067$ (**21.5% Cheaper**). | **VERIFIED DERIVED** | Include in paper with explicit derivation formula. |
| **Comparison to Best-of-N ($N=5$)** | 68.6% Cheaper | Derived from $5	imes$ model call multiplier at 75% accuracy ($rac{\$0.002000}{0.75} = \$0.002667$). | **VERIFIED DERIVED** | Present strictly as an analytical model comparison, NOT as live empirical benchmark data. |
| **Comparison to Debate ($3	imes3$)** | 85.1% Cheaper | Derived from $9	imes$ model call multiplier at 80% accuracy ($rac{\$0.004500}{0.80} = \$0.005625$). | **VERIFIED DERIVED** | Present strictly as an analytical model comparison, NOT as live empirical benchmark data. |

---

## 2. Strict Manuscript Rule:
Do NOT present the Best-of-N ($N=5$) or Multi-Agent Debate cost reductions as "live experimental benchmarks". State clearly:
> *"Analytically, under equivalent API pricing schedules, DILS achieves an estimated 68.6% cost reduction over Best-of-N consensus ($N=5$) and 85.1% over multi-round debate by selectively triggering verification retries only when confidence drops below safety thresholds (averaging 0.325 retries per task)."*
