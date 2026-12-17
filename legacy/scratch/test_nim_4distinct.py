import os
import sys
from openai import OpenAI

nim_key1 = os.environ.get("NVIDIA_API_KEY_1", "")
nim_key2 = os.environ.get("NVIDIA_API_KEY_2", "")

clients = [
    OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key1, timeout=20.0),
    OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key2, timeout=20.0)
]

candidate_models = [
    "meta/llama-3.2-11b-vision-instruct",
    "nvidia/llama-3.1-nemoguard-8b-content-safety",
    "meta/llama-3.1-8b-instruct",
    "meta/llama-3.1-70b-instruct",
    "nvidia/nemotron-4-340b-instruct",
    "mistralai/mistral-7b-instruct-v0.3",
    "google/gemma-2-9b-it"
]

print("--- TESTING 4 DISTINCT NVIDIA NIM MODELS ---")
verified_distinct = []

for m in candidate_models:
    for idx, client in enumerate(clients):
        try:
            res = client.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": "Hi"}],
                max_tokens=10
            )
            print(f"SUCCESS -> Model: {m}")
            verified_distinct.append(m)
            break
        except Exception as e:
            pass

print(f"\nVERIFIED DISTINCT WORKING NIM MODELS ({len(verified_distinct)}):")
for vm in verified_distinct:
    print(f" - {vm}")
