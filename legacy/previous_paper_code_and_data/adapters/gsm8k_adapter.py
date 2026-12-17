import re
from typing import Dict, Any, Tuple

class GSM8KAdapter:
    """
    Adapter for official OpenAI GSM8K test problems.
    Evaluates exact numerical accuracy.
    """
    @staticmethod
    def format_prompt(task_spec: Dict[str, Any]) -> str:
        q = task_spec.get("question", "")
        return (
            f"Solve the following grade-school math problem step-by-step.\n"
            f"Provide clear, logical calculations. At the very end of your response, "
            f"state your final numeric answer clearly on the last line in the format: '#### <number>'.\n\n"
            f"Problem:\n{q}"
        )

    @staticmethod
    def extract_gold_answer(task_spec: Dict[str, Any]) -> str:
        raw_ans = task_spec.get("answer", "")
        if "####" in raw_ans:
            gold = raw_ans.split("####")[-1].strip().replace(",", "")
            return gold
        # Fallback: extract last number
        nums = re.findall(r"[-+]?\d*\.?\d+", raw_ans.replace(",", ""))
        return nums[-1] if nums else raw_ans.strip()

    @staticmethod
    def extract_predicted_answer(response_text: str) -> str:
        if not response_text:
            return ""
        # 1. Look for '#### <num>'
        match = re.search(r"####\s*([-\d\.,]+)", response_text)
        if match:
            return match.group(1).replace(",", "").strip()
            
        # 2. Look for 'The answer is <num>' or 'Final Answer: <num>'
        patterns = [
            r"(?:final answer|the answer is|answer:)\s*([-\d\.,]+)",
            r"=\s*([-\d\.,]+)\s*$",
        ]
        for p in patterns:
            m = re.search(p, response_text, re.IGNORECASE)
            if m:
                return m.group(1).replace(",", "").strip()
                
        # 3. Look for the last number in text
        nums = re.findall(r"[-+]?\d*\.?\d+", response_text.replace(",", ""))
        return nums[-1] if nums else ""

    @staticmethod
    def evaluate(task_spec: Dict[str, Any], response_text: str) -> Tuple[bool, str, str]:
        gold = GSM8KAdapter.extract_gold_answer(task_spec)
        pred = GSM8KAdapter.extract_predicted_answer(response_text)
        
        try:
            # Numerical equivalence (e.g. 18.0 == 18)
            gold_num = float(gold)
            pred_num = float(pred)
            is_correct = abs(gold_num - pred_num) < 1e-5
        except (ValueError, TypeError):
            is_correct = (gold.strip() == pred.strip()) and len(gold.strip()) > 0
            
        return is_correct, gold, pred
