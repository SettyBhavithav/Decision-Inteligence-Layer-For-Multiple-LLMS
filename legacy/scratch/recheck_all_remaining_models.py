import os
import time
from openai import OpenAI

nim_key1 = os.environ.get("NVIDIA_API_KEY_1", "")
nim_key2 = os.environ.get("NVIDIA_API_KEY_2", "")

or_keys = [
    os.environ.get("OPENROUTER_API_KEY_1", ""),
    os.environ.get("OPENROUTER_API_KEY_2", ""),
    os.environ.get("OPENROUTER_API_KEY_3", ""),
    os.environ.get("OPENROUTER_API_KEY_4", "")
]

remaining_models = [
    "google/gemma-4-31b-it",
    "google/gemma-4-31b-it:free",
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

print("--- COMPREHENSIVE RE-CHECK OF REMAINING MODELS ---")

for m in remaining_models:
    success = False
    
    # 1. Try via NVIDIA NIM API
    for k in [nim_key1, nim_key2]:
        try:
            client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=k, timeout=12.0)
            res = client.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": "Hi"}],
                max_tokens=10
            )
            ans = res.choices[0].message.content.strip()
            print(f"✅ WORKING (NVIDIA NIM) -> Model: {m} | Ans: {ans}")
            success = True
            break
        except Exception as e:
            pass

    if success:
        continue

    # 2. Try via OpenRouter API with headers
    for ok in or_keys:
        try:
            client = OpenAI(
                base_url="https://openrouter.ai/api/v1",
                api_key=ok,
                default_headers={
                    "HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm",
                    "X-Title": "Multi-LLM Trust Framework"
                },
                timeout=12.0
            )
            res = client.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": "Hi"}],
                max_tokens=10
            )
            ans = res.choices[0].message.content.strip()
            print(f"✅ WORKING (OpenRouter) -> Model: {m} | Key: {ok[:12]}... | Ans: {ans}")
            success = True
            break
        except Exception as e:
            err_str = str(e)
            if "404" in err_str or "410" in err_str or "Gone" in err_str:
                reason = "Deprecated/Removed by Server"
            elif "429" in err_str or "quota" in err_str:
                reason = "Rate-Limited / Out of Credits"
            else:
                reason = err_str[:60]
            last_reason = reason

    if not success:
        print(f"❌ NOT WORKING -> Model: {m} | Reason: {last_reason}")
