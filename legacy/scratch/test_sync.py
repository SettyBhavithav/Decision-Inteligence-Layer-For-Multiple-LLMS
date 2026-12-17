import sys
sys.path.insert(0, "Datasets of previouspaper")
from agents.verification_agent import VerificationAgent

class DummyClient:
    pass

v = VerificationAgent(DummyClient())

prompt_1 = '''def add(a: int, b: int) -> int:
    """ Add numbers.
    >>> add(1, 2)
    3
    >>> add(-1, 1)
    0
    """'''

code_ok = '''```python
def add(a: int, b: int) -> int:
    return a + b
```'''

code_bad = '''```python
def add(a: int, b: int) -> int:
    return a - b
```'''

res_ok = v.verify("humaneval", prompt_1, code_ok)
print("v.verify on OK code:")
print("  Decision:", res_ok["decision"])
print("  Confidence:", res_ok["confidence"])
print("  Reason:", res_ok["reason"])

res_bad = v.verify("humaneval", prompt_1, code_bad)
print("\nv.verify on Bad code:")
print("  Decision:", res_bad["decision"])
print("  Confidence:", res_bad["confidence"])
print("  Reason:", res_bad["reason"][:120])
