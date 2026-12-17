import os
import time
from openai import OpenAI

# 1. Test NVIDIA NIM Key
nim_client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.environ.get("NVIDIA_API_KEY_1", ""),
    timeout=20.0
)

# 2. Test OpenRouter Keys
keys = [
    ("gemma", os.environ.get("OPENROUTER_API_KEY_1", "")),
    ("llama90", os.environ.get("OPENROUTER_API_KEY_2", "")),
    ("glm", os.environ.get("OPENROUTER_API_KEY_3", "")),
    ("codellama", os.environ.get("OPENROUTER_API_KEY_4", ""))
]

print("--- TESTING NIM ENDPOINTS ---")
for m in ["meta/llama-3.2-11b-vision-instruct", "meta/llama-3.2-90b-vision-instruct", "meta/codellama-70b"]:
    try:
        res = nim_client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        print(f"NIM {m}: SUCCESS -> {res.choices[0].message.content.strip()}")
    except Exception as e:
        print(f"NIM {m}: FAILED -> {e}")

print("\n--- TESTING OPENROUTER ENDPOINTS ---")
for label, k in keys:
    or_client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=k,
        timeout=20.0
    )
    for m in ["google/gemma-2-9b-it:free", "meta-llama/llama-3.3-70b-instruct:free", "mistralai/mistral-7b-instruct:free", "qwen/qwen-2.5-coder-32b-instruct:free"]:
        try:
            res = or_client.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": "Hi"}],
                max_tokens=10
            )
            print(f"OpenRouter [{label}] {m}: SUCCESS -> {res.choices[0].message.content.strip()}")
            break
        except Exception as e:
            print(f"OpenRouter [{label}] {m}: FAILED -> {e}")
