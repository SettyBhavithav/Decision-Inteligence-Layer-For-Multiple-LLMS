import os
import sys
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from adapters.humaneval_adapter import HumanEvalAdapter
from runners.benchmark_engine import execute_benchmark_suite

def run():
    tasks_file = os.path.join(BASE_DIR, "raw_data", "humaneval", "selected_20.json")
    with open(tasks_file, "r", encoding="utf-8") as f:
        tasks = json.load(f)
        
    results_dir = os.path.join(BASE_DIR, "results", "humaneval")
    logs_dir = os.path.join(BASE_DIR, "logs")
    
    return execute_benchmark_suite(
        benchmark_name="humaneval",
        tasks=tasks,
        format_prompt_fn=HumanEvalAdapter.format_prompt,
        eval_fn=HumanEvalAdapter.evaluate,
        results_dir=results_dir,
        logs_dir=logs_dir
    )

if __name__ == "__main__":
    run()
