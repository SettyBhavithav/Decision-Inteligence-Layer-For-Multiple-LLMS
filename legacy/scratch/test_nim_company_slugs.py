import os
from openai import OpenAI

nim_key1 = os.environ.get("NVIDIA_API_KEY_1", "")
client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key1, timeout=15.0)

slugs = [
    ("Google", "google/paligemma"),
    ("Google", "google/gemma-2-27b-it"),
    ("DeepSeek", "deepseek-ai/deepseek-v3"),
    ("DeepSeek", "deepseek-ai/deepseek-r1"),
    ("Meta", "meta/llama-3.2-11b-vision-instruct"),
    ("NVIDIA", "nvidia/llama-3.1-nemoguard-8b-content-safety"),
    ("NVIDIA", "nvidia/nemotron-4-340b-instruct")
]

print("--- TESTING COMPANY SLUGS ---")
for co, s in slugs:
    try:
        res = client.chat.completions.create(
            model=s,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        print(f"SUCCESS -> Company: {co} | Model: {s} | Ans: {res.choices[0].message.content.strip()}")
    except Exception as e:
        print(f"FAILED  -> Company: {co} | Model: {s} | Error: {e}")
