import os
from openai import OpenAI

nim_key = os.environ.get("NVIDIA_API_KEY_1", "")
client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key)

try:
    res = client.chat.completions.create(
        model="google/gemma-4-31b-it",
        messages=[{"role": "user", "content": "What is the capital of France?"}],
        max_tokens=50
    )
    print("NVIDIA NIM GEMMA 31B RESPONSE:", res.choices[0].message.content)
except Exception as e:
    print("NVIDIA NIM GEMMA 31B ERROR:", e)
