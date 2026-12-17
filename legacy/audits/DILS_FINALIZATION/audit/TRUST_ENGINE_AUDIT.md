# DILS Dynamic Trust Engine Audit

**Audit Date:** September 1, 2026  
**Repository Path:** `c:/Users/setty/OneDrive/Desktop/Final Year Project`  
**Location:** `DILS_FINALIZATION/audit/TRUST_ENGINE_AUDIT.md`  

---

## 1. Mathematical Equations & Code Verification

- **Default Initial Trust:** $T_0 = 0.80$ (configurable to $0.50$).
- **Update Parameters:** $\eta_{\text{success}} = 0.15, \eta_{\text{failure}} = 0.25, \eta_{\text{decay}} = 0.02$.
- **Proposed EMA + Quadratic Penalty Update Equation:**

$$T_{t+1} = \text{clip}\left( (1 - \lambda) T_t + \lambda V_t - \gamma k^2 - \eta_{\text{decay}}, \, 0.0, \, 1.0 \right)$$
