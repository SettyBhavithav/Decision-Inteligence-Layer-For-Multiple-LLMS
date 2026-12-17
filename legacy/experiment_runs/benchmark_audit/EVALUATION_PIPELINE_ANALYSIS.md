# DILS Version 4: Evaluation Pipeline Analysis

This report documents the detailed execution flow of the Phase 25/Phase 24 evaluation pipeline, tracing the path from the master runner script down to the individual metric calculation routines.

---

## 1. Execution Flow Diagram

The diagram below outlines the call stack and data exchange paths in the evaluation framework:

```mermaid
graph TD
    A[experiments/experiment_runner.py] -->|1. Invokes| B[experiments/baselines/baseline_runner.py]
    B -->|2. Loops over Seeds & Folds| C[evaluation/benchmark_runner.py]
    C -->|3. run_all| D[evaluation/simulator.py]
    D -->|4. run_simulation_batch| E[workflows/graph.py]
    E -->|5. run_task| F[agents/base_agent.py]
    F -->|6. _execute_simulation| G[decision_layer/decision_engine.py]
    G -->|7. make_decision| H[evaluation/task_metrics.py]
    H -->|8. log_result| I[evaluation/experiment_logger.py]
    I -->|9. persist| J[experiments/REPORT.md]
```

---

## 2. Step-by-Step Code Path Trace

### Step 1: Master Orchestration (`experiment_runner.py`)
* The master script parses CLI parameters (e.g., seeds count, quick flags) and starts the baseline evaluations:
  `baseline_acc = run_baseline_experiments(num_seeds=seeds, runs_per_seed=runs)`

### Step 2: Seed Isolation (`baseline_runner.py`)
* Seeds are initialized to ensure reproducibility:
  `np.random.seed(seed)`
  `random.seed(seed)`
* The script loops over the seed count, invoking the benchmark runner:
  `results = runner.run_all(num_runs=runs_per_seed, ...)`

### Step 3: Condition Configurations (`benchmark_runner.py`)
* Runs all four distinct framework configurations:
  * **Baseline A (Fixed Rule):** `bypass_comm=False`, `static_trust=True`, `calibration=False`, `no_decision=True`
  * **Baseline B (Standard):** `bypass_comm=False`, `static_trust=True`, `calibration=False`, `no_decision=False`
  * **Baseline C (Ablation):** `bypass_comm=True`, `static_trust=False`, `calibration=True`, `no_decision=False`, `use_fae=False`
  * **Proposed:** `bypass_comm=True`, `static_trust=False`, `calibration=True`, `no_decision=False`, `use_fae=True`

### Step 4: Batch Simulation (`simulator.py`)
* Runs the batch of queries sequentially over the active orchestrator.
* Injects temporary agent performance degradation (fault injection) to test attribution and recovery behaviors.

### Step 5: Execution Graph (`graph.py`)
* Triggers subtask scheduling DAG execution:
  `run_res = orchestrator.run_task(query, complexity=complexity, bypass_comm=bypass_comm)`

### Step 6: Agent Bypassing (`base_agent.py`)
* Returns simulated outputs with static error rates based on parameters:
  `_execute_simulation(task)`

### Step 7: Calibration & Decision Gating
* Calculates structural confidence, Platt calibrated probability, and gates acceptance via $S_{\text{reliability}} = T_i \cdot C_{\text{calibrated}}$.

### Step 8: Metric Gathering & Exporting
* Results are recorded in the local logger and aggregated in the metrics classes (`TaskMetrics`, `ConfidenceMetrics`, etc.) to produce the final `REPORT.md` and `results_phase25.json` files.
