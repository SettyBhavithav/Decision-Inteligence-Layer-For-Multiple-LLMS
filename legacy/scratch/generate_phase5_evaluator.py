import os
import shutil

base_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project"
final_dir = os.path.join(base_dir, "DILS_FINALIZATION")

# Create evaluation and corrected_code subdirs
os.makedirs(os.path.join(final_dir, "evaluation"), exist_ok=True)
os.makedirs(os.path.join(final_dir, "corrected_code"), exist_ok=True)

src_eval = os.path.join(base_dir, "evaluation", "strict_claim_evaluator.py")
dst_eval = os.path.join(final_dir, "evaluation", "claim_evaluator_final.py")
dst_corr = os.path.join(final_dir, "corrected_code", "claim_evaluator_final.py")

if os.path.exists(src_eval):
    shutil.copy(src_eval, dst_eval)
    shutil.copy(src_eval, dst_corr)

# Write EVALUATOR_METHODOLOGY.md
meth_path = os.path.join(final_dir, "audit", "EVALUATOR_METHODOLOGY.md")
meth_content = """# DILS Publication-Grade Claim Evaluator Methodology

**Audit Date:** September 1, 2026  
**Repository Path:** `c:/Users/setty/OneDrive/Desktop/Final Year Project`  
**Module:** `DILS_FINALIZATION/evaluation/claim_evaluator_final.py`  

---

## 1. Methodological Design & Claim-Binding Protocol

The final claim evaluator (`claim_evaluator_final.py`) replaces legacy substring matching (`if "82.42" in text`) with a **Claim-Bound Metric Evaluator**. For every required metric, it verifies:

1. **Entity / Metric Alias Match:** Locates metric aliases in text (e.g. `"revenue"`, `"op margin"`).
2. **Context Window Extraction:** Extracts numeric tokens within a $\\pm 100$-character window surrounding the metric alias.
3. **Numeric Tolerance Verification:** Validates numeric equality within a $2\\%$ relative tolerance or $0.05$ absolute tolerance.
4. **Format Invariance:** Supports equivalent representations (`82.42`, `$82.42B`, `82.42 billion`, `82.420`).

---

## 2. Decision Protocol & Categorization Matrix

For every claim, the evaluator returns one of four structured verdicts:
- **`SUPPORTED` / `CORRECT_BOUND`:** Metric alias and numeric value match within tolerance in proximity window.
- **`REFUTED` / `WRONG_VALUE_BOUND`:** Metric alias found, but extracted value fails tolerance check.
- **`UNSUPPORTED` / `MISSING_CLAIM`:** Metric alias or numeric value not found anywhere in text.
- **`AMBIGUOUS`:** Value present without clear metric binding.

---

## 3. Evaluation Formulas

- **Task Claim Coverage ($F_{\\text{claim}}$):**
  $$F_{\\text{claim}} = \\frac{\\text{Count of SUPPORTED Claims}}{\\text{Total Required Ground-Truth Claims}}$$

- **Strict Q1 Pass Rule ($A_{\\text{task}}$):**
  $$A_{\\text{task}} = \\begin{{cases}} 1.0 & \\text{{if }} F_{\\text{{claim}}} \\ge 0.75 \\\\ 0.0 & \\text{{if }} F_{\\text{{claim}}} < 0.75 \\end{{cases}}$$
"""

with open(meth_path, "w", encoding="utf-8") as f:
    f.write(meth_content)

print("PHASE 5 Complete. Evaluator methodology written to DILS_FINALIZATION/audit/EVALUATOR_METHODOLOGY.md.")
