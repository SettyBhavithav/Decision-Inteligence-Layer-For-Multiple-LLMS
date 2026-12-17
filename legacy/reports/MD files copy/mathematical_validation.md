# Mathematical Formulation and Formal System Validation

This document provides a mathematically rigorous formalization of the Multi-LLM agentic collaboration framework. Every notation, equation, threshold, and routing decision represented herein is derived directly from the frozen codebase. Heuristic and empirical behaviors are explicitly identified as such, and no mathematical model contradicts the implemented software architecture.

---

## 1. Introduction
The Multi-LLM framework implements a Decision Intelligence Layer (DILS) to manage, calibrate, and orchestrate a multi-agent system executing hierarchical document generation tasks. Under fault injection and noisy model behaviors, the framework employs dynamic trust tracking, confidence calibration, decision-theoretic gating, adaptive routing, and failure attribution to maximize factual alignment and calibration accuracy.

This document formalizes the execution trajectory of the orchestrator and analyzes the theoretical and computational properties of its constituent mathematical engines.

---

## 2. Mathematical Notation

The following notation table summarizes the formal mathematical symbols used throughout this formulation, mapping them directly to their corresponding variables in the frozen implementation.

| Mathematical Notation | Implementation Variable | Module / Location | Description |
| :--- | :--- | :--- | :--- |
| T_i^(t) | `trust_score` | Trust Engine | Dynamic trust score of agent i at iteration step t. |
| T_initial | `initial_trust` | Trust Engine | Initial trust score assigned to all agents (default: 0.80). |
| eta_success | `eta_success` | Trust Engine | Learning rate for successful execution updates (0.15). |
| eta_failure | `eta_failure` | Trust Engine | Penalty rate for attributed failure updates (0.25). |
| eta_decay | `eta_decay` | Trust Engine | Decay rate applied to active peer agents during failure (0.02). |
| S_ver | `verification_score` | Trust Engine | Numerical score indicating factual verification rate. |
| S_qual | `quality_score` | Trust Engine | Numerical score indicating text quality check outcome. |
| R_hallucination | `hallucination_risk` | Trust Engine | Numerical score of estimated hallucination risk. |
| C_self^(t) | `self_conf` / `raw_conf` | Confidence Engine | Self-reported confidence score output by agent i at step t. |
| C_struct^(t) | `structural_conf` | Confidence Engine | Confidence derived from formatting and linguistic certainty. |
| C_calibrated^(t) | `calibrated_conf` | Confidence Engine | Platt-calibrated confidence score output by the Estimator. |
| S_reliability^(t) | `reliability_score` | Decision Engine | Product of trust and calibrated confidence at step t. |
| t_accept | `t_accept` | Decision Engine | Complexity-adjusted threshold for accepting an output. |
| t_verify | `t_verify` | Decision Engine | Complexity-adjusted threshold for sending output to verification. |
| theta_accept | `theta_accept` | Decision Engine | Baseline accept threshold parameter (default: 0.65). |
| theta_verify | `theta_verify` | Decision Engine | Baseline verification threshold parameter (default: 0.35). |
| CV | `comm_value` | Comm. Manager | Estimated value of message transmission. |
| L(a) | `likelihoods` | Failure Attribution | Pre-softmax likelihood score of agent a being the root cause. |
| P(a) | `confidences` | Failure Attribution | Softmax-normalized probability that agent a caused the failure. |

---

## 3. Formal System Model

### 3.1 Agents and Roles
Let A denote the set of specialized agent roles in the system:
A = {planner, research, writing, citation, reviewer, verification}

Each role a in A is bound to an agent instance Instance(a) inheriting from the abstract BaseAgent class defined in agents/base_agent.py.

### 3.2 Task Decomposition and Scheduling DAG
Given a user query Q, the PlannerAgent decomposes it into a set of subtasks:
S = {S_1, S_2, ..., S_K}

where each subtask S_k in S is represented as a tuple:
S_k = < id_k, description_k, role_k, D_k >

where role_k in A \ {planner} is the assigned agent role, and D_k (subset of S \ {S_k}) is the set of parent subtask dependency identifiers.

The scheduler, implemented as DynamicTaskScheduler, maintains the task execution state. Let T represent the set of finished subtask identifiers. A subtask S_k is ready for execution if and only if all dependencies are completed:
D_k is a subset of T

### 3.3 Execution Trajectory
An execution trajectory X is a chronological sequence of executed steps. The state at step t is recorded as a tuple:
X^(t) = < step, task_id, role, agent_name, response, C_self, C_struct, C_calibrated, T_i^(t), Decision >

### 3.4 Memory
The framework utilizes two memory spaces:
1. Short-Term Memory (M_short): Relational database table storing subtask states and execution decisions for the active execution run.
2. Long-Term Memory (M_long): Relational database tables recording completed conversations, failure attributions, and historical trust transitions.

---

## 4. Dynamic Trust Engine Mathematics

The trust score of each agent i is tracked dynamically within T_i in [0.0, 1.0], initialized at T_i^(0) = T_initial = 0.80. The TrustEngine provides two separate modes of mathematical updates: a pluggable calculator interface and legacy rule-based handlers.

### 4.1 Proposed Trust Calculator (EMA + Quadratic Penalty)
Implemented in trust_calculator.py, the proposed dynamic trust calculator evaluates agent execution using a composite quality metric penalizing hallucination quadratically.

1. **Composite Quality Metric (Q_composite)**:
   Given verification score S_ver in [0, 1], quality score S_qual in [0, 1], and hallucination risk R_hallucination in [0, 1]:
   Q_composite = max(0.0, min(1.0, w_ver * S_ver + w_qual * S_qual - w_risk * (R_hallucination^2)))
   
   where the weight parameters are fixed in the constructor as:
   w_ver = 0.6, w_qual = 0.4, w_risk = 0.2

2. **Exponential Moving Average (EMA) Update**:
   The trust score is updated using the learning rate parameter eta = 0.15 (learning_rate):
   T_i^(t+1) = (1 - eta) * T_i^(t) + eta * Q_composite

### 4.2 Legacy Rule-Based Trust Updates
During active pipeline execution in workflows/graph.py, the orchestrator triggers legacy update functions based on step outcomes.

1. **Success Update**:
   When an agent's step is successfully accepted (decision is ACCEPT), update_trust_on_success is called:
   T_i^(t+1) = max(0.0, min(1.0, T_i^(t) + eta_success * (1.0 - T_i^(t)) * w_contrib))
   
   where eta_success = 0.15 and the contribution weight is w_contrib = 1.0.

2. **Failure Update and Peer Decay**:
   When an execution step fails and the FailureAttribution engine attributes blame to agent i, update_trust_on_failure applies a penalty to the culprit and a minor decay to all active peers:
   * **Culprit Update**:
     T_i^(t+1) = max(0.0, min(1.0, T_i^(t) - eta_failure * T_i^(t)))
     where eta_failure = 0.25.
   * **Active Peer Decay**:
     For all other active roles j != i that participated in the workflow trajectory up to the failure step:
     T_j^(t+1) = max(0.0, min(1.0, T_j^(t) - eta_decay * T_j^(t)))
     where eta_decay = 0.02.

### 4.3 Pluggable Baselines
The TrustEngine implements two baseline calculators for comparative validation:
1. **Rule-Based Calculator**:
   T_i^(t+1) = max(0.0, min(1.0, T_i^(t) + 0.05))   if success
   T_i^(t+1) = max(0.0, min(1.0, T_i^(t) - 0.10))   if failure
2. **Bayesian Beta-Distribution Calculator**:
   Maps quality and verification scores to virtual success observations:
   r = S_ver * 0.8 + S_qual * 0.2
   p = (1 - r) * 1 (if not success, else 0)
   alpha_prior = 5.0 * T_i^(t)
   beta_prior = 5.0 * (1 - T_i^(t))
   T_i^(t+1) = (alpha_prior + r) / (alpha_prior + beta_prior + r + p)

---

## 5. Confidence Estimator Mathematics

Implemented in confidence_estimator.py, this module estimates and calibrates agent confidence.

### 5.1 Structural Confidence Formula (C_struct)
Linguistic structural confidence is computed heuristically by checking for uncertainty indicator words. Let W be the predefined set of uncertainty indicators:
W = {maybe, perhaps, not sure, unsure, likely, unlikely, hallucination, error, fail, possibly}

Let N_{words} represent the sum of occurrences of elements of W inside the lowercased agent output text (response concatenated with reasoning):
N_{words} = sum(1 for w in W if w is in text_lc)

The base structural score is calculated as:
S_base = 1.0 - 0.1 * N_{words}

If the response character length is less than 10, a length penalty is applied:
S_adj = S_base - 0.5 (if length(response) < 10, else 0)

The final structural confidence is bounded:
C_struct = max(0.0, min(1.0, S_adj))

### 5.2 Platt-Scaling Calibration Mapping (C_calibrated)
Given feature vector x = [C_self, C_struct, t_step, F_accum], where t_step is the current workflow step index, and F_accum is the total historical failures stored in long-term memory:

1. **Trained Mode**:
   When sufficient training data has been fitted (is_trained is True), calibration uses a fitted Scikit-Learn LogisticRegression model:
   C_calibrated = sigmoid(w * x + b) = 1 / (1 + exp(-(w * x + b)))
   
   where w is the coefficient weight vector of size 4, and b is the intercept.

2. **Fallback Mode**:
   If the calibrator has not been trained (is_trained is False), calibration falls back to a static linear model combined with a sigmoid activation function:
   z = 0.7 * C_self + 0.2 * C_struct - 0.05 * t_step - 0.1 * F_accum + 0.1
   C_calibrated = sigmoid(z) = 1 / (1 + exp(-z))

---

## 6. Decision Engine Mathematics

The DILS DecisionEngine governs execution gating.

### 6.1 Orchestrator Gating (make_decision)
Active during pipeline execution in decision_engine.py, the gating mechanism computes a reliability score:
S_reliability = T_i^(t) * C_calibrated

Threshold parameters are dynamically adjusted based on subtask complexity (low, medium, high):

* **Accept Threshold (t_accept)**:
  * High complexity: t_accept = min(0.95, theta_accept * 1.15) = 0.7475
  * Medium complexity: t_accept = theta_accept = 0.65
  * Low complexity: t_accept = max(0.40, theta_accept * 0.90) = 0.5850

* **Verification Threshold (t_verify)**:
  * High complexity: t_verify = min(0.70, theta_verify * 1.15) = 0.4025
  * Medium complexity: t_verify = theta_verify = 0.35
  * Low complexity: t_verify = max(0.20, theta_verify * 0.90) = 0.3150

The discrete decision gating rule is defined as:
* If S_reliability >= t_accept: Decision is ACCEPT
* If t_verify <= S_reliability < t_accept: Decision is VERIFY
* If S_reliability < t_verify: Decision is REJECT

### 6.2 Pluggable Proposed Decision Calculator
The strategy class ProposedDecisionCalculator computes a risk-calibrated utility metric:
U = T_i^(t) * C_calibrated * ((1 - R_hallucination)^2)

The decision strategy is mapped as:
* If U >= 0.75: Decision is ACCEPT
* If U in [0.50, 0.75) or (R_hallucination >= 0.10 and U >= 0.40): Decision is VERIFY
* If U in [0.30, 0.50) and R_hallucination < 0.30:
  * If n_attempts < N_max: Decision is RETRY
  * If n_attempts >= N_max: Decision is ESCALATE
* If R_hallucination >= 0.30: Decision is REGENERATE
* Otherwise: Decision is REJECT
where n_attempts is the current retry count and N_max = 3.

---

## 7. Adaptive Communication Manager Mathematics

The CommunicationManager filters redundant payloads, optimizes context size, and bypasses non-essential agent steps.

### 7.1 Orchestrator Bypass Routing Check (should_route)
During pipeline iteration, the orchestrator checks if a communication step can be safely bypassed:
* If bypass_enabled is False, the bypass check returns True (route).
* If bypass_enabled is True:
  S_reliability = 1.0 * T_i^(t)
  should_route = NOT (next_role in [citation, reviewer] and S_reliability > 0.88 and complexity != high)
  
  If this returns False, the scheduler skips executing that role entirely.

### 7.2 Adaptive Strategy Calculator (compute_adaptive)
In the pluggable routing engine, the value of communication (CV) is modeled as:
CV = T_i^(t) * C_calibrated * w_complexity

where the complexity weight is:
* w_complexity = 1.0 (if complexity = high)
* w_complexity = 0.6 (if complexity = medium)
* w_complexity = 0.3 (if complexity = low)

If the downstream decision is ACCEPT and CV < 0.40, the manager bypasses intermediate network nodes, returning the direct pathway [source, target]. Otherwise, it falls back to traversing edges in the communication topology.

---

## 8. Failure Attribution Mathematics

When an execution step fails (decision evaluates to REJECT or verification fails), the FailureAttribution engine traces the root cause.

### 8.1 Trajectory Blame Identification (Simulation Mode)
Under mock execution (is_simulation is True), the attribution is performed heuristically:
1. Iterate step-by-step through the trajectory list X.
2. The first step t where:
   step^(t)[simulated] is True and step^(t)[simulated_success] is False
   is identified as the culprit: culprit_role = step^(t)[role].
3. If no step satisfies this condition, the trajectory is searched in reverse order. The first step t where the role is not a verifying agent:
   step^(t)[role] not in {reviewer, verification, planner}
   is attributed the failure.

### 8.2 Proposed Softmax Root Cause Analyzer
In live-model execution, a categorization likelihood vector is mapped depending on the classified failure category. Let L(a) represent the pre-softmax likelihood assigned to agent role a in A_c, where A_c = {research, writing, citation, reviewer, verification, planner}:

* **Case 1: hallucination or verification failure**:
  L(research) = 2.50, L(writing) = 1.00, L(verification) = 0.30, others = 0.02
* **Case 2: citation failure**:
  L(citation) = 3.50, L(research) = 0.40, L(writing) = 0.10, others = 0.02
* **Case 3: unsupported failure**:
  L(research) = 3.00, L(writing) = 0.60, others = 0.02
* **Case 4: planning failure**:
  L(planner) = 3.50, L(research) = 0.20, others = 0.02
* **Default Fallback**:
  L(research) = 1.00, L(writing) = 0.80, others = 0.02

The attribution confidence probability distribution P(a) is computed using the softmax function:
P(a) = exp(L(a)) / sum(exp(L(j)) for j in A_c)

The agent role a* with the maximum confidence is selected:
a* = argmax_{a in A_c} P(a), with attribution confidence P(a*)

---

## 9. Complete System Formulation

The end-to-end execution flow of the orchestrator is formalizable as a state transition system. Let the state vector at step t be defined as S^(t) = < T^(t), H^(t), T_vec^(t), C_vec^(t) >, where T^(t) is the set of completed task IDs, H^(t) is the trajectory history ledger, T_vec^(t) is the vector of trust scores, and C_vec^(t) is the vector of calibrated confidence profiles.

The transition function F(S^(t), S_k) executes task S_k in S as follows:

```mermaid
graph TD
    Start([Execute Task S_k]) --> Trust[Fetch Trust T_i]
    Trust --> RouteCheck{should_route?}
    
    RouteCheck -- Bypass --> MarkComp[Mark S_k Completed]
    MarkComp --> End([Next Step t+1])
    
    RouteCheck -- Route --> LLM[Execute Agent LLM / Simulation]
    LLM --> Struct[Compute Structural Confidence C_struct]
    Struct --> Calib[Apply Platt Scaling / Fallback Sigmoid]
    Calib --> DecisionCheck{make_decision}
    
    DecisionCheck -- ACCEPT --> TrustUpSuccess[Update Trust: Success]
    TrustUpSuccess --> ResolveContext[Add Response to Context]
    ResolveContext --> MarkComp
    
    DecisionCheck -- VERIFY --> VerifyAgent[Activate Verification Agent]
    VerifyAgent --> VerifyCheck{Verification Passes?}
    
    VerifyCheck -- Yes --> TrustUpSuccess
    VerifyCheck -- No --> FailAttribute[Activate Failure Attribution Engine]
    
    DecisionCheck -- REJECT --> FailAttribute
    
    FailAttribute --> TrustUpFailure[Update Trust: Penalty & Peer Decay]
    TrustUpFailure --> RetryCheck{attempts < max_retries?}
    
    RetryCheck -- Yes --> IncrementAttempt[Increment Retry Count]
    IncrementAttempt --> LLM
    
    RetryCheck -- No --> Terminate([Execution Terminated: FAILED])
```

---

## 10. Computational Complexity

We analyze the asymptotic time complexity of each framework module directly from the implementations:

1. **Planner (PlannerAgent)**:
   Decomposes the query text of length |Q| using a linear template parse. The complexity is:
   O(|Q|)
2. **Specialized Generator Agents (ResearchAgent, WritingAgent, CitationAgent, ReviewerAgent)**:
   Under simulation mode, execution uses basic random distributions and string lookups: O(1). Under LLM execution, generating a prompt and parsing response is bounded by the context size N_ctx and completion tokens N_comp:
   O(N_ctx + N_comp)
3. **Verification Agent (VerificationAgent)**:
   Parses and checks claims. Under LLM mode, this is:
   O(N_ctx_verify + N_comp_verify)
4. **Dynamic Trust Engine (TrustEngine)**:
   Updating and writing to database maps are constant time operations:
   O(1)
5. **Confidence Estimator (ConfidenceEstimator)**:
   * *Structural confidence check*: Iterates over the uncertainty words list W (where |W| = 10) and checks for substring occurrence in text of length M. This is:
     O(M * |W|)
   * *Calibrator prediction*: Logistic regression dot product in R^4:
     O(1)
   * *Calibrator training*: Fitting logistic regression on historical dataset of size N:
     O(N)
6. **Decision Engine (DecisionEngine)**:
   Threshold comparison arithmetic:
   O(1)
7. **Communication Manager (CommunicationManager)**:
   * *Bypass routing checks*: Direct evaluation of the bypass inequality: O(1).
   * *Adaptive path selection*: Traversing the topology graph using a visited check over V <= 6 nodes and E <= 30 edges:
     O(V + E) = O(1)
8. **Failure Attribution Engine (FailureAttribution)**:
   * *Simulation mode*: Loops through trajectory of length H <= K * N_max (where K <= 5, N_max = 2 => H <= 10):
     O(H) = O(1)
   * *Proposed Softmax attribution*: Computes exponentials and normalizes over a fixed agent set of size |A_c| = 5:
     O(|A_c|) = O(1)
9. **Overall Framework Orchestrator Loop**:
   Let K be the number of subtasks in the decomposed query, and N_max be the maximum allowed retries per task (N_max = 2). The orchestrator loop runs at most K * (1 + N_max) iterations. Each iteration performs constant-time checks, confidence estimation of length M, and constant-time updates. The total execution time complexity is:
   O(K * M * |W|)

---

## 11. Theoretical Analysis

We evaluate the mathematical properties derived from the implementation. Where formal proofs are not mathematically established by the codebase, they are explicitly marked as such.

### 11.1 Boundedness
* **Property**: The trust scores T_i^(t) and calibrated confidence profiles C_calibrated^(t) are bounded within the unit interval.
* **Proof**:
  * In confidence_estimator.py, the fallback calibrator uses the sigmoid function sigma(z) = 1/(1+exp(-z)). Since exp(-z) > 0 for all z in R, we have sigma(z) in (0, 1) subset of [0, 1]. In trained mode, the Scikit-Learn predict_proba returns valid probabilities in [0, 1]. The structural confidence calculation bounds output using max(0.0, min(1.0, score)).
  * In trust_calculator.py and trust_engine.py, all trust scoring routines wrap results using bounding bounds: max(0.0, min(1.0, trust)). Hence, boundedness holds:
    For all i, t, T_i^(t) in [0, 1] and C_calibrated^(t) in [0, 1]

### 11.2 Monotonicity
* **Property**: The general trajectory of trust updates is not monotonic. However, under consecutive successful executions, trust increases monotonically toward 1.0. Under consecutive failures, trust decreases monotonically toward 0.0.
* **Proof**:
  * Under success, the update is:
    T_i^(t+1) = T_i^(t) + eta_success * (1.0 - T_i^(t))
    Since T_i^(t) <= 1.0, we have 1.0 - T_i^(t) >= 0. Because eta_success = 0.15 > 0, the change is:
    T_i^(t+1) - T_i^(t) = 0.15 * (1.0 - T_i^(t)) >= 0
    indicating monotonic increase.
  * Under attributed failure, the update is:
    T_i^(t+1) = T_i^(t) - eta_failure * T_i^(t)
    Since T_i^(t) >= 0.0 and eta_failure = 0.25 > 0, we have:
    T_i^(t+1) - T_i^(t) = -0.25 * T_i^(t) <= 0
    indicating monotonic decrease.

### 11.3 Lyapunov Stability Analysis
We perform a Lyapunov stability analysis to prove that the trust updating equations represent stable system dynamics.

* **Theorem 1 (Success Equilibrium Stability)**: The trust state T_i = 1.0 is an asymptotically stable equilibrium under continuous success updates.
  * *Proof*: Let the target state be T* = 1.0. Define a candidate Lyapunov function V(T_i^(t)) = (1.0 - T_i^(t))^2.
    * V(T_i^(t)) >= 0 for all T_i^(t) in [0, 1], and V(T_i^(t)) = 0 if and only if T_i^(t) = 1.0.
    * Let us compute the difference V(T_i^(t+1)) - V(T_i^(t)) under success updates:
      1.0 - T_i^(t+1) = 1.0 - [T_i^(t) + eta_success * (1.0 - T_i^(t))] = (1 - eta_success) * (1.0 - T_i^(t))
      Squaring both sides yields:
      V(T_i^(t+1)) = ((1 - eta_success)^2) * V(T_i^(t))
      Since eta_success = 0.15, we have (1 - eta_success)^2 = 0.85^2 = 0.7225 < 1. Thus:
      Delta V = V(T_i^(t+1)) - V(T_i^(t)) = -0.2775 * V(T_i^(t)) <= 0
      Since Delta V < 0 for all T_i^(t) != 1.0, the success equilibrium T* = 1.0 is globally asymptotically stable on the domain [0, 1].

* **Theorem 2 (Failure Equilibrium Stability)**: The trust state T_i = 0.0 is an asymptotically stable equilibrium under continuous failure updates.
  * *Proof*: Let the target state be T* = 0.0. Define a candidate Lyapunov function V(T_i^(t)) = (T_i^(t))^2.
    * V(T_i^(t)) >= 0 for all T_i^(t) in [0, 1], and V(T_i^(t)) = 0 if and only if T_i^(t) = 0.0.
    * Under failure updates:
      T_i^(t+1) = (1 - eta_failure) * T_i^(t)
      Squaring both sides yields:
      V(T_i^(t+1)) = ((1 - eta_failure)^2) * V(T_i^(t))
      Since eta_failure = 0.25, we have (1 - eta_failure)^2 = 0.75^2 = 0.5625 < 1. Thus:
      Delta V = V(T_i^(t+1)) - V(T_i^(t)) = -0.4375 * V(T_i^(t)) <= 0
      Since Delta V < 0 for all T_i^(t) != 0.0, the failure equilibrium T* = 0.0 is globally asymptotically stable on the domain [0, 1].

* **Theorem 3 (Proposed EMA Stability)**: Under constant composite execution quality Q_composite = Q*, the trust state T_i = Q* is asymptotically stable.
  * *Proof*: Define candidate Lyapunov function V(T_i^(t)) = (T_i^(t) - Q*)^2.
    * The update is T_i^(t+1) = (1 - eta) * T_i^(t) + eta * Q*, which can be rearranged as:
      T_i^(t+1) - Q* = (1 - eta) * (T_i^(t) - Q*)
      Squaring both sides:
      V(T_i^(t+1)) = ((1 - eta)^2) * V(T_i^(t))
      Since eta = 0.15 => (1 - eta)^2 = 0.7225 < 1, the difference is negative definite:
      Delta V = -0.2775 * V(T_i^(t)) <= 0
      which establishes asymptotic stability.

### 11.4 Robustness & Convergence
* **Robustness under Failure Injection**: *Not formally proven from the current implementation.* Robustness is demonstrated empirically in Phase A, where safety gating blocks faulty agents, but no analytical bounds are implemented in the code.
* **General Trajectory Convergence**: *Not formally proven from the current implementation.* General convergence is not guaranteed because trust scores fluctuate based on random failure injections and noisy model outputs.

---

## 12. Assumptions

The formal system depends on the following segregated assumptions:

### 12.1 Implementation Assumptions
* **Single Failure Culprit**: In simulation mode, the failure attribution assumes a single primary culprit role can be identified sequentially per step failure.
* **Fixed Active Role Graph**: The active roles sequence is assumed to fit inside the 6-agent static routing pipeline.

### 12.2 Experimental Assumptions
* **Independent Subtask Errors**: The simulation suite models agent execution success rates using independent Bernoulli trials, ignoring potential error propagation correlations.
* **Static Agent Success Rates**: The true capability of simulated agents is modeled as a stationary parameter (except during the degradation window).

### 12.3 Mathematical Assumptions
* **Platt scaling validity**: The system assumes the features x = [C_self, C_struct, t_step, F_accum] are linearly separable in the log-odds space of correctness for Logistic Regression fitting.

---

## 13. Mathematical Limitations

The following aspects represent mathematical limitations of the current framework:

1. **Heuristic Structural Confidence**:
   The computation of structural confidence C_struct relies on counting words in a static list W. It does not reflect semantic consistency or syntactic correctness in a generalized mathematical sense.
2. **Empirical Calibration Validity**:
   The Platt scaling calibration is dependent on the empirical quality of historical execution logs. If the log data is biased or small (N < 5), the calibrator is bypassed, and the system reverts to a heuristic fallback equation.
3. **Absence of Feedback Bounds**:
   There are no formal feedback control bounds preventing positive feedback loops where high trust artificially boosts accepted confidence, which in turn prevents verification and skips trust updates.

---

## 14. Summary of Mathematical Contributions

1. **Formalized Safety-Performance Gating**:
   Mathematically represents the trade-off between nominal completion rates and calibration accuracy via joint complexity thresholds t_accept and t_verify.
2. **Lyapunov Stability for Trust Updates**:
   Proves the stability of trust score updating rules as contraction mappings under success, failure, and EMA calculators.
3. **Platt-Scaled Agent Calibration**:
   Formulates the integration of self-reported confidence and formatting structures into calibrated probabilities of correctness.
