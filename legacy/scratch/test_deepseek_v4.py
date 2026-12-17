import os
import sys
from openai import OpenAI

sys.stdout.reconfigure(encoding='utf-8')

PRIMARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_1", "")

client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=PRIMARY_NIM_KEY, timeout=10.0)

for m in ["deepseek-ai/deepseek-v4-pro-0813", "deepseek-ai/deepseek-v4-flash-0731"]:
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Respond with 'OK'"}],
            max_tokens=10
        )
        print(f"SUCCESS on NVIDIA NIM ({m}): {res.choices[0].message.content.strip()}")
    except Exception as e:
        print(f"Error ({m}): {e}")
