import os
from openai import OpenAI

user_pairs = [
    ("google/gemma-4-31b-it:free", os.environ.get("OPENROUTER_API_KEY_1", "")),
    ("meta-llama/llama-3.2-90b-vision-instruct", os.environ.get("OPENROUTER_API_KEY_2", "")),
    ("z-ai/glm-5.2:free", os.environ.get("OPENROUTER_API_KEY_3", "")),
    ("meta-llama/codellama-70b-instruct", os.environ.get("OPENROUTER_API_KEY_4", ""))
]

print("--- TESTING USER'S 4 EXACT OPENROUTER MODEL + KEY PAIRS ---", flush=True)

for model_name, key in user_pairs:
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=key,
        default_headers={
            "HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm",
            "X-Title": "Multi-LLM Trust Framework"
        },
        timeout=10.0
    )
    try:
        r = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=5
        )
        ans = r.choices[0].message.content.strip()
        print(f"SUCCESS -> Model: {model_name} | Output: {ans}", flush=True)
    except Exception as e:
        err = str(e)
        print(f"FAILED  -> Model: {model_name} | Error: {err}", flush=True)
