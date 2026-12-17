# DILS Version 3: Scientific Hypothesis Mapping

This document details the research hypotheses, mathematical justifications, and experimental parameters for each enhancement introduced in DILS Version 3.

---

## 1. Trust Engine: Long-Term Reliability prior H_i
* **Enhancement Name:** Long-Term Prior-Aware Adaptive Recovery
* **Problem Addressed:** Trust recovery volatility following temporary/transient faults.
* **Scientific Hypothesis:** Modulating the trust recovery rate with the historical prior success frequency (H_i) stabilizes agent trust scores, preventing rapid trust inflation for erratic agents while accelerating recovery for historically reliable agents.
* **Mathematical Justification:**
  eta_adaptive = eta_success * (1.0 + 0.10 * S_consec + 0.10 * H_i)
  where H_i = N_successful_runs / N_total_runs.
* **Implementation Summary:** Track `total_attempts` and `successful_attempts` inside `TrustEngine` and apply the recovery learning rate scaling during success updates.
* **Expected Experimental Effect:** Reduced trust variance and faster stabilization during recovery phases.
* **Primary Metrics:** Trust Recovery Rate, trust score variance.
* **Secondary Metrics:** False Reject Rate.
* **Acceptance Criteria:** Trust scores stabilize within 2 steps post-fault window without exceeding a trust score of 0.95 for erratic agents.
* **Possible Threats to Validity:** Long run history might desensitize the recovery rate to recent performance shifts.
* **Expected Statistical Test:** Paired t-test on trust scores post-recovery.
* **Expected Effect Size:** Medium (Cohen's d around 0.5).
* **Expected Research Contribution:** Establishes a hybrid trust-estimation method combining short-term EMA updates with long-term frequentist priors.

---

## 2. Confidence Estimator: Auto-Regressive Calibration Feature (history_mean)
* **Enhancement Name:** Autoregressive Platt Scaling
* **Problem Addressed:** Expected Calibration Error (ECE) drift due to uncalibrated confidence features.
* **Scientific Hypothesis:** Injecting the agent's historical average calibrated confidence as a fifth feature into the Platt Scaling Logistic Regression model captures temporal output quality shifts and reduces calibration error.
* **Mathematical Justification:**
  P_calibrated = 1 / (1 + exp(-(w * x + b)))
  where x = [C_self, C_struct, step_index, accum_failures, history_mean].
* **Implementation Summary:** Maintain a list of past calibrated confidences per role and pass the mean as a feature to both inference and training routines.
* **Expected Experimental Effect:** Reduction in ECE.
* **Primary Metrics:** Expected Calibration Error (ECE).
* **Secondary Metrics:** Brier Score.
* **Acceptance Criteria:** ECE of the Proposed strategy drops below 0.150.
* **Possible Threats to Validity:** Initial boot-up phase has empty history, requiring fallback averages.
* **Expected Statistical Test:** Unpaired t-test on run-level calibration errors.
* **Expected Effect Size:** Large (Cohen's d > 0.8).
* **Expected Research Contribution:** Shows that autoregressive temporal features improve confidence calibration accuracy in LLM interactions.

---

## 3. Decision Engine: Dynamic Complexity-Adjusted Retry Budgeting
* **Enhancement Name:** Context-Aware Dynamic Resource Allocation
* **Problem Addressed:** Premature workflow termination (high False Rejections) under strict retry limits.
* **Scientific Hypothesis:** Dynamically extending the retry budget for high-trust, high-confidence, or high-complexity steps allows the system to recover from transient faults, raising task completion rates without compromising safety.
* **Mathematical Justification:**
  R_max = 2 + I(trust_score > 0.75) + I(complexity == high)
* **Implementation Summary:** Compute `current_max_retries` in the orchestrator execution loop based on active trust and confidence.
* **Expected Experimental Effect:** Increase in Success Rate and Recall; decrease in False Rejects.
* **Primary Metrics:** Success Rate, False Rejects.
* **Secondary Metrics:** Token Usage, Latency.
* **Acceptance Criteria:** Proposed Success Rate increases to >= 24% and False Rejections decrease by >= 15%.
* **Possible Threats to Validity:** Excess budget allocation could inflate latency under persistent agent degradation.
* **Expected Statistical Test:** Chi-square test of independence on task success outcomes.
* **Expected Effect Size:** Medium to Large (Cohen's d > 0.6).
* **Expected Research Contribution:** Demonstrates a resource-bounded rational approach to error recovery in multi-agent routing.

---

## 4. Communication Manager: Dynamic Complexity-Aware Routing Thresholds
* **Enhancement Name:** Risk-Calibrated Communication Routing
* **Problem Addressed:** Restricted communication savings due to a static 0.88 bypass threshold.
* **Scientific Hypothesis:** Lowering bypass thresholds for low-complexity subtasks and raising them for high-complexity tasks preserves safety boundaries while unlocking routing token savings.
* **Mathematical Justification:**
  theta_bypass = 0.78 (low), 0.85 (medium), 0.92 (high).
* **Implementation Summary:** Update the `should_route` validation checks inside `CommunicationManager` to use the dynamic threshold based on task complexity.
* **Expected Experimental Effect:** Increased filter ratio, decreased average E2E execution latency.
* **Primary Metrics:** Filter Ratio, Token Savings.
* **Secondary Metrics:** Average E2E Latency, Safety Violation Rate.
* **Acceptance Criteria:** Filter ratio rises above 1.5% and average latency drops below 0.050 seconds, with zero increases in False Accepts.
* **Possible Threats to Validity:** Low complexity classification mistakes could cause unsafe bypasses.
* **Expected Statistical Test:** Paired t-test on latency and token usage.
* **Expected Effect Size:** Large (Cohen's d > 0.8).
* **Expected Research Contribution:** Validates a cost-sensitive routing mechanism for collaborative agent pipelines.

---

## 5. Failure Attribution: Simultaneous Multi-Failure Blame Resolution
* **Enhancement Name:** MAP-Based Joint Culprit Localization
* **Problem Addressed:** Diagnostic inaccuracy when multiple faults occur concurrently or sequentially during retries.
* **Scientific Hypothesis:** Jointly minimizing the product of calibrated confidence and trust across all failing steps attributes blame to the true root cause culprit rather than downstream dependencies.
* **Mathematical Justification:**
  culprit = argmin_i (calibrated_conf_i * trust_i)
* **Implementation Summary:** Modify `_attribute_failure_simulation` to collect all failed steps and select the culprit with the lowest joint score.
* **Expected Experimental Effect:** Increased failure attribution accuracy under complex cascading faults.
* **Primary Metrics:** Top-1 Failure Attribution Accuracy.
* **Secondary Metrics:** Penalty Precision.
* **Acceptance Criteria:** Maintain high Top-1 attribution accuracy (>= 90%) across seeds.
* **Possible Threats to Validity:** Multiple agents having identical low reliability scores could cause ambiguous ties.
* **Expected Statistical Test:** Fisher's Exact Test on attribution correctness.
* **Expected Effect Size:** Medium.
* **Expected Research Contribution:** Formalizes attribution logic in multi-agent environments using joint probability estimates.
