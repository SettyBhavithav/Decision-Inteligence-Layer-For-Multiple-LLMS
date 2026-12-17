import os
import sys
import time
import json
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.abspath("."))

import agents.base_agent as ba
from agents.base_agent import client, CachedCompletionResponse

# Enforce real mode
ba.CURRENT_EXECUTION_MODE = "real"

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def send_live_request(req_id: int) -> dict:
    prompt = f"Stress test query #{req_id}. Output a short JSON summarizing a scientific concept."
    messages = [
        {"role": "system", "content": "You are a speed-test agent."},
        {"role": "user", "content": prompt}
    ]
    
    start = time.time()
    try:
        response = client.chat.completions.create(
            model="meta/llama-3.1-8b-instruct",
            messages=messages,
            temperature=0.7
        )
        duration = time.time() - start
        
        is_genuine = getattr(response, "is_genuine_model_response", False)
        fallback_served = getattr(response, "fallback_served", False)
        key_alias = getattr(response, "key_alias", "unknown")
        attempt_count = getattr(response, "attempt_count", 1)
        
        return {
            "req_id": req_id,
            "status": "SUCCESS",
            "duration_s": round(duration, 2),
            "is_genuine": is_genuine,
            "fallback_served": fallback_served,
            "key_alias": key_alias,
            "attempt_count": attempt_count
        }
    except Exception as e:
        duration = time.time() - start
        return {
            "req_id": req_id,
            "status": "EXHAUSTED_ERROR",
            "duration_s": round(duration, 2),
            "error": str(e),
            "is_genuine": True,
            "fallback_served": False
        }

def run_stress_test():
    total_requests = 25
    print(f"--- STARTING LIVE API STRESS TEST ({total_requests} Requests) ---")
    
    results = []
    # Send requests with high concurrency to force rate limits
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(send_live_request, i) for i in range(1, total_requests + 1)]
        for future in as_completed(futures):
            res = future.result()
            results.append(res)
            print(f"Req #{res['req_id']}: Status={res['status']} | Duration={res['duration_s']}s | Key={res.get('key_alias')} | Attempts={res.get('attempt_count')} | Genuine={res['is_genuine']}")

    # Verify telemetry file content
    telemetry_path = "experiments/api_telemetry_ledger.json"
    if os.path.exists(telemetry_path):
        with open(telemetry_path, "r", encoding="utf-8") as f:
            telemetry_data = json.load(f)
        print(f"\nTotal Telemetry Records Logged: {len(telemetry_data)}")
        print("Sample Telemetry Record:")
        print(json.dumps(telemetry_data[-1], indent=2))
        
    print(f"--- LIVE API STRESS TEST COMPLETE ---")

if __name__ == "__main__":
    run_stress_test()
