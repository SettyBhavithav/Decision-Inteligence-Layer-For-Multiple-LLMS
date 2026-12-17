import os
from openai import OpenAI

nim_key1 = os.environ.get("NVIDIA_API_KEY_1", "")

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=nim_key1,
    timeout=20.0
)

multi_company_candidates = [
    ("Google Gemma", "google/gemma-4-31b-it"),
    ("OpenAI GPT-OSS", "openai/gpt-oss-120b"),
    ("DeepSeek V4", "deepseek-ai/deepseek-v4-flash-0731"),
    ("Moonshot Kimi", "moonshotai/kimi-k3"),
    ("NVIDIA Nemotron", "nvidia/nemotron-3.5-lightning-30b-a3b"),
    ("Meta Muse Glimmer", "meta/muse-glimmer-30b"),
    ("Meta Llama 11B", "meta/llama-3.2-11b-vision-instruct"),
    ("NVIDIA Safety Guard", "nvidia/llama-3.1-nemoguard-8b-content-safety")
]

print("--- TESTING MULTI-COMPANY ENDPOINTS ON NVIDIA NIM ---")
active_models = []

for company, m in multi_company_candidates:
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        ans = res.choices[0].message.content.strip()
        print(f"SUCCESS -> [{company}] ({m}): {ans}")
        active_models.append((company, m))
    except Exception as e:
        print(f"FAILED  -> [{company}] ({m}): {e}")

print(f"\nTOTAL WORKING MULTI-COMPANY MODELS: {len(active_models)}")
for c, m in active_models:
    print(f" - {c}: {m}")
