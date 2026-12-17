# DILS Final Evaluation Reproducibility Package

**Version:** 2.4-FINAL  
**Audit Date:** September 1, 2026  
**Repository Path:** `FINAL_EVALUATION/`  

---

## 1. Directory Structure

```text
FINAL_EVALUATION/
├── README.md                     # Package documentation & replication instructions
├── benchmark/                    # Benchmark task definition JSON files
│   ├── finance_tasks.json
│   ├── medicine_tasks.json
│   ├── legal_tasks.json
│   └── software_tasks.json
├── ground_truth/                 # Frozen ground-truth reference texts
│   ├── finance_ground_truth.txt
│   ├── medicine_ground_truth.txt
│   ├── legal_ground_truth.txt
│   └── software_ground_truth.txt
├── configs/                      # Model configuration & environment settings
│   └── model_config.json
├── raw_results/                  # Unaltered raw execution logs from domain sweeps
│   ├── finance_results.json
│   ├── medicine_results.json
│   ├── legal_results.json
│   └── software_results.json
├── processed_results/            # Generated summary datasets & CSV ledgers
│   ├── FINAL_RESULTS.json
│   └── FINAL_RESULTS.csv
├── evaluation/                   # Evaluator scripts
│   ├── strict_claim_evaluator.py
│   ├── recalculate_ece.py
│   ├── generate_final_results.py
│   └── validate_final_results.py
├── statistics/                   # McNemar statistical tests & Wilson CI scripts
│   └── statistical_analysis.py
├── tables/                       # Publication-ready tables (Tables 1 through 8)
│   └── FINAL_TABLES.md
└── logs/                         # API telemetry & raw task execution logs
    └── api_telemetry_ledger.json
```

---

## 2. Replication Commands

To reproduce all tables, statistics, accuracy scores, and ECE values directly from raw execution data:

```powershell
# 1. Recalculate ECE directly from raw prediction files
.venv\Scripts\python FINAL_EVALUATION/evaluation/recalculate_ece.py

# 2. Run Single Source of Truth Result Generator
.venv\Scripts\python FINAL_EVALUATION/evaluation/generate_final_results.py

# 3. Run Final Results Validation Script
.venv\Scripts\python FINAL_EVALUATION/evaluation/validate_final_results.py
```

---

## 3. Environment & Dependencies

- Python 3.10+
- `openai>=1.0.0`
- `numpy>=1.22.0`
- `scikit-learn>=1.0.0`
- `scipy>=1.8.0`
