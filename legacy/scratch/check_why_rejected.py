import sys
import json
sys.path.insert(0, "Datasets of previouspaper")

with open("Datasets of previouspaper/results/real_external_validation/homogeneous_llama11b/humaneval_baseline.json", "r") as f:
    base_data = json.load(f)
with open("Datasets of previouspaper/raw_data/humaneval/selected_20.json", "r") as f:
    raw_tasks = json.load(f)

from agents.verification_agent import VerificationAgent

class DummyClient:
    def generate(self, *args, **kwargs):
        return {"success": True, "content": '{"decision": "ACCEPT"}'}

v = VerificationAgent(DummyClient())

for idx in [3, 8, 10]:
    task = raw_tasks[idx]
    b = base_data[idx]
    pred = b["prediction"]
    res = v.verify("humaneval", task["prompt"], pred)
    print("=== Task " + str(idx+1) + " (" + b["task_id"] + ") ===")
    print("Decision:", res.get("decision"))
    print("Reason:\n", res.get("reason"))
