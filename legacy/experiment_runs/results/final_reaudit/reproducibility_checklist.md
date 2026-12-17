# DILS Scientific Reproducibility Checklist

| Reproduction Dimension | Status | Verification Detail |
| :--- | :---: | :--- |
| **Dataset Sources & Splits** | **COMPLETE** | Exact source paths, HuggingFace/GitHub commit origins, and split files documented. |
| **Task IDs & Subsets** | **COMPLETE** | Paired task IDs 0–19 recorded in JSON test manifests. |
| **Random Seeds** | **COMPLETE** | Deterministic seed `42` enforced across sampling and splits. |
| **Model Names & Endpoints** | **COMPLETE** | NVIDIA NIM API endpoints and model card strings frozen in `frozen_configuration.yaml`. |
| **Prompt Templates** | **COMPLETE** | Exact worker, verifier, planner, and redraft prompt strings frozen in `agents/`. |
| **DILS Hyperparameters** | **COMPLETE** | $lpha_0=2.0, eta_0=1.0, \gamma=0.95, T=1.45, C_{	ext{threshold}}=0.85$ documented. |
| **Evaluator Code** | **COMPLETE** | Automated AST, NLI, and factual coverage evaluators fully committed and functional. |
| **Raw Telemetry Logs** | **COMPLETE** | Latencies, token counts, model calls, and raw predictions preserved in JSON. |
| **Statistical Scripts** | **COMPLETE** | Standalone Python scripts reproducing McNemar, Wilson CIs, ECE, and Cohen's h. |
| **Environment Dependencies** | **COMPLETE** | `requirements.txt` and Python 3.11 virtual environment recorded. |
