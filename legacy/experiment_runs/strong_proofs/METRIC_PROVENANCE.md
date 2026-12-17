# METRIC_PROVENANCE.md
## Metric Traceability & Provenance Report

This report traces the metric values from the SQLite databases to the final comparative table.

### 1. Success Rate
*   **Source:** SQLite database table `subtasks`, field `status` per seed.
*   **Raw SQLite Count:** 24 successful completions out of 24 task attempts per config.
*   **JSON Data:** `all_modes_results.json` -> `real` -> `success_rate: 1.0`
*   **Formula:** $\text{Success Rate} = \frac{\text{Successful Tasks}}{\text{Total Tasks}} = \frac{24}{24}$
*   **Final Value:** **100.0%**

### 2. F1 Score (Config 3)
*   **Source:** `subtasks` table verification outcomes.
*   **Counts:** $TP = 24$, $FP = 0$, $FN = 0$
*   **JSON Data:** `all_modes_results.json` -> `real` -> `Config 3` -> `f1_score: 1.0`
*   **Formula:** $\text{F1} = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}} = 2 \times \frac{1.0 \times 1.0}{1.0 + 1.0}$
*   **Final Value:** **1.000**
