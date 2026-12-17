# DILS Evaluator Methodology & Heuristics Audit

**Audit Date:** September 1, 2026  

---

## 1. Evaluator Design & Heuristics

The evaluation uses `evaluation/strict_claim_evaluator.py`, a claim-bound metric evaluator:
1. **Metric Alias Match:** Locates metric aliases in text (e.g. `"revenue"`, `"operating margin"`).
2. **Proximity Window Extraction:** Extracts numeric values within $\pm 100$ characters.
3. **Tolerance Check:** Validates equality within $2\%$ relative tolerance.
4. **Format Invariance:** Supports `$82.42B`, `82.42 billion`, `82.42`.
