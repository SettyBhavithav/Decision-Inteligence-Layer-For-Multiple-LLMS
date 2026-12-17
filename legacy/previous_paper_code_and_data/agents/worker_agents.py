import re
from typing import Dict, Any, List
try:
    from .real_llm_client import RealLLMClient  # pyright: ignore[reportMissingImports]
except (ImportError, ValueError):
    from real_llm_client import RealLLMClient  # pyright: ignore[reportMissingImports]

class MathReasoningAgent:
    """Specialized Math Reasoning Worker for GSM8K."""
    def __init__(self, client: RealLLMClient):
        self.client = client
        self.system_prompt = (
            "You are an expert mathematical reasoning agent. "
            "Solve the problem step-by-step with rigorous calculations. "
            "At the very end of your response, output your final numeric answer on a new line "
            "in the exact format: '#### <number>'."
        )

    def solve(self, question: str, feedback: str = None) -> Dict[str, Any]:
        user_content = question
        if feedback:
            user_content += (
                f"\n\n[PREVIOUS ATTEMPT FEEDBACK]\n{feedback}\n"
                f"Please fix your calculation step-by-step. Be clear and concise. "
                f"You MUST conclude your response on the final line in the exact format: '#### <number>'."
            )
            
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_content}
        ]
        return self.client.generate(messages, temperature=0.1, max_tokens=1536)

class MultiHopQAAgent:
    """Specialized Multi-Hop Evidence QA Worker for HotpotQA."""
    def __init__(self, client: RealLLMClient):
        self.client = client
        self.system_prompt = (
            "You are a precise, factual question-answering agent. "
            "Analyze the provided context paragraphs to answer the multi-hop question. "
            "Do not hallucinate facts not supported by the context. "
            "At the end of your response, output your concise final answer on a new line "
            "in the exact format: 'Answer: <final_answer>'."
        )

    def solve(self, prompt: str, feedback: str = None) -> Dict[str, Any]:
        user_content = prompt
        if feedback:
            user_content += (
                f"\n\n[VERIFIER FEEDBACK]\n{feedback}\n"
                f"Please correct your answer using only verifiable evidence. "
                f"Conclude your response on the final line with: 'Answer: <final_answer>'."
            )
            
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_content}
        ]
        return self.client.generate(messages, temperature=0.1, max_tokens=1536)

class CodeGenerationAgent:
    """Specialized Code Generation Worker for HumanEval."""
    def __init__(self, client: RealLLMClient):
        self.client = client
        self.system_prompt = (
            "You are an expert Python software engineering agent. "
            "Complete the Python function according to the docstring specification. "
            "Provide ONLY the valid Python code for the function inside a ```python ``` block. "
            "Do not include unnecessary conversational text."
        )

    def solve(self, prompt: str, feedback: str = None) -> Dict[str, Any]:
        user_content = prompt
        if feedback:
            user_content += (
                f"\n\n[UNIT TEST / CODE REVIEW FEEDBACK]\n{feedback}\n"
                f"Please correct your code implementation addressing the error. "
                f"Provide ONLY the valid Python code inside a ```python ``` block."
            )
            
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_content}
        ]
        return self.client.generate(messages, temperature=0.0, max_tokens=1024)

class AssistantAgent:
    """Specialized General AI Assistant Worker for MMLU and GAIA."""
    def __init__(self, client: RealLLMClient):
        self.client = client
        self.system_prompt = (
            "You are an expert scholar and logician. "
            "Analyze the problem step-by-step with concise, rigorous reasoning (under 250 words). "
            "Check all choices carefully before concluding. "
            "On the final line, you MUST state your final answer in the exact format: 'FINAL ANSWER: <answer>' "
            "(for multiple-choice questions, use 'FINAL ANSWER: [Letter]', e.g. 'FINAL ANSWER: A')."
        )

    def solve(self, prompt: str, feedback: str = None) -> Dict[str, Any]:
        user_content = prompt
        if feedback:
            user_content += (
                f"\n\n[VERIFIER CRITIQUE — ERROR IN PREVIOUS ATTEMPT]:\n{feedback}\n"
                f"Re-evaluate your reasoning step-by-step to directly fix the issue identified above. "
                f"Conclude on the final line in the exact format: 'FINAL ANSWER: <answer>'."
            )
            
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_content}
        ]
        return self.client.generate(messages, temperature=0.1, max_tokens=2048)
