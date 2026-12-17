import os
import sys
from openai import OpenAI

nim_key1 = os.environ.get("NVIDIA_API_KEY_1", "")
or_key1 = os.environ.get("OPENROUTER_API_KEY_1", "")

nim_client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=nim_key1, timeout=8.0)
or_client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=or_key1,
    default_headers={"HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm", "X-Title": "Multi-LLM Trust Framework"},
    timeout=8.0
)

models = [
    "google/gemma-4-31b-it",
    "meta-llama/llama-3.2-90b-vision-instruct",
    "z-ai/glm-5.2:free",
    "meta-llama/codellama-70b-instruct",
    "nvidia/nvidia-nemotron-nano-9b-v2",
    "deepseek-ai/deepseek-v4-flash",
    "stepfun-ai/step-3.7-flash",
    "meta/llama-3.1-8b-instruct",
    "qwen/qwen3-next-80b-a3b-instruct",
    "nvidia/nemotron-3-ultra-550b-a55b",
    "openai/gpt-oss-120b"
]

print("--- LIVE RE-CHECK OF ALL 11 CANDIDATE MODELS ---", flush=True)

for m in models:
    status = "FAILED"
    ans = ""
    # Try NIM
    try:
        r = nim_client.chat.completions.create(model=m, messages=[{"role": "user", "content": "Hi"}], max_tokens=5)
        status = "WORKING (NIM)"
        ans = r.choices[0].message.content.strip()
    except Exception as e1:
        # Try OpenRouter
        try:
            r = or_client.chat.completions.create(model=m, messages=[{"role": "user", "content": "Hi"}], max_tokens=5)
            status = "WORKING (OpenRouter)"
            ans = r.choices[0].message.content.strip()
        except Exception as e2:
            ans = str(e2)[:60]
            
    print(f"[{status}] Model: {m} -> {ans}", flush=True)
