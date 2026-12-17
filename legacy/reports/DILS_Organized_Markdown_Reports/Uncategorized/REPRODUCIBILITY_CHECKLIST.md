# DILS Version 3: Reproducibility Checklist

This checklist provides the steps and environmental specifications required to reproduce the experimental results of DILS Version 3.

---

## 1. Environment & Dependencies
* **Python Version:** Python 3.11.x (tested on 3.11.9)
* **Virtual Environment:** Virtual environment `.venv` located in the project root.
* **Dependencies:** Defined in `pyproject.toml` and installed via `pip`. Key libraries include:
  * `numpy` (for matrix operations)
  * `scikit-learn` (for online Platt scaling Logistic Regression)
  * `scipy` (for statistical t-tests)
  * `matplotlib` (for visual charts)

---

## 2. Seed Configuration
* **Deterministic Seeds:** The suite executes over 10 independent random seeds.
* **Seeding Statement:** Both `numpy.random.seed(seed)` and Python's `random.seed(seed)` are executed at the start of each benchmark condition to ensure identical agent performance across all baselines.

---

## 3. Experiment Order & Protocol
1. **Rerun Unit Tests:** Execute `.venv\Scripts\python -m pytest` to verify codebase integrity.
2. **Execute Experiment Runner:** Run `$env:NIM_API_KEY="mock-key"; .venv\Scripts\python experiments/experiment_runner.py` from the project root.
3. **Sequence of Sweeps:**
   * Benchmark sweeps (Baseline A, Baseline B, Baseline C, Proposed) over 10 seeds.
   * Ablation analysis (No trust, No calibration, No FAE).
   * Robustness checks (Fault injection duration sweeps).
   * Scalability checks (Task size and latency sweeps).

---

## 4. Report & Artifact Generation
* **Data File:** Results are written to `experiments/results_phase25.json`.
* **Markdown Reports:** `experiments/REPORT.md` and `experiments/summary_table.md` are regenerated automatically.
* **Statistical Summaries:** `experiments/stats_report.txt` and `experiments/report_summary.txt` are created.
* **Figures:** 9 HTML visualizations are saved to `experiments/visualizations/`.
