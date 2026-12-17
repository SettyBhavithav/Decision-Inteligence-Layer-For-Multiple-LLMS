import os
import requests
from openai import OpenAI

k = os.environ.get("OPENROUTER_API_KEY_1", "")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=k,
    default_headers={
        "HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm",
        "X-Title": "Multi-LLM Trust Framework"
    },
    timeout=10.0
)

# Fetch all model endpoints from OpenRouter API
res = requests.get("https://openrouter.ai/api/v1/models").json()
all_models = res.get("data", [])

free_models = [m["id"] for m in all_models if ":free" in m["id"] or "free" in m.get("pricing", {}).get("prompt", "1")]

print(f"TOTAL OPENROUTER MODELS: {len(all_models)}")
print(f"TOTAL FREE ENDPOINT CANDIDATES: {len(free_models)}")

working_by_company = {}

for m in free_models:
    company = m.split("/")[0] if "/" in m else "unknown"
    if company in working_by_company:
        continue
    try:
        r = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=5
        )
        ans = r.choices[0].message.content.strip()
        print(f"SUCCESS -> Company: {company} | Model: {m} | Ans: {ans}")
        working_by_company[company] = m
    except Exception as e:
        pass

print("\n--- WORKING MULTI-COMPANY MODEL CATALOG ---")
for co, mod in working_by_company.items():
    print(f" {co.upper()}: {mod}")
