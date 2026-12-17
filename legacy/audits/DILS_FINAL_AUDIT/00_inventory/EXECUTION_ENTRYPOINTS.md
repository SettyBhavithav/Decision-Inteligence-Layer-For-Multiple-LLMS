# DILS Execution Entrypoints

**Location:** `DILS_FINAL_AUDIT/00_inventory/EXECUTION_ENTRYPOINTS.md`  

---

1. **Domain Evaluation Entrypoints:**
   - `.venv\Scripts\python domains/finance/finance_evaluator.py`
   - `.venv\Scripts\python domains/medicine/medicine_evaluator.py`
   - `.venv\Scripts\python domains/legal/legal_evaluator.py`
   - `.venv\Scripts\python domains/software/software_evaluator.py`

2. **Single Source of Truth Results Entrypoint:**
   - `.venv\Scripts\python evaluation/generate_final_results.py`

3. **Results Validation Entrypoint:**
   - `.venv\Scripts\python evaluation/validate_final_results.py`
