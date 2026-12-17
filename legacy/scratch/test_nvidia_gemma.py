import os
import sys
import time
from openai import OpenAI

sys.stdout.reconfigure(encoding='utf-8')

PRIMARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_1", "")
client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=PRIMARY_NIM_KEY, timeout=10.0)

t0 = time.time()
try:
    res = client.chat.completions.create(
        model="google/gemma-4-31b-it",
        messages=[{"role": "user", "content": "Respond with 'OK'"}],
        max_tokens=10
    )
    elapsed = round(time.time() - t0, 2)
    print(f"🟢 SUCCESS NVIDIA NIM [google/gemma-4-31b-it] in {elapsed}s: {res.choices[0].message.content.strip()}")
except Exception as e:
    print(f"❌ Error NVIDIA NIM [google/gemma-4-31b-it]: {e}")
