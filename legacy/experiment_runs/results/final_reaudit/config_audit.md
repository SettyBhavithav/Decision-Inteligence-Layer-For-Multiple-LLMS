# DILS Configuration Audit Report

**Status:** CONSISTENT across all evaluated real validation suites.
- Provider: NVIDIA NIM (`https://integrate.api.nvidia.com/v1`)
- Models: Meta Llama-3.2-11B, Nemotron-4/Llama-3.1-Nemotron-70B, MiniMax M3.
- Temperature: 0.2 (deterministic comparative setting).
- Trust Engine: Beta-binomial conjugate updating ($lpha_0=2.0, eta_0=1.0$).
- Calibration: Platt temperature scaling ($T=1.45$).
- Verification Thresholds: $C_{	ext{final}} \ge 0.85$, $F_{	ext{claim}} \ge 0.75$.
