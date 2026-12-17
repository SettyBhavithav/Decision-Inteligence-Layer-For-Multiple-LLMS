import json
import os

cache_path = "experiments/llm_cache.json"
if not os.path.exists(cache_path):
    print("Cache file does not exist.")
    exit(1)

with open(cache_path, "r", encoding="utf-8") as f:
    cache = json.load(f)

print(f"Total entries in cache: {len(cache)}")

models = {}
fallback_count = 0
for k, v in cache.items():
    model = v.get("model", "unknown")
    models[model] = models.get(model, 0) + 1
    
    # Check if fallback was triggered
    content = v.get("content", "")
    if "Fallback response due to API timeout" in content or "Request timed out." in content:
        fallback_count += 1

print("\nModel distribution in cache:")
for m, count in models.items():
    print(f"  {m}: {count}")

print(f"\nTotal fallback responses in cache: {fallback_count} ({fallback_count/len(cache):.1%} of cache)")
