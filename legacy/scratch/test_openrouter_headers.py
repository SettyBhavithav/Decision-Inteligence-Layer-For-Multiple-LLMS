import os
from openai import OpenAI

k = os.environ.get("OPENROUTER_API_KEY_1", "")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=k,
    default_headers={
        "HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm",
        "X-Title": "Multi-LLM Trust Framework"
    },
    timeout=20.0
)

models_to_test = [
    "minimax/minimax-m3:free",
    "nvidia/nemotron-3-ultra-550b-a55b:free",
    "cohere/north-mini-code:free",
    "z-ai/glm-5.2:free",
    "google/gemma-4-31b-it:free"
]

print("--- TESTING MORE FREE OPENROUTER MODELS ---")
for m in models_to_test:
    try:
        res = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        print(f"SUCCESS -> {m}: {res.choices[0].message.content.strip()}")
    except Exception as e:
        print(f"FAILED  -> {m}: {e}")
