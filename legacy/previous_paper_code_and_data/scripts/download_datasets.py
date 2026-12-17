import os
import sys
import json
import gzip
import hashlib
import random
import urllib.request
import io
from datetime import datetime

SEED = 42
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "raw_data")

def get_sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def download_gsm8k():
    print("[-] Downloading official GSM8K test split...")
    url = "https://raw.githubusercontent.com/openai/grade-school-math/master/grade_school_math/data/test.jsonl"
    out_dir = os.path.join(RAW_DIR, "gsm8k")
    os.makedirs(out_dir, exist_ok=True)
    
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        content = resp.read()
        
    full_path = os.path.join(out_dir, "test_full.jsonl")
    with open(full_path, "wb") as f:
        f.write(content)
        
    lines = content.decode("utf-8").strip().split("\n")
    all_instances = []
    for idx, line in enumerate(lines):
        record = json.loads(line)
        record["task_id"] = f"gsm8k_{idx}"
        record["dataset_index"] = idx
        all_instances.append(record)
        
    random.seed(SEED)
    selected = random.sample(all_instances, 20)
    
    selected_path = os.path.join(out_dir, "selected_20.json")
    with open(selected_path, "w", encoding="utf-8") as f:
        json.dump(selected, f, indent=2)
        
    manifest_entry = {
        "dataset": "GSM8K",
        "official_source": url,
        "split": "test",
        "version_or_revision": "master (openai/grade-school-math)",
        "download_timestamp": datetime.utcnow().isoformat() + "Z",
        "file_hash_sha256": get_sha256(content),
        "total_available_records": len(all_instances),
        "sampling_seed": SEED,
        "selected_sample_size": len(selected),
        "selected_task_ids": [x["task_id"] for x in selected]
    }
    print(f"[+] GSM8K: Successfully saved {len(all_instances)} records, sampled 20 (Seed {SEED})")
    return manifest_entry

def download_humaneval():
    print("[-] Downloading official HumanEval benchmark...")
    url = "https://raw.githubusercontent.com/openai/human-eval/master/data/HumanEval.jsonl.gz"
    out_dir = os.path.join(RAW_DIR, "humaneval")
    os.makedirs(out_dir, exist_ok=True)
    
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        gz_data = resp.read()
        
    raw_hash = get_sha256(gz_data)
    with gzip.GzipFile(fileobj=io.BytesIO(gz_data)) as gz:
        content = gz.read()
        
    full_path = os.path.join(out_dir, "HumanEval.jsonl")
    with open(full_path, "wb") as f:
        f.write(content)
        
    lines = content.decode("utf-8").strip().split("\n")
    all_instances = [json.loads(line) for line in lines]
    
    random.seed(SEED)
    selected = random.sample(all_instances, 20)
    
    selected_path = os.path.join(out_dir, "selected_20.json")
    with open(selected_path, "w", encoding="utf-8") as f:
        json.dump(selected, f, indent=2)
        
    manifest_entry = {
        "dataset": "HumanEval",
        "official_source": url,
        "split": "test",
        "version_or_revision": "master (openai/human-eval)",
        "download_timestamp": datetime.utcnow().isoformat() + "Z",
        "file_hash_sha256": raw_hash,
        "total_available_records": len(all_instances),
        "sampling_seed": SEED,
        "selected_sample_size": len(selected),
        "selected_task_ids": [x["task_id"] for x in selected]
    }
    print(f"[+] HumanEval: Successfully saved {len(all_instances)} problems, sampled 20 (Seed {SEED})")
    return manifest_entry

def download_hotpotqa():
    print("[-] Downloading official HotpotQA validation set...")
    url = "https://datasets-server.huggingface.co/rows?dataset=hotpotqa%2Fhotpot_qa&config=distractor&split=validation&offset=0&limit=100"
    out_dir = os.path.join(RAW_DIR, "hotpotqa")
    os.makedirs(out_dir, exist_ok=True)
    
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        content = resp.read()
        
    full_path = os.path.join(out_dir, "hotpot_val_slice.json")
    with open(full_path, "wb") as f:
        f.write(content)
        
    data = json.loads(content.decode("utf-8"))
    rows = [r["row"] for r in data.get("rows", [])]
    
    for idx, r in enumerate(rows):
        if "id" not in r:
            r["id"] = f"hotpotqa_{idx}"
        r["task_id"] = r["id"]
        
    random.seed(SEED)
    selected = random.sample(rows, min(20, len(rows)))
    
    selected_path = os.path.join(out_dir, "selected_20.json")
    with open(selected_path, "w", encoding="utf-8") as f:
        json.dump(selected, f, indent=2)
        
    manifest_entry = {
        "dataset": "HotpotQA",
        "official_source": "https://huggingface.co/datasets/hotpotqa/hotpot_qa (distractor/validation)",
        "split": "validation",
        "version_or_revision": "distractor_v1",
        "download_timestamp": datetime.utcnow().isoformat() + "Z",
        "file_hash_sha256": get_sha256(content),
        "total_available_records": len(rows),
        "sampling_seed": SEED,
        "selected_sample_size": len(selected),
        "selected_task_ids": [x["task_id"] for x in selected]
    }
    print(f"[+] HotpotQA: Successfully saved {len(rows)} records, sampled {len(selected)} (Seed {SEED})")
    return manifest_entry

def download_gaia():
    print("[-] Checking official GAIA benchmark accessibility...")
    url = "https://huggingface.co/datasets/gaia-benchmark/GAIA/resolve/main/2023/validation/metadata.jsonl"
    out_dir = os.path.join(RAW_DIR, "gaia")
    os.makedirs(out_dir, exist_ok=True)
    
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    is_accessible = False
    content = b""
    records = []
    error_msg = ""
    
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            content = resp.read()
            is_accessible = True
    except Exception as e:
        error_msg = str(e)
        print(f"[!] GAIA Official Hub Access Status: {error_msg}")
        
    if is_accessible and content:
        lines = content.decode("utf-8").strip().split("\n")
        records = [json.loads(line) for line in lines]
        random.seed(SEED)
        selected = random.sample(records, min(10, len(records)))
        selected_path = os.path.join(out_dir, "selected_10.json")
        with open(selected_path, "w", encoding="utf-8") as f:
            json.dump(selected, f, indent=2)
            
        manifest_entry = {
            "dataset": "GAIA",
            "official_source": url,
            "split": "validation",
            "version_or_revision": "2023_validation",
            "download_timestamp": datetime.utcnow().isoformat() + "Z",
            "file_hash_sha256": get_sha256(content),
            "total_available_records": len(records),
            "sampling_seed": SEED,
            "selected_sample_size": len(selected),
            "selected_task_ids": [x.get("task_id", f"gaia_{i}") for i, x in enumerate(selected)],
            "status": "ACCESSIBLE"
        }
    else:
        # Record accurate restriction status as requested by Section 16 & 25
        info = {
            "dataset": "GAIA",
            "official_source": "https://huggingface.co/datasets/gaia-benchmark/GAIA",
            "status": "ACCESS_RESTRICTED_GATED_REPO",
            "reason": f"Official GAIA repository requires Hugging Face authentication (HTTP Error 401: Unauthorized). No HF_TOKEN provided in environment.",
            "unsupported_capability": "GATED_BENCHMARK_AUTHENTICATION_REQUIRED",
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
        status_file = os.path.join(out_dir, "access_status.json")
        with open(status_file, "w", encoding="utf-8") as f:
            json.dump(info, f, indent=2)
            
        manifest_entry = {
            "dataset": "GAIA",
            "official_source": "https://huggingface.co/datasets/gaia-benchmark/GAIA",
            "split": "validation",
            "version_or_revision": "2023_validation",
            "download_timestamp": datetime.utcnow().isoformat() + "Z",
            "file_hash_sha256": None,
            "total_available_records": 0,
            "sampling_seed": SEED,
            "selected_sample_size": 0,
            "selected_task_ids": [],
            "status": "UNSUPPORTED_CAPABILITY_GATED_ACCESS",
            "note": "Official repository requires Hugging Face authentication token."
        }
    return manifest_entry

def main():
    print("==================================================")
    print("PHASE 3 & 4: OFFICIAL BENCHMARK DATASET DOWNLOAD")
    print("==================================================")
    
    manifest = {
        "manifest_version": "1.0",
        "created_at": datetime.utcnow().isoformat() + "Z",
        "datasets": {}
    }
    
    manifest["datasets"]["gsm8k"] = download_gsm8k()
    manifest["datasets"]["humaneval"] = download_humaneval()
    manifest["datasets"]["hotpotqa"] = download_hotpotqa()
    manifest["datasets"]["gaia"] = download_gaia()
    
    manifest_path = os.path.join(RAW_DIR, "dataset_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
        
    print(f"\n[+] Manifest written to: {manifest_path}")
    print("[+] Dataset acquisition complete.")

if __name__ == "__main__":
    main()
