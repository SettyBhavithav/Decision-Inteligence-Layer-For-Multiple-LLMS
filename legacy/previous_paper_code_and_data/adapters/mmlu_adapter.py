import re
from typing import Dict, Any, Tuple

class MMLUAdapter:
    """
    Adapter for official MMLU (Massive Multitask Language Understanding) benchmark tasks.
    Evaluates multi-disciplinary reasoning and multiple-choice decision making.
    """
    @staticmethod
    def format_prompt(task_spec: Dict[str, Any]) -> str:
        q = task_spec.get("formatted_question")
        if not q:
            raw_q = task_spec.get("question", "")
            choices = task_spec.get("choices", [])
            letters = ["A", "B", "C", "D"]
            c_str = "\n".join([f"{letters[i]}. {c}" for i, c in enumerate(choices[:4])])
            q = f"{raw_q}\n\n{c_str}"
            
        subj = task_spec.get("subject", "General Knowledge")
        return (
            f"You are an expert scholar and logician answering a multiple-choice question in {subj}.\n"
            f"Carefully analyze the problem, evaluate each choice, eliminate incorrect options, and derive the correct answer.\n\n"
            f"Question:\n{q}\n\n"
            f"State your final chosen option on the final line in the format: 'FINAL ANSWER: [Letter]' (e.g. 'FINAL ANSWER: A')."
        )

    @staticmethod
    def extract_predicted_answer(response_text: str) -> str:
        if not response_text:
            return ""
            
        # 1. Look for 'FINAL ANSWER: [A-D]'
        m = re.search(r"final answer:\s*\(?([A-D])\)?", response_text, re.IGNORECASE | re.MULTILINE)
        if m:
            return m.group(1).upper()
            
        # 2. Look for 'The correct answer is (A|B|C|D)'
        m = re.search(r"(?:correct answer is|answer is|option|choice)\s*[:\*\s]*\(?([A-D])\)?", response_text, re.IGNORECASE)
        if m:
            return m.group(1).upper()
            
        # 3. Look for standalone letters at the end of text
        lines = [l.strip() for l in response_text.strip().split("\n") if l.strip()]
        if lines:
            last_line = lines[-1]
            m_last = re.search(r"\b([A-D])\b", last_line, re.IGNORECASE)
            if m_last:
                return m_last.group(1).upper()
                
        return ""

    @staticmethod
    def evaluate(task_spec: Dict[str, Any], response_text: str) -> Tuple[bool, str, str, str]:
        gold = str(task_spec.get("gold_answer", "")).strip().upper()
        pred = MMLUAdapter.extract_predicted_answer(response_text)
        
        is_correct = (pred == gold) if pred and gold else False
        status = "SUCCESS" if is_correct else "INCORRECT"
        return is_correct, gold, pred, status
