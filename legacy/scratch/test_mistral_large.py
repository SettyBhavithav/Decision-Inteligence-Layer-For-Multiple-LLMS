import os
import sys
import time
from openai import OpenAI

sys.stdout.reconfigure(encoding='utf-8')

PRIMARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_1", "")
client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=PRIMARY_NIM_KEY, timeout=15.0)

for m in ["google/gemma-3-12b-it", "meta/codellama-70b", "nvidia/nemotron-3-nano-30b-a3b"]:
    t0 = time.time()
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Respond with 'OK'"}],
            max_tokens=10
        )
        elapsed = round(time.time() - t0, 2)
        print(f"SUCCESS [{m}] in {elapsed}s: {res.choices[0].message.content.strip()}")
    except Exception as e:
        print(f"Error [{m}]: {e}")
