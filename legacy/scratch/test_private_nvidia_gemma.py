import os
import requests
import json

PRIMARY_NIM_KEY = os.environ.get("NVIDIA_API_KEY_1", "")

invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {PRIMARY_NIM_KEY}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

payload = {
    "model": "google/gemma-4-31b-it",
    "messages": [
        {
            "role": "user",
            "content": "Analyze Tesla Inc. annual revenues, net profit margin, and free cash flow generation from the SEC 10-K report."
        }
    ],
    "temperature": 0.2,
    "max_tokens": 500
}

print("--- TESTING PRIVATE NVIDIA NIM GEMMA 4 31B ENDPOINT ---", flush=True)

try:
    response = requests.post(invoke_url, headers=headers, json=payload, timeout=30.0)
    print("HTTP STATUS:", response.status_code, flush=True)
    if response.status_code == 200:
        res_data = response.json()
        print("RESPONSE CONTENT:", res_data["choices"][0]["message"]["content"][:200], flush=True)
    else:
        print("ERROR BODY:", response.text, flush=True)
except Exception as e:
    print("EXCEPTION:", e, flush=True)
