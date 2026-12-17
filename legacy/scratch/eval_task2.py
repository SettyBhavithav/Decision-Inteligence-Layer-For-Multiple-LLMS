import sys
sys.path.insert(0, "Datasets of previouspaper")
import json
from adapters.humaneval_adapter import HumanEvalAdapter

with open("Datasets of previouspaper/raw_data/humaneval/selected_20.json", "r") as f:
    tasks = json.load(f)

t2 = tasks[1]
adapter = HumanEvalAdapter()
pred2 = """```python
def concatenate(strings: List[str]) -> str:
    return ''.join(strings)
```"""

eval_res = adapter.evaluate_task(t2, pred2)
print("Eval res:", eval_res)
