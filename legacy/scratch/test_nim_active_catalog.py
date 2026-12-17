import os
from openai import OpenAI

nim_key1 = os.environ.get("NVIDIA_API_KEY_1", "")
client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key1, timeout=15.0)

candidates = [
    "meta/llama-3.2-11b-vision-instruct",
    "meta/llama-3.2-90b-vision-instruct",
    "nvidia/llama-3.1-nemoguard-8b-content-safety",
    "meta/llama-3.1-8b-instruct",
    "meta/llama-3.1-70b-instruct",
    "nvidia/nemotron-mini-4b-instruct",
    "nvidia/neva-22b"
]

print("--- TESTING NIM CURRENT CATALOG ---")
active = []
for m in candidates:
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        ans = res.choices[0].message.content.strip()
        print(f"SUCCESS -> {m}: {ans}")
        active.append(m)
    except Exception as e:
        print(f"FAILED  -> {m}: {e}")

print(f"\nTOTAL ACTIVE NIM MODELS: {len(active)}")
for a in active:
    print(f" - {a}")
