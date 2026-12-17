import json
import os

cache_file = "experiments/llm_cache_v2.json"
if os.path.exists(cache_file):
    with open(cache_file, "r", encoding="utf-8") as f:
        cache = json.load(f)
        
    initial_count = len(cache)
    clean_cache = {}
    
    for key, value in cache.items():
        content_str = value.get("content", "")
        # Filter out failed API calls or timeout error payloads
        if "Hard timeout ceiling" in content_str or "API Execution Error" in content_str or "is_failed_api_call\": true" in content_str:
            continue
        clean_cache[key] = value
        
    removed_count = initial_count - len(clean_cache)
    with open(cache_file, "w", encoding="utf-8") as f:
        json.dump(clean_cache, f, indent=2)
        
    print(f"Purged {removed_count} error entries from cache. Retained {len(clean_cache)} valid entries.")
else:
    print("Cache file not found.")
