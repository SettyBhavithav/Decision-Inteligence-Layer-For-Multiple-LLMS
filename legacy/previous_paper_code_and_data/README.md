# Datasets of Previous Paper: Secondary External Benchmark Validation
**Project:** DILS — Decision Intelligence Layer for Multi-LLM Systems

## 1. Overview & Purpose
This directory hosts an isolated external benchmark validation suite for the **DILS (Decision Intelligence Layer / DILS Shield Middleware)** multi-agent system. 

These datasets were directly selected because they represent the canonical benchmarks utilized in the literature surveyed for this research:

| Dataset | Previous-Paper Relevance | Task Type | Official Source |
|---|---|---|---|
| **GSM8K** | Multi-agent reasoning, step-by-step verification, and confidence calibration literature | Multi-step mathematical reasoning | OpenAI (`openai/grade-school-math`) |
| **HotpotQA** | Multi-hop agent exploration, evidence retrieval, and hallucination suppression papers | Multi-hop question answering | HotpotQA (`hotpotqa/hotpot_qa`) |
| **HumanEval** | Autonomous coding agents, unit-test execution, and code synthesis literature | Code generation with unit-test verification | OpenAI (`openai/human-eval`) |
| **GAIA** | General multi-agent assistant benchmarks, failure attribution, and tool execution | Complex multi-modal assistant tasks | GAIA Benchmark (`gaia-benchmark/GAIA`) |

---

## 2. Experimental Status & Isolation Rules

> [!IMPORTANT]
> **PRIMARY VS. SECONDARY BENCHMARK SEPARATION**:
> 1. **Primary Benchmark Preserved**: The primary research results of DILS remain the official 4-domain, 20-task, 80-run evaluation:
>    - Baseline Task Accuracy: **35.0% (7/20)**
>    - DILS Task Accuracy: **90.0% (18/20)**
>    - Baseline Run Accuracy: **37.5% (30/80)**
>    - DILS Run Accuracy: **87.5% (70/80)**
>    - DILS ECE: **0.0500** | Brier Score: **0.1105**
>    - McNemar Significance: **p = 0.0044**
> 2. **Complete Isolation**: The code, datasets, runners, and result files inside this folder are completely isolated from the primary evaluation records and do NOT overwrite or replace them.
> 3. **Controlled & Paired**: Baseline and DILS evaluate the **identical task instances** under fixed random seed 42 with constant model configurations.
> 4. **No Artificial Fallbacks**: Failures and missing capabilities are reported transparently as `INCORRECT`, `API_ERROR`, or `UNSUPPORTED_CAPABILITY`.

---

## 3. Directory Structure
```
Datasets of previouspaper/
│
├── README.md
│
├── raw_data/
│   ├── dataset_manifest.json     # Official provenance, hashes & sampling seeds
│   ├── gsm8k/                    # Official OpenAI GSM8K test split & sampled 20
│   ├── hotpotqa/                 # Official HotpotQA validation split & sampled 20
│   ├── humaneval/                # Official OpenAI HumanEval test set & sampled 20
│   └── gaia/                     # Official GAIA validation set & sampled 10
│
├── configs/
│   ├── benchmark_config.yaml     # Master configuration & hyperparameters
│   ├── gsm8k.yaml
│   ├── hotpotqa.yaml
│   ├── humaneval.yaml
│   └── gaia.yaml
│
├── adapters/                     # Task formatters & ground-truth parsers
│   ├── gsm8k_adapter.py          # Numerical extraction & equivalence
│   ├── hotpotqa_adapter.py       # Factual multi-hop normalization
│   ├── humaneval_adapter.py      # Subprocess sandboxed execution (pass@1)
│   └── gaia_adapter.py           # Capability gating & factual match
│
├── runners/
│   ├── benchmark_engine.py       # Shared execution & logging engine
│   ├── run_gsm8k.py
│   ├── run_hotpotqa.py
│   ├── run_humaneval.py
│   ├── run_gaia.py
│   └── run_all.py                # Full suite coordinator
│
├── evaluation/                   # Isolated metric calculators
│   ├── accuracy.py               # Task accuracy
│   ├── calibration.py            # ECE & Brier score
│   ├── hallucination.py          # Verification & retry metrics
│   ├── efficiency.py             # Latency, tokens, & model call counts
│   └── statistical_analysis.py   # Paired McNemar's test & contingency tables
│
├── results/                      # Machine-readable JSON outputs
│   ├── gsm8k/
│   ├── hotpotqa/
│   ├── humaneval/
│   ├── gaia/
│   └── combined/                 # final_external_validation_report.json & .md
│
├── logs/                         # Detailed execution traces
├── scripts/
│   ├── download_datasets.py      # Official downloader & SHA256 hasher
│   ├── validate_datasets.py      # Integrity & schema validator
│   └── dry_run.py                # 1-task smoke test across all 4 benchmarks
│
└── run_official_evaluation.py    # Root execution entrypoint
```

---

## 4. How to Reproduce
To validate datasets and run the full 70-task external evaluation:
```powershell
# 1. Validate dataset integrity
python "Datasets of previouspaper/scripts/validate_datasets.py"

# 2. Run 1-task dry run smoke test
python "Datasets of previouspaper/scripts/dry_run.py"

# 3. Execute the full secondary evaluation suite
python "Datasets of previouspaper/run_official_evaluation.py"
```
