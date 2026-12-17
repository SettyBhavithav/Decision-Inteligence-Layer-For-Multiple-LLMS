import os
import sys
import time
from openai import OpenAI

sys.stdout.reconfigure(encoding='utf-8')

PRIMARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_1", "")

client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=PRIMARY_NIM_KEY, timeout=15.0)

candidates = [
    "meta/llama-3.2-11b-vision-instruct",
    "nvidia/nemotron-3.5-lightning-30b-a3b",
    "meta/llama-3.2-90b-vision-instruct"
]

for m in candidates:
    t0 = time.time()
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Analyze mRNA-4157 melanoma facts and reply 'Verified'"}],
            max_tokens=10
        )
        elapsed = round(time.time() - t0, 2)
        if res and res.choices:
            print(f"🟢 SUCCESS [{m}] in {elapsed}s: {res.choices[0].message.content.strip()}")
    except Exception as e:
        print(f"❌ Error [{m}]: {e}")
