import os
from openai import OpenAI

nim_key1 = os.environ.get("NVIDIA_API_KEY_1", "")

client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key1, timeout=15.0)

candidates = [
    "meta/llama-3.3-70b-instruct",
    "deepseek-ai/deepseek-r1",
    "qwen/qwen2.5-72b-instruct",
    "mistralai/mixtral-8x22b-instruct-v0.1",
    "nvidia/nemotron-4-340b-instruct",
    "meta/llama3-70b-instruct",
    "google/gemma-2-27b-it",
    "microsoft/phi-3-medium-4k-instruct"
]

print("--- TESTING MORE NVIDIA NIM CANDIDATES ---")
for m in candidates:
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        print(f"SUCCESS -> {m}: {res.choices[0].message.content.strip()}")
    except Exception as e:
        print(f"FAILED  -> {m}: {e}")
