import os
import sys
from openai import OpenAI

sys.stdout.reconfigure(encoding='utf-8')

PRIMARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_1", "")

c_nim = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=PRIMARY_NIM_KEY, timeout=10.0)

for m in ["meta/llama-3.2-90b-vision-instruct", "meta/llama-3.2-11b-vision-instruct", "nvidia/nemotron-3.5-lightning-30b-a3b"]:
    try:
        r = c_nim.chat.completions.create(model=m, messages=[{"role":"user","content":"hi"}], max_tokens=5)
        if r and r.choices:
            print(f"🟢 SUCCESS NIM [{m}]: {r.choices[0].message.content.strip()}")
    except Exception as e:
        print(f"❌ Error NIM [{m}]: {e}")
