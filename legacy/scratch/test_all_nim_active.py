import os
from openai import OpenAI

nim_key = os.environ.get("NVIDIA_API_KEY_1", "")
client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key)

nim_candidates = [
    "meta/llama-3.2-11b-vision-instruct",
    "meta/muse-glimmer-30b",
    "nvidia/nemotron-3.5-lightning-30b-a3b",
    "nvidia/llama-3.1-nemoguard-8b-content-safety"
]

print("--- TESTING NVIDIA NIM UNLIMITED ENDPOINTS ---", flush=True)

for m in nim_candidates:
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Extract $82.42B and 18.19%."}],
            max_tokens=50,
            timeout=15.0
        )
        msg = res.choices[0].message.content
        print(f"ACTIVE: {m} -> Response: '{msg[:40]}...'")
    except Exception as e:
        print(f"FAILED: {m} -> Error: {e}")
