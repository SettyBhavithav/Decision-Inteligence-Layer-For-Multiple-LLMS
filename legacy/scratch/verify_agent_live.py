import sys
sys.path.insert(0, "Datasets of previouspaper")
from agents.verification_agent import VerificationAgent
from agents.real_llm_client import RealLLMClient

client = RealLLMClient(model="meta/llama-3.2-11b-vision-instruct")
v = VerificationAgent(client)

# Test 1: Task with doctests - valid implementation
prompt_1 = 'def add(a: int, b: int) -> int:\n    """ Add numbers.\n    >>> add(1, 2)\n    3\n    >>> add(-1, 1)\n    0\n    """'
code_1 = "```python\ndef add(a: int, b: int) -> int:\n    return a + b\n```"
res1 = v.verify("humaneval", prompt_1, code_1)
print("Test 1 (Valid code):")
print("  Decision:", res1["decision"])
print("  Confidence:", res1["confidence"])
print("  Reason:", res1["reason"])

# Test 2: Task with doctests - buggy implementation
code_2 = "```python\ndef add(a: int, b: int) -> int:\n    return a - b\n```"
res2 = v.verify("humaneval", prompt_1, code_2)
print("Test 2 (Buggy code):")
print("  Decision:", res2["decision"])
print("  Confidence:", res2["confidence"])
print("  Reason:", res2["reason"])
