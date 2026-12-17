import sys
sys.path.insert(0, "Datasets of previouspaper")
import json
from agents.dils_shield import DILSShieldMiddleware

class DummyClient:
    def generate(self, *args, **kwargs):
        return {"success": True, "content": '{"decision": "ACCEPT"}'}

dils = DILSShieldMiddleware(DummyClient())

with open("Datasets of previouspaper/raw_data/humaneval/selected_20.json", "r") as f:
    tasks = json.load(f)

# Baseline code for Task 4
b_code = """```python
def strange_sort_list(lst):
    if not lst:
        return []
    result = [min(lst)]
    lst.remove(min(lst))
    while lst:
        max_val = max(lst)
        lst.remove(max_val)
        result.append(max_val)
        if lst:
            min_val = min(lst)
            lst.remove(min_val)
            result.append(min_val)
    return result
```"""

class DummyWorker:
    def solve(self, q, feedback=None):
        return {"success": True, "content": "dummy"}

out = dils.execute_with_supervision(
    agent_id="code",
    worker_agent=DummyWorker(),
    query=tasks[3]["prompt"],
    context={"task_id": "HumanEval/70", "benchmark": "humaneval"},
    risk_level="HIGH",
    proposed_solution=b_code
)

print("Status:", out.get("verification_status"))
print("Calibrated confidence:", out.get("calibrated_confidence"))
print("Content matches baseline?", out.get("content") == b_code)
