import os
from openai import OpenAI

nim_key = os.environ.get("NVIDIA_API_KEY_1", "")
client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key)

models = [
    "nvidia/llama-3.1-nemoguard-8b-content-safety",
    "meta/llama-3.2-11b-vision-instruct",
    "nvidia/nemotron-3.5-lightning-30b-a3b"
]

for m in models:
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Please verify if 82.42 billion and 18.19 percent are correct."}],
            max_tokens=100
        )
        msg = res.choices[0].message.content
        print(f"Model: {m} -> Response: '{msg}'")
    except Exception as e:
        print(f"Model: {m} -> Error: {e}")
