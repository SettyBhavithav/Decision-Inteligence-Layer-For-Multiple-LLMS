# DILS Real LLM Evaluation Guide
## Phase V — Hybrid & Real LLM Evaluation Framework

This guide documents the procedures for configuring, running, and analyzing full LLM inference evaluations in Real LLM Mode (Mode 3).

---

## 1. Setup & Key Verification
Real Mode requires a valid connection to the NVIDIA NIM API.

1. Set the NIM API key in your environment variables:
   ```powershell
   $env:NIM_API_KEY="nvapi-..."
   ```
2. Verify connectivity by running a test script or launching the evaluation suite.

---

## 2. Running Real Mode
To execute the benchmark dataset using real LLM calls:
1. Open [config/model_config.json](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/config/model_config.json) to set your desired model ids.
2. Run the evaluator in Real mode:
   ```powershell
   .venv\Scripts\python -c "from evaluation.run_eval_modes import MultiModeEvaluator; MultiModeEvaluator().run_evaluation(mode='real')"
   ```
3. Real inference results will be saved in `experiments/eval_logs_real.json`, and all completion outputs are cached in `experiments/llm_cache.json` for subsequent zero-cost hybrid verification.
