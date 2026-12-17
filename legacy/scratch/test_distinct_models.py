import os
import sys
from openai import OpenAI

sys.stdout.reconfigure(encoding='utf-8')

PRIMARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_1", "")

OR_KEYS = [
    os.environ.get("OPENROUTER_API_KEY_1", ""),
    os.environ.get("OPENROUTER_API_KEY_2", "")
]

def test_or(m):
    for k in OR_KEYS:
        try:
            c = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=k, default_headers={"HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm", "X-Title": "Multi-LLM Trust Framework"}, timeout=10.0)
            r = c.chat.completions.create(model=m, messages=[{"role":"user","content":"hi"}], max_tokens=5)
            if r and r.choices:
                print(f"🟢 SUCCESS OpenRouter [{m}]: {r.choices[0].message.content.strip()}")
                return True
        except Exception as e:
            print(f"❌ Error OpenRouter [{m}]: {e}")
    return False

def test_nim(m):
    try:
        c = OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=PRIMARY_NIM_KEY, timeout=10.0)
        r = c.chat.completions.create(model=m, messages=[{"role":"user","content":"hi"}], max_tokens=5)
        if r and r.choices:
            print(f"🟢 SUCCESS NIM [{m}]: {r.choices[0].message.content.strip()}")
            return True
    except Exception as e:
        print(f"❌ Error NIM [{m}]: {e}")
    return False

if __name__ == "__main__":
    test_or("minimax/minimax-m3:free")
    test_or("google/gemma-4-31b-it:free")
    test_or("z-ai/glm-5.2:free")

