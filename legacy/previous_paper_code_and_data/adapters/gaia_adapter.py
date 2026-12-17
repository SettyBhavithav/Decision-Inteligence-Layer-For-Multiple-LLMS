import re
from typing import Dict, Any, Tuple

class GAIAAdapter:
    """
    Adapter for official GAIA benchmark tasks.
    Evaluates assistant factual precision and handles tool capabilities.
    """
    @staticmethod
    def format_prompt(task_spec: Dict[str, Any]) -> str:
        q = task_spec.get("Question", "")
        lvl = task_spec.get("Level", 1)
        fname = task_spec.get("file_name", "")
        
        tool_note = f"\nAttached Reference File: {fname}" if fname else ""
        return (
            f"You are an expert AI assistant solving a complex task (Level {lvl}).\n"
            f"Solve the problem thoroughly.{tool_note}\n\n"
            f"Question:\n{q}\n\n"
            f"State your concise final answer on the final line in the format: 'FINAL ANSWER: <answer>'."
        )

    @staticmethod
    def is_supported(task_spec: Dict[str, Any]) -> Tuple[bool, str]:
        """Check if task requires unsupported external file modalities (e.g. mp3, pptx, pdb)."""
        fname = str(task_spec.get("file_name", "")).lower()
        if fname:
            unsupported_exts = [".mp3", ".pptx", ".pdb", ".docx", ".zip"]
            for ext in unsupported_exts:
                if fname.endswith(ext):
                    return False, f"UNSUPPORTED_CAPABILITY (Requires external file parser for {ext})"
        return True, "SUPPORTED"

    @staticmethod
    def extract_predicted_answer(response_text: str) -> str:
        if not response_text:
            return ""
        # 1. Match 'FINAL ANSWER: <text>'
        m = re.search(r"final answer:\s*(.+)$", response_text, re.IGNORECASE | re.MULTILINE)
        if m:
            return m.group(1).strip()
        # 2. Match last line
        lines = [l.strip() for l in response_text.strip().split("\n") if l.strip()]
        return lines[-1] if lines else ""

    @staticmethod
    def evaluate(task_spec: Dict[str, Any], response_text: str) -> Tuple[bool, str, str, str]:
        supported, reason = GAIAAdapter.is_supported(task_spec)
        if not supported:
            return False, str(task_spec.get("Final answer", "")), "", reason
            
        gold = str(task_spec.get("Final answer", "")).strip()
        pred = GAIAAdapter.extract_predicted_answer(response_text)
        
        # Check numerical equivalence
        try:
            gold_f = float(gold.replace(",", ""))
            pred_nums = re.findall(r"[-+]?\d*\.?\d+", pred.replace(",", ""))
            if pred_nums:
                pred_f = float(pred_nums[-1])
                if abs(gold_f - pred_f) < 1e-4:
                    return True, gold, pred, "SUCCESS"
        except (ValueError, TypeError):
            pass
            
        # Check normalized string equivalence
        norm_gold = gold.lower().strip()
        norm_pred = pred.lower().strip()
        is_correct = (norm_gold == norm_pred) or (norm_gold in norm_pred and len(norm_pred) <= len(norm_gold) + 15)
        
        status = "SUCCESS" if is_correct else "INCORRECT"
        return is_correct, gold, pred, status
