# ARTIFACT_INDEX.md
## Research Artifact Directory

This index maps the structural artifacts of the DILS research project.

```mermaid
graph TD
    A[DILS Architecture] --> B[DILS Algorithms]
    B --> C[Experiments & Logs]
    C --> D[SQLite & Checkpoint DBs]
    D --> E[Processed Results]
    E --> F[Publication Reports]
```

### Artifact Directory Map
1.  **Architecture:** `workflows/graph.py` (Orchestration graph).
2.  **Algorithms:** `decision_layer/` (Trust, Confidence, Decision, Comm, Failure Attribution).
3.  **SQLite Databases:** `experiments/eval_runner_*.db` (Raw records).
4.  **Raw Results:** `real_life_evaluation/results/all_modes_results.json`.
5.  **Audit Reports:** `publication_audit_reports/` (10 reports).
6.  **Scientific Appendix:** `COMPLETE_RESULTS.md`, `METRIC_PROVENANCE.md`, `REPRODUCIBILITY_REPORT.md`.
