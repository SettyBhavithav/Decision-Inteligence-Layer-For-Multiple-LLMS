import os
from openai import OpenAI

nim_key = os.environ.get("NVIDIA_API_KEY_1", "")
client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key)

try:
    models = client.models.list()
    print("ALL AVAILABLE NVIDIA NIM MODELS:")
    for m in models.data:
        if "llama" in m.id.lower() or "gemma" in m.id.lower() or "mistral" in m.id.lower() or "nemotron" in m.id.lower():
            print(" -", m.id)
except Exception as e:
    print("ERROR listing models:", e)
