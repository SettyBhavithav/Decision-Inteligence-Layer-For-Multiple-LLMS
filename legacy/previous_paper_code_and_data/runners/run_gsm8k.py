import os
import sys
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from adapters.gsm8k_adapter import GSM8KAdapter
from runners.benchmark_engine import execute_benchmark_suite

def run():
    tasks_file = os.path.join(BASE_DIR, "raw_data", "gsm8k", "selected_20.json")
    with open(tasks_file, "r", encoding="utf-8") as f:
        tasks = json.load(f)
        
    results_dir = os.path.join(BASE_DIR, "results", "gsm8k")
    logs_dir = os.path.join(BASE_DIR, "logs")
    
    return execute_benchmark_suite(
        benchmark_name="gsm8k",
        tasks=tasks,
        format_prompt_fn=GSM8KAdapter.format_prompt,
        eval_fn=GSM8KAdapter.evaluate,
        results_dir=results_dir,
        logs_dir=logs_dir
    )

if __name__ == "__main__":
    run()
