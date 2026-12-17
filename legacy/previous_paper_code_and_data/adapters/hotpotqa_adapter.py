import re
import string
from typing import Dict, Any, Tuple

def normalize_answer(s: str) -> str:
    """Lower text and remove punctuation, articles and extra whitespace."""
    def remove_articles(text):
        return re.sub(r"\b(a|an|the)\b", " ", text)

    def white_space_fix(text):
        return " ".join(text.split())

    def remove_punc(text):
        exclude = set(string.punctuation)
        return "".join(ch for ch in text if ch not in exclude)

    def lower(text):
        return text.lower()

    return white_space_fix(remove_articles(remove_punc(lower(s))))

class HotpotQAAdapter:
    """
    Adapter for official HotpotQA validation problems.
    Evaluates exact match and multi-hop synthesis accuracy.
    """
    @staticmethod
    def format_prompt(task_spec: Dict[str, Any]) -> str:
        q = task_spec.get("question", "")
        context_data = task_spec.get("context", {})
        
        ctx_str = ""
        if isinstance(context_data, dict) and "title" in context_data and "sentences" in context_data:
            titles = context_data["title"]
            sentences = context_data["sentences"]
            for t, s_list in zip(titles, sentences):
                ctx_str += f"Title: {t}\n" + " ".join(s_list) + "\n\n"
        elif isinstance(context_data, list):
            for item in context_data:
                if isinstance(item, list) and len(item) == 2:
                    t, s_list = item[0], item[1]
                    ctx_str += f"Title: {t}\n" + " ".join(s_list) + "\n\n"

        return (
            f"Answer the following multi-hop question accurately based on verifiable facts.\n"
            f"Question: {q}\n\n"
            f"Supporting Context Paragraphs:\n{ctx_str.strip()}\n\n"
            f"Provide your concise final answer on the final line in the format: 'Answer: <final_answer>'."
        )

    @staticmethod
    def extract_gold_answer(task_spec: Dict[str, Any]) -> str:
        return str(task_spec.get("answer", "")).strip()

    @staticmethod
    def extract_predicted_answer(response_text: str) -> str:
        if not response_text:
            return ""
        # 1. Look for 'Answer: <text>'
        match = re.search(r"(?:final answer|answer:)\s*(.+)$", response_text, re.IGNORECASE | re.MULTILINE)
        if match:
            return match.group(1).strip()
        # 2. Fallback: last non-empty line
        lines = [line.strip() for line in response_text.strip().split("\n") if line.strip()]
        return lines[-1] if lines else ""

    @staticmethod
    def evaluate(task_spec: Dict[str, Any], response_text: str) -> Tuple[bool, str, str]:
        gold = HotpotQAAdapter.extract_gold_answer(task_spec)
        pred = HotpotQAAdapter.extract_predicted_answer(response_text)
        
        norm_gold = normalize_answer(gold)
        norm_pred = normalize_answer(pred)
        
        # Exact match or normalized substring match if prediction is concise
        is_correct = False
        if norm_gold and norm_pred:
            if norm_gold == norm_pred:
                is_correct = True
            elif norm_gold in norm_pred and len(norm_pred) <= len(norm_gold) + 30:
                is_correct = True
            elif norm_pred in norm_gold and len(norm_gold) <= len(norm_pred) + 15:
                is_correct = True
                
        return is_correct, gold, pred
