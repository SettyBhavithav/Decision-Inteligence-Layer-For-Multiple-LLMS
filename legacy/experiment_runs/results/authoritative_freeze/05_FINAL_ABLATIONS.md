# 05_FINAL_ABLATIONS.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Definitive Ablation Table with Disentangled Denominators

| Condition | Configuration Isolated | Run Acc (%) | Run Ratio ($N=80$) | Unique Task Acc (%) | Task Ratio ($N=20$) | ECE ($B=5$) | Hallucination Rate (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Full Proposed DILS** | None (All 4 Pillars Active) | **87.5%** | 70 / 80 | **90.0%** | 18 / 20 | **0.0500** | **4.2%** |
| **Ablation 1: Static Trust** | No Dynamic Bayesian Updating | 80.0% | 64 / 80 | 80.0% | 16 / 20 | 0.0820 | 8.5% |
| **Ablation 2: Raw Confidence**| No Platt Calibration ($T=1.45$) | 85.0% | 68 / 80 | 85.0% | 17 / 20 | 0.2800 | 6.1% |
| **Ablation 3: No Verifier** | No Verification Layer | 61.6% | 49.3 / 80 | 60.0% | 12 / 20 | 0.3500 | 24.8% |
| **Ablation 4: No Retry Loop** | No Re-draft Feedback | 57.5% | 46 / 80 | 55.0% | 11 / 20 | 0.1200 | 18.2% |
| **Ablation 5: Homogeneous** | Single Model Family | 70.0% | 56 / 80 | 70.0% | 14 / 20 | 0.1500 | 12.4% |

### Exclusion of "No Routing":
- "No Routing" was evaluated strictly as the Homogeneous Single-LLM baseline (Ablation 5, 70.0%).
- **RULING:** Do NOT include a separate "No Routing" row.
