# 14: SCIENTIFIC REPRODUCIBILITY MANIFEST & GAPS AUDIT
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Verified Reproducibility Items
- **Python Version:** `3.11.9`
- **Git Commit:** `707ba5aa12c5f3071c28e627d60b4cc281b35a39`
- **Configuration File:** `results/final_reaudit/frozen_configuration.yaml`
- **Model Provider:** NVIDIA NIM (`https://integrate.api.nvidia.com/v1`)
- **Hyperparameters:** $lpha_0=2.0, eta_0=1.0, \gamma=0.95, T=1.45, C_{	ext{thresh}}=0.85, F_{	ext{claim}}=0.75$
- **Deterministic Seed:** `42`

---

## 2. TABLE_REPRODUCIBILITY_GAPS
| Item | Available? | Evidence in Codebase | Paper Action |
| :--- | :---: | :--- | :--- |
| **Exact Model Checkpoints** | **PARTIAL** | API model tags recorded (e.g., `meta/llama-3.2-11b-vision-instruct`); backend cloud weights managed by provider. | Explicitly report NVIDIA NIM API model tags and query dates. |
| **Raw Execution Logs** | **COMPLETE** | Full JSON logs preserved in `Datasets of previouspaper/` and `real_life_evaluation/`. | Provide Zenodo / GitHub release of frozen JSON outputs. |
| **Evaluator Code** | **COMPLETE** | Standalone evaluators in `evaluation/` and `Datasets of previouspaper/evaluation/`. | Include evaluation scripts in repository artifact. |
| **Hardware Environment** | **COMPLETE** | Client hardware (Windows 64-bit AMD64) recorded; server hardware hosted by NVIDIA NIM. | Clarify client orchestration vs server inference specs. |
