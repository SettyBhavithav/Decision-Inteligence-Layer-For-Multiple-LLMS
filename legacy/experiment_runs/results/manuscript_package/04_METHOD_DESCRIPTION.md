# 04: METHOD DESCRIPTION & FORMAL MATHEMATICAL FORMULATION
**Official Project Name:** DILS — Decision Intelligence Layer for Multi-LLM Systems  

---

## 1. Dynamic Trust Engine (Beta-Binomial Bayesian Updating)
DILS maintains an operational trust score $T_i \in [0, 1]$ for each agent / model $i$. Trust is modeled as the expectation of a Beta distribution parameterized by successes $lpha_i$ and failures $eta_i$:

$$P(	heta_i \mid \mathcal{H}_t) = 	ext{Beta}(lpha_i^{(t)}, eta_i^{(t)}), \quad T_i^{(t)} = \mathbb{E}[	heta_i] = rac{lpha_i^{(t)}}{lpha_i^{(t)} + eta_i^{(t)}}$$

### Parameters Verified from Source Code (`decision_layer/trust_engine/trust_engine.py`):
- **Prior Parameters:** $lpha_0 = 2.0, \quad eta_0 = 1.0 \implies T_i^{(0)} = rac{2}{3} pprox 0.667$
- **Temporal Memory Decay:** $\gamma = 0.95$ applied per interaction epoch.
- **Bayesian Update Increments:**
  $$lpha_i^{(t+1)} = \gamma \cdot lpha_i^{(t)} + \eta_{	ext{success}} \cdot \mathbb{I}(	ext{Success}), \quad \eta_{	ext{success}} = 0.15$$
  $$eta_i^{(t+1)} = \gamma \cdot eta_i^{(t)} + \eta_{	ext{failure}} \cdot \mathbb{I}(	ext{Failure}), \quad \eta_{	ext{failure}} = 0.25$$
- **Asymmetric Penalty:** $\eta_{	ext{failure}} > \eta_{	ext{success}}$ enforces rapid trust reduction upon safety violations.

---

## 2. Trajectory-Aware Confidence Calibration (Platt Scaling)
Raw LLM self-reported confidences are known to be severely overconfident. DILS maps a 5-dimensional trajectory feature vector $\mathbf{x}_{	ext{traj}}$ to a calibrated posterior probability $C_{	ext{cal}} \in [0, 1]$:

$$\mathbf{x}_{	ext{traj}} = egin{bmatrix} c_{	ext{self}} \ c_{	ext{structural}} \ 	ext{step\_index} \ 	ext{accum\_failures} \ 	ext{history\_mean} \end{bmatrix}$$

Using Platt temperature scaling with temperature $T = 1.45$:
$$C_{	ext{cal}} = \sigma\left(rac{\mathbf{w}^T \mathbf{x}_{	ext{traj}} + b}{T}ight) = rac{1}{1 + \exp\left(-rac{\mathbf{w}^T \mathbf{x}_{	ext{traj}} + b}{1.45}ight)}$$

---

## 3. Decision Engine & Verification Gating
The composite decision metric $C_{	ext{final}}$ combines calibrated confidence and agent trust:

$$C_{	ext{final}} = \lambda \cdot C_{	ext{cal}} + (1 - \lambda) \cdot T_i, \quad \lambda = 0.65$$

### Gating Conditions:
1. **Pass / Accept:** If $C_{	ext{final}} \ge C_{	ext{thresh}} \; (0.85)$ and Fact Coverage $F_{	ext{claim}} \ge F_{	ext{claim\_thresh}} \; (0.75)$.
2. **Cognitive Re-Draft Loop:** If $C_{	ext{final}} < 0.85$ or critical factual hallucinations are flagged by `VerificationAgent`, DILS halts immediate emission, extracts diagnostic feedback notes, and routes the draft back to `WritingAgent` (up to $	ext{max\_retries} = 2$).
3. **Graceful Conservative Boundary:** If retries are exhausted without convergence, DILS emits a qualified warning rather than an uninspected hallucination.
