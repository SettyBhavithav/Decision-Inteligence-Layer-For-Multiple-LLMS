import os
from openai import OpenAI

or_keys = [
    os.environ.get("OPENROUTER_API_KEY_1", ""),
    os.environ.get("OPENROUTER_API_KEY_2", "")
]

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=or_keys[0],
    default_headers={
        "HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm",
        "X-Title": "Multi-LLM Trust Framework"
    }
)

try:
    res = client.chat.completions.create(
        model="google/gemma-4-31b-it:free",
        messages=[{"role": "user", "content": "Analyze Apple Inc. revenues $119.58B and gross margin 72.8%."}],
        max_tokens=100
    )
    print("GEMMA 31B RESPONSE:", res.choices[0].message.content)
except Exception as e:
    print("GEMMA 31B ERROR:", e)
