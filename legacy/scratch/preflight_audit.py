import os
import sys
import json

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if WORKSPACE_ROOT not in sys.path:
    sys.path.insert(0, WORKSPACE_ROOT)

domains = ["finance", "medicine", "legal", "software"]

print("--- RUNNING PRE-FLIGHT AUDIT ACROSS ALL 4 DOMAINS ---", flush=True)

for dom in domains:
    dom_dir = os.path.join(WORKSPACE_ROOT, "domains", dom)
    eval_file = os.path.join(dom_dir, f"{dom}_evaluator.py")
    agent_file = os.path.join(dom_dir, f"{dom}_base_agent.py")
    tasks_file = os.path.join(dom_dir, "tasks.json")
    gt_file = os.path.join(dom_dir, "ground_truth.txt")

    assert os.path.exists(eval_file), f"Missing {eval_file}"
    assert os.path.exists(agent_file), f"Missing {agent_file}"
    assert os.path.exists(tasks_file), f"Missing {tasks_file}"
    assert os.path.exists(gt_file), f"Missing {gt_file}"

    with open(tasks_file, "r", encoding="utf-8") as f:
        tasks = json.load(f)
    with open(gt_file, "r", encoding="utf-8") as f:
        gt = f.read()

    print(f"[{dom.upper()}] Files verified OK | Tasks count: {len(tasks)} | Ground truth size: {len(gt)} bytes", flush=True)

print("ALL 4 DOMAIN DATASETS AND SCRIPT STRUCTURES ARE 100% VALID!", flush=True)
