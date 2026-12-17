# Threats to Validity & Limitations Audit

**Audit Date:** September 1, 2026  
**Repository Path:** `c:\Users\setty\OneDrive\Desktop\Final Year Project`  
**Module:** `AUDIT/THREATS_TO_VALIDITY.md`  

---

## 1. Internal Validity Threats

1. **Evaluator String-Matching Constraints:** Although `strict_claim_evaluator.py` enforces metric alias and numeric context window proximity ($\pm 100$ characters), complex syntactic rephrasing without explicit metric keywords could cause false negative evaluations.
2. **LLM Nondeterminism & API Latency:** Live completions called via OpenRouter and NVIDIA NIM APIs exhibit slight variance despite temperature $T=0.2$. Network rate limits (HTTP 429) required exponential backoff retries.

---

## 2. External Validity & Generalization Threats

1. **Benchmark Sample Size ($N=20$ Tasks):** Evaluated across 20 curated technical tasks (5 per domain). While sufficient for statistically significant proof-of-concept verification ($p = 0.0044$), larger benchmarks ($N \ge 100$) are required for broad industrial generalization.
2. **Domain Selection Bias:** The benchmark targets four specific technical domains (Finance, Bio-Medicine, Legal, Software Engineering). Results may not transfer directly to open-ended creative writing or unstructured dialogue tasks.

---

## 3. Construct Validity Threats

1. **Calibration Sample Size ($N=80$ Runs):** Expected Calibration Error ($ECE = 0.0500$) is computed over 80 execution runs across 5 confidence bins. Additional samples in lower confidence bins ($[0.0, 0.6]$) would strengthen Platt scaling calibration density.
2. **Attribution Metric Independence:** Failure Attribution (FAE) relies on Verifier Agent feedback logs, which may inherit underlying LLM reasoning biases.
