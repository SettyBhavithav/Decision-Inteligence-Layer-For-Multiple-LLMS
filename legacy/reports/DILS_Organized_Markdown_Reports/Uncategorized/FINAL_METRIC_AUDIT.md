# FINAL_METRIC_AUDIT.md
## Forensic Metric Provenance Audit

This report provides a forensic audit trail for every reported metric in the final comparative table.

### 1. Success Rate
* **Source:** `results_real.json` / `checkpoint.json` (`raw_runs` list success rates per seed).
* **Formula:** $\text{Success Rate} = \frac{\sum_{s=0}^{2} \text{Success Rate}_s}{3}$
* **Intermediate Calculations:**
  - Config 3: $(1.0 + 1.0 + 1.0) / 3 = 1.0$
  - Config 6: $(1.0 + 1.0 + 1.0) / 3 = 1.0$
  - Config 7: $(1.0 + 1.0 + 1.0) / 3 = 1.0$
* **Final Reported Value:** **100.0%** (for all configs).

### 2. F1 Score
* **Source:** `results_real.json` / `checkpoint.json`.
* **Formula:** $\text{F1} = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$
* **Intermediate Calculations:**
  - Config 3: $TP=24, FP=0, FN=0 \rightarrow P=1.0, R=1.0 \rightarrow F1=1.000$
  - Config 6: $TP=24, FP=0, FN=0 \rightarrow P=1.0, R=1.0 \rightarrow F1=1.000$
  - Config 7: $TP=24, FP=0, FN=0 \rightarrow P=1.0, R=1.0 \rightarrow F1=1.000$

### 3. Expected Calibration Error (ECE)
* **Formula:** $\text{ECE} = \frac{\sum_{s=0}^{2} \text{ECE}_s}{3}$
* **Intermediate Calculations:**
  - Config 3: $(0.285856 + 0.280756 + 0.280800) / 3 = 0.2825$
  - Config 6: $(0.288153 + 0.287927 + 0.287927) / 3 = 0.2880$
  - Config 7: $(0.294173 + 0.288484 + 0.301530) / 3 = 0.2947$
* **Final Reported Values:** Config 3: **0.282**, Config 6: **0.288**, Config 7: **0.295**.

### 4. Bypass Rate
* **Formula:** $\text{Bypass Rate} = \frac{\sum_{s=0}^{2} \text{Bypass Rate}_s}{3}$
* **Intermediate Calculations:**
  - Config 3: $(0.030303 + 0.096774 + 0.129032) / 3 = 0.0854$ (8.5%)
  - Config 6: $(0.090909 + 0.0 + 0.0) / 3 = 0.0303$ (3.0%)
  - Config 7: $(0.083333 + 0.081081 + 0.078947) / 3 = 0.0811$ (8.1%)

### 5. Average End-to-End Latency
* **Formula:** $\text{Latency} = \frac{\sum_{s=0}^{2} \text{Latency}_s}{3}$
* **Intermediate Calculations:**
  - Config 3: $(204.264 + 188.329 + 129.086) / 3 = 173.893$s
  - Config 6: $(1427.045 + 85.338 + 84.394) / 3 = 532.259$s
  - Config 7: $(178.815 + 197.920 + 199.106) / 3 = 191.947$s

### 6. API Cost
* **Formula:** $\text{Cost} = \text{Prompt Tokens} \times \$0.00000015 + \text{Completion Tokens} \times \$0.00000060$
* **Average Values per Task:** Config 3: **$0.00095**, Config 6: **$0.00071**, Config 7: **$0.00108**.
