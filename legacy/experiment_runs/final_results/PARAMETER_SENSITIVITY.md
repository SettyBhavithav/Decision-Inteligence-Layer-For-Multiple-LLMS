# DILS Version 3: Parameter Sensitivity Study Plan

This document outlines the systematic parameter sensitivity evaluation plan designed to assess the robustness of the empirical threshold configurations in DILS Version 3.

---

## 1. Evidence Filtering Threshold
* **Purpose:** Binds the minimum acceptable retrieval similarity for raw documents prior to synthesis.
* **Mathematical Role:** Limits the set D_clean of retrieved documents:
  D_clean = {d in D_raw | score(d) >= theta_filter AND credibility(d) >= theta_filter}
* **Candidate Values for Evaluation:** [0.10, 0.20, 0.30, 0.40, 0.50]
* **Primary Evaluation Metrics:** Retrieval Precision, Synthesis Accuracy, Hallucination Rate.
* **Expected Trade-offs:** 
  * Low threshold (e.g., 0.10) includes more documents (higher recall) but risks downstream hallucinations.
  * High threshold (e.g., 0.50) minimizes hallucinations but risks omitting crucial evidence (low recall, high incomplete summaries).

---

## 2. Trust Recovery Coefficient
* **Purpose:** Dictates the speed at which an agent's trust score recovers after successful task executions.
* **Mathematical Role:** Adjusts the success learning rate multiplier:
  multiplier = min(2.0, 1.0 + alpha * S_consec + beta * H_i)
  where alpha and beta control the recovery rates.
* **Candidate Values for Evaluation:**
  * alpha: [0.05, 0.10, 0.15, 0.20]
  * beta: [0.05, 0.10, 0.15, 0.20]
* **Primary Evaluation Metrics:** Trust Recovery Rate, False Reject Rate.
* **Expected Trade-offs:**
  * Low values (e.g., 0.05) slow down recovery, leading to elevated False Rejects for rehabilitated agents.
  * High values (e.g., 0.20) speed up recovery but risk trust inflation for erratic agents, resulting in False Accepts.

---

## 3. Retry Budget Limits
* **Purpose:** Allocates the maximum number of correction attempts permitted for a single subtask.
* **Mathematical Role:** R_max(t) = base_max + I(trust > 0.75) + I(complexity == high)
* **Candidate Values for Evaluation:**
  * Base Max: [1, 2, 3]
  * Dynamic Ceiling: [2, 3, 4]
* **Primary Evaluation Metrics:** Success Rate, Token Usage, Latency, F1 Score.
* **Expected Trade-offs:**
  * Strict limits (e.g., max 2 retries) minimize compute latency and token costs but increase premature run failures.
  * Generous budgets (e.g., max 4 retries) improve success rate by allowing agents to correct errors but escalate runtime cost and latency.

---

## 4. Communication Routing Thresholds (Complexity-Aware Bypassing)
* **Purpose:** Determines the reliability boundary above which review/verification is safely bypassed.
* **Mathematical Role:**
  Bypass is active if Reliability > theta_bypass_complexity
* **Candidate Values for Evaluation:**
  * Low Complexity Threshold: [0.70, 0.75, 0.78, 0.82]
  * Medium Complexity Threshold: [0.80, 0.85, 0.88, 0.90]
  * High Complexity Threshold: [0.88, 0.90, 0.92, 0.95]
* **Primary Evaluation Metrics:** Filter Ratio, Token Savings, Latency reduction, Safety Violation Rate.
* **Expected Trade-offs:**
  * Conservative thresholds (e.g., 0.95) preserve maximum safety but yield minimal token savings.
  * Permissive thresholds (e.g., 0.70) maximize filter ratio and minimize latency but risk letting hallucinations bypass review.

---

## 5. Decision Engine Thresholds
* **Purpose:** Governs the ACCEPT/VERIFY/REJECT boundaries for reliability scores.
* **Mathematical Role:**
  ACCEPT if S_reliability >= t_accept; VERIFY if t_verify <= S_reliability < t_accept; REJECT otherwise.
* **Candidate Values for Evaluation:**
  * t_accept: [0.60, 0.65, 0.70, 0.75]
  * t_verify: [0.30, 0.35, 0.40, 0.45]
* **Primary Evaluation Metrics:** Precision, Recall, F1 Score, Accept Rate, Verification Overhead.
* **Expected Trade-offs:**
  * High t_accept restricts acceptances (high precision, low false accepts) but increases verification frequency.
  * Low t_accept speeds up execution but allows unverified low-trust outputs to pass.
