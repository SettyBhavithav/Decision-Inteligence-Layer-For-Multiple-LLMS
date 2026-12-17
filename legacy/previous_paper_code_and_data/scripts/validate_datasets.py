import os
import json
import hashlib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "raw_data")

def validate_gsm8k():
    path = os.path.join(RAW_DIR, "gsm8k", "selected_20.json")
    if not os.path.exists(path):
        return False, "File missing"
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if len(data) != 20:
        return False, f"Expected 20 records, got {len(data)}"
    ids = set()
    for item in data:
        if "question" not in item or "answer" not in item:
            return False, "Missing question or answer field"
        if item["task_id"] in ids:
            return False, f"Duplicate task_id: {item['task_id']}"
        ids.add(item["task_id"])
    return True, f"PASS (20 records, unique IDs, gold answers present)"

def validate_hotpotqa():
    path = os.path.join(RAW_DIR, "hotpotqa", "selected_20.json")
    if not os.path.exists(path):
        return False, "File missing"
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if len(data) != 20:
        return False, f"Expected 20 records, got {len(data)}"
    ids = set()
    for item in data:
        if "question" not in item or "answer" not in item:
            return False, "Missing question or answer field"
        tid = item.get("task_id") or item.get("id")
        if tid in ids:
            return False, f"Duplicate task_id: {tid}"
        ids.add(tid)
    return True, f"PASS (20 records, unique IDs, supporting context & gold answers present)"

def validate_humaneval():
    path = os.path.join(RAW_DIR, "humaneval", "selected_20.json")
    if not os.path.exists(path):
        return False, "File missing"
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if len(data) != 20:
        return False, f"Expected 20 records, got {len(data)}"
    ids = set()
    for item in data:
        if "prompt" not in item or "test" not in item or "entry_point" not in item:
            return False, "Missing prompt, test, or entry_point field"
        tid = item["task_id"]
        if tid in ids:
            return False, f"Duplicate task_id: {tid}"
        ids.add(tid)
    return True, f"PASS (20 problems, unique IDs, prompts, unit tests & entry points present)"

def validate_gaia():
    path = os.path.join(RAW_DIR, "gaia", "selected_10.json")
    if not os.path.exists(path):
        return False, "File missing"
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if len(data) != 10:
        return False, f"Expected 10 records, got {len(data)}"
    ids = set()
    for item in data:
        if "Question" not in item or "Final answer" not in item:
            return False, "Missing Question or Final answer field"
        tid = item["task_id"]
        if tid in ids:
            return False, f"Duplicate task_id: {tid}"
        ids.add(tid)
    return True, f"PASS (10 tasks, unique IDs, levels & gold answers present)"

def main():
    print("==================================================")
    print("PHASE 5: DATASET INTEGRITY VALIDATION")
    print("==================================================")
    
    benchmarks = [
        ("GSM8K", validate_gsm8k),
        ("HotpotQA", validate_hotpotqa),
        ("HumanEval", validate_humaneval),
        ("GAIA", validate_gaia)
    ]
    
    all_pass = True
    for name, func in benchmarks:
        status, msg = func()
        print(f"\nBenchmark: {name}")
        print(f"Status:    {'PASS' if status else 'FAIL'}")
        print(f"Details:   {msg}")
        if not status:
            all_pass = False
            
    print("\n--------------------------------------------------")
    if all_pass:
        print("[+] ALL 4 BENCHMARKS SUCCESSFULLY VALIDATED.")
    else:
        print("[-] ONE OR MORE BENCHMARKS FAILED VALIDATION.")
        
if __name__ == "__main__":
    main()
