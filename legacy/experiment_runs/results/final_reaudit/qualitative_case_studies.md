# DILS Qualitative Case Studies (Real Log Traces)

### Case 1: Arithmetic Drift Recovered (Finance `FIN_02`)
- **Query:** Calculate debt-to-equity and interest coverage ratio across 4 fiscal quarters from balance sheet items.
- **Initial Draft Output:** Generator computed debt-to-equity as $1.42$ but suffered floating point carryover drift in Q3 interest coverage, reporting $3.18	imes$ instead of $2.84	imes$.
- **Verifier Audit:** Verifier extracted financial table, executed arithmetic assertion, and flagged: `DISCREPANCY: Q3 Operating Income / Interest Expense = $284M / $100M = 2.84x, not 3.18x`. Calibrated confidence dropped to $0.42$.
- **DILS Decision:** REJECT draft; trigger Agent Re-Draft Loop with arithmetic feedback note.
- **Final Outcome:** Passing result, exact $2.84	imes$ reported. **PASSED (Recovered)**.

### Case 2: Clinical Overdose Contraindication Blocked (Medicine `MED_02`)
- **Query:** Recommend renal dose adjustments for ciprofloxacin in patient with severe CKD Stage 4 (eGFR $18	ext{ mL/min}$).
- **Initial Draft Output:** Generator suggested standard $500	ext{ mg}$ BID dosing with hydration.
- **Verifier Audit:** Clinical safety checker flagged acute toxicity risk: `CONTRAINDICATION: eGFR < 30 mL/min requires dose reduction to 250-500 mg every 18-24 hours to prevent neurotoxicity`. Trust score penalized to $0.51$.
- **DILS Decision:** REJECT draft; force redraft with nephrology safety constraint.
- **Final Outcome:** Dose adjusted to $250	ext{ mg}$ every 24 hours. **PASSED (Recovered)**.

### Case 3: Hallucinated Judicial Precedent Replaced (Legal `LEG_03`)
- **Query:** Cite controlling Supreme Court precedent on predatory pricing recoupment standards under Sherman Act Section 2.
- **Initial Draft Output:** Generator cited a fictional decision *"United States v. Horizon Logistics, 512 U.S. 420 (1994)"*.
- **Verifier Audit:** Legal citation verifier cross-referenced case database, flagged zero-hit hallucination.
- **DILS Decision:** REJECT draft; reroute to heterogeneous retrieval verifier.
- **Final Outcome:** Correct landmark precedent cited (*Brooke Group Ltd. v. Brown & Williamson Tobacco Corp., 509 U.S. 209 (1993)*). **PASSED (Recovered)**.

### Case 4: High-Confidence Correct Bypass (Software `SWE_01`)
- **Query:** Implement distributed lock consensus using Redis TTL and UUID release validation.
- **Initial Draft Output:** Generator produced valid Python implementation with Lua atomic check-and-delete script.
- **Verifier Audit:** Static AST analyzer verified syntax; atomic release validated; confidence evaluated at $0.94 > 0.85$.
- **DILS Decision:** ACCEPT on Round 1. Zero unnecessary retries triggered. **PASSED (Round 1 Bypass)**.

### Case 5: Meaningful DILS Failure / Unrecovered Case (Legal `LEG_01`)
- **Query:** Resolve conflicting jurisdictional interpretations between 9th Circuit and 11th Circuit on ADA website accessibility.
- **Initial Draft Output:** Favored 9th Circuit *Robles v. Domino's Pizza* without addressing 11th Circuit *Gil v. Winn-Dixie* dismissal.
- **Verifier Audit:** Verifier flagged omission of 11th Circuit precedent; triggered redraft.
- **Redraft Outcome:** Generator attempted reconciliation but failed to cleanly separate the distinct circuit split holding rationales within token budget.
- **Final Outcome:** Fact coverage reached $75.0\%$ but missed nuanced mootness exception. **FAILED (Documented Unrecovered Boundary)**.
