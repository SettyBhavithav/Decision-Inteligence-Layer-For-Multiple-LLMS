import os
import sys

# Force UTF-8 stdout
sys.stdout.reconfigure(encoding='utf-8')

from openai import OpenAI

PRIMARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_1", "")
SECONDARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_2", "")

OR_KEYS = [
    os.environ.get("OPENROUTER_API_KEY_1", ""),
    os.environ.get("OPENROUTER_API_KEY_2", ""),
    os.environ.get("OPENROUTER_API_KEY_3", ""),
    os.environ.get("OPENROUTER_API_KEY_4", "")
]

def test_nim(model_name):
    print(f"\n--- Testing NVIDIA NIM: {model_name} ---")
    for key in [PRIMARY_NIM_KEY, SECONDARY_NIM_KEY]:
        try:
            client = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=key, timeout=15.0)
            res = client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": "Respond with 'OK'"}],
                max_tokens=10
            )
            if res and res.choices:
                print(f"  SUCCESS on NVIDIA NIM: {res.choices[0].message.content.strip()}")
                return True
        except Exception as e:
            print(f"  Error with NIM key {key[:12]}...: {e}")
    return False

def test_openrouter(model_name):
    print(f"\n--- Testing OpenRouter: {model_name} ---")
    for key in OR_KEYS:
        try:
            client = OpenAI(
                base_url="https://openrouter.ai/api/v1",
                api_key=key,
                default_headers={"HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm", "X-Title": "Multi-LLM Trust Framework"},
                timeout=15.0
            )
            res = client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": "Respond with 'OK'"}],
                max_tokens=10
            )
            if res and res.choices:
                print(f"  SUCCESS on OpenRouter: {res.choices[0].message.content.strip()}")
                return True
        except Exception as e:
            print(f"  Error with OpenRouter key {key[:15]}...: {e}")
    return False

if __name__ == "__main__":
    test_openrouter("minimax/minimax-m3:free")
    test_openrouter("z-ai/glm-5.2:free")
    test_openrouter("google/gemma-4-31b-it:free")
    test_nim("meta/llama-3.2-11b-vision-instruct")
    test_nim("nvidia/nemotron-3.5-lightning-30b-a3b")
    test_nim("meta/muse-glimmer-30b")
