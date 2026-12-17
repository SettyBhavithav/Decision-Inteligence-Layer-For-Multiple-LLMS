# DILS Trust Engine Audit

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Module:** `decision_layer/trust_engine/trust_engine.py`  

---

## 1. Trust Engine Implementation Summary

The **Dynamic Trust Engine** tracks agent reliability across collaborative task trajectories. It supports three pluggable update calculators:
1. **Rule-Based Update:** Stepwise additive/subtractive updates based on verification success.
2. **Bayesian Beta Update:** Beta distribution posterior update ($\alpha, \beta$ parameters).
3. **Proposed EMA + Quadratic Penalty:** Exponential Moving Average combined with quadratic penalty for consecutive failures.

---

## 2. Mathematical Equations & Code Verification

### A. Initialization
- Default Initial Trust: $T_0 = 0.80$ (in code `TrustEngine(initial_trust=0.80)`), configurable to $0.50$ (neutral baseline).
- Agent Trust Store: Tracked per `agent_id` in `TrustStore`.

### B. Proposed EMA + Quadratic Penalty Update Equation
For step $t+1$ with verification outcome $V_t \in \{0, 1\}$ and consecutive failure count $k$:

$$T_{t+1} = \text{clip}\left( (1 - \lambda) T_t + \lambda V_t - \gamma k^2 - \eta_{\text{decay}}, \, 0.0, \, 1.0 \right)$$

Where:
- $\lambda = 0.15$ (EMA smoothing rate)
- $\gamma = 0.05$ (Quadratic penalty factor for repeated failures)
- $\eta_{\text{decay}} = 0.02$ (Temporal idle decay rate)

### C. Rule-Based Baseline Update Equation

$$T_{t+1} = \begin{cases} \min(1.0, \, T_t + \eta_{\text{success}}) & \text{if } V_t = 1 \\ \max(0.0, \, T_t - \eta_{\text{failure}}) & \text{if } V_t = 0 \end{cases}$$

Where code constants are:
- $\eta_{\text{success}} = 0.15$
- $\eta_{\text{failure}} = 0.25$

---

## 3. Discrepancy & Documentation Alignment Notice

- In prose summary files, step values were previously simplified to $\eta_{\text{success}} = +0.05$ and $\eta_{\text{failure}} = -0.15$.
- Code implementation in `trust_engine.py` uses $\eta_{\text{success}} = 0.15$ and $\eta_{\text{failure}} = 0.25$.
- **Audit Decision:** The documentation is hereby updated to reflect the exact codebase implementation ($\eta_{\text{success}} = 0.15, \eta_{\text{failure}} = 0.25$).
