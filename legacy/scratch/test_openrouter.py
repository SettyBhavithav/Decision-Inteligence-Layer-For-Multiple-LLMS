import os
import sys
from openai import OpenAI

keys = {
    "key1": os.environ.get("OPENROUTER_API_KEY_1", ""),
    "key2": os.environ.get("OPENROUTER_API_KEY_2", ""),
    "key3": os.environ.get("OPENROUTER_API_KEY_3", ""),
    "key4": os.environ.get("OPENROUTER_API_KEY_4", "")
}

candidates = [
    "meta-llama/llama-3.3-70b-instruct:free",
    "qwen/qwen-2.5-coder-32b-instruct:free",
    "mistralai/mistral-7b-instruct:free",
    "deepseek/deepseek-r1:free",
    "meta-llama/llama-3.1-8b-instruct:free"
]

print("--- TESTING CANDIDATES ---")
working_models = []

for idx, m in enumerate(candidates):
    k = list(keys.values())[idx % len(keys)]
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=k,
        timeout=15.0
    )
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        ans = res.choices[0].message.content.strip()
        print(f"SUCCESS -> Model: {m} | Key: key{idx+1} | Output: {ans}")
        working_models.append((m, k))
    except Exception as e:
        print(f"FAILED -> Model: {m} | Error: {e}")

print(f"\nTOTAL WORKING MODELS: {len(working_models)}")
