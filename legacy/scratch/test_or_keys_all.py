import os
from openai import OpenAI

or_keys = [
    os.environ.get("OPENROUTER_API_KEY_1", ""),
    os.environ.get("OPENROUTER_API_KEY_2", ""),
    os.environ.get("OPENROUTER_API_KEY_3", ""),
    os.environ.get("OPENROUTER_API_KEY_4", "")
]

slugs_to_test = [
    "google/gemma-4-31b-it",
    "meta-llama/llama-3.2-90b-vision-instruct",
    "z-ai/glm-5.2:free",
    "meta-llama/codellama-70b-instruct",
    "nvidia/nemotron-3-ultra-550b-a55b:free",
    "minimax/minimax-m3:free"
]

print("--- TESTING ALL 4 OPENROUTER KEYS AGAINST SLUGS ---", flush=True)

for slug in slugs_to_test:
    for idx, k in enumerate(or_keys):
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=k,
            default_headers={"HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm", "X-Title": "Multi-LLM Trust Framework"},
            timeout=10.0
        )
        try:
            r = client.chat.completions.create(model=slug, messages=[{"role": "user", "content": "Hi"}], max_tokens=5)
            ans = r.choices[0].message.content.strip()
            print(f"SUCCESS -> Slug: {slug} | Key #{idx+1} | Output: {ans}", flush=True)
            break
        except Exception as e:
            err = str(e)[:50]
            # print(f"Key #{idx+1} failed for {slug}: {err}", flush=True)
