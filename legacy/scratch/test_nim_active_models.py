import os
from openai import OpenAI

nim_key = os.environ.get("NVIDIA_API_KEY_1", "")
client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key)

models_to_test = [
    "meta/llama-3.2-11b-vision-instruct",
    "meta/llama-3.1-70b-instruct",
    "meta/llama3-70b-instruct",
    "nvidia/nemotron-3.5-lightning-30b-a3b",
    "nvidia/llama-3.1-nemoguard-8b-content-safety"
]

for m in models_to_test:
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=10
        )
        if res and res.choices and len(res.choices) > 0 and res.choices[0].message:
            print(f"ACTIVE: {m} -> {res.choices[0].message.content}")
        else:
            print(f"EMPTY: {m}")
    except Exception as e:
        print(f"FAILED: {m} -> {e}")
