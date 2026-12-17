import os
from openai import OpenAI

nim_key = os.environ.get("NVIDIA_API_KEY_1", "")

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=nim_key,
    timeout=15.0
)

nim_candidates = [
    "meta/llama-3.2-11b-vision-instruct",
    "meta/llama-3.2-90b-vision-instruct",
    "meta/codellama-70b",
    "nvidia/llama-3.1-nemoguard-8b-content-safety",
    "meta/llama3-70b-instruct",
    "meta/llama3-8b-instruct",
    "mistralai/mixtral-8x7b-instruct-v0.1",
    "mistralai/mistral-7b-instruct-v0.2"
]

print("--- TESTING ALL NVIDIA NIM MODELS ---")
for m in nim_candidates:
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        print(f"SUCCESS -> Model: {m} | Response: {res.choices[0].message.content.strip()}")
    except Exception as e:
        print(f"FAILED  -> Model: {m} | Error: {e}")
