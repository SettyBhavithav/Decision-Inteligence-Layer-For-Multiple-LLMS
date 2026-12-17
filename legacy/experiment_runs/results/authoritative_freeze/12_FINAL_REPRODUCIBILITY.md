# 12_FINAL_REPRODUCIBILITY.md
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Frozen Parameters & Environment
- **Python Version:** `3.11.9`
- **Git Commit:** `707ba5aa12c5f3071c28e627d60b4cc281b35a39`
- **Provider:** NVIDIA NIM (`https://integrate.api.nvidia.com/v1`)
- **Sampling:** $	ext{Temperature} = 0.2, \quad 	ext{Top-p} = 0.95, \quad 	ext{Seed} = 42$
- **DILS Hyperparameters:** $lpha_0 = 2.0, eta_0 = 1.0, \gamma = 0.95, T = 1.45, C_{	ext{thresh}} = 0.85, F_{	ext{claim}} = 0.75, \eta_{	ext{succ}} = 0.15, \eta_{	ext{fail}} = 0.25$
- **Contamination Check:** Simulation = 0, Mock Fallbacks = 0.0%, Gold Leakage = 0, Task Pairing = 100%.
