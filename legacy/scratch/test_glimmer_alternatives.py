import os
import sys
from openai import OpenAI

sys.stdout.reconfigure(encoding='utf-8')

PRIMARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_1", "")
SECONDARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_2", "")

candidates = [
    "deepseek-ai/deepseek-r1",
    "deepseek-ai/deepseek-v3",
    "deepseek-ai/deepseek-coder-6.7b-instruct",
    "meta/llama-3.1-70b-instruct"
]

def test_model(model_name):
    print(f"Testing model: {model_name}")
    for key in [PRIMARY_NIM_KEY, SECONDARY_NIM_KEY]:
        try:
            client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=key, timeout=10.0)
            res = client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": "Respond with 'OK'"}],
                max_tokens=10
            )
            if res and res.choices and res.choices[0].message and res.choices[0].message.content:
                print(f"  SUCCESS ({model_name}): {res.choices[0].message.content.strip()}")
                return True
        except Exception as e:
            print(f"  Error ({model_name}): {e}")
    return False

if __name__ == "__main__":
    for c in candidates:
        test_model(c)
