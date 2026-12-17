import os
import sys
from openai import OpenAI

sys.stdout.reconfigure(encoding='utf-8')

OR_KEYS = [
    os.environ.get("OPENROUTER_API_KEY_1", ""),
    os.environ.get("OPENROUTER_API_KEY_2", ""),
    os.environ.get("OPENROUTER_API_KEY_3", ""),
    os.environ.get("OPENROUTER_API_KEY_4", "")
]

for k in OR_KEYS:
    try:
        c = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=k, default_headers={"HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm", "X-Title": "Multi-LLM Trust Framework"}, timeout=20.0)
        r = c.chat.completions.create(model="google/gemma-4-31b-it:free", messages=[{"role":"user","content":"hi"}], max_tokens=10)
        if r and r.choices:
            print(f"🟢 SUCCESS OpenRouter [google/gemma-4-31b-it:free]: {r.choices[0].message.content.strip()}")
            break
    except Exception as e:
        print(f"Error key {k[:15]}...: {e}")
