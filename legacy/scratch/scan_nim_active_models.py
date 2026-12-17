import os
import sys
from openai import OpenAI

sys.stdout.reconfigure(encoding='utf-8')

PRIMARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_1", "")

client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=PRIMARY_NIM_KEY)
models = client.models.list()

print("ALL ACTIVE MODELS ON YOUR NVIDIA NIM KEY:")
for m in models.data:
    if "meta" in m.id or "deepseek" in m.id or "qwen" in m.id or "mistral" in m.id or "gemma" in m.id or "nvidia" in m.id:
        print(f"  - {m.id}")