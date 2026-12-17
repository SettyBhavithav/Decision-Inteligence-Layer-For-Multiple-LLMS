"""One tiny live call per (key, model) to confirm every key works and every model is served.

Prints only key numbers, never key values. Makes 4 keys x 4 models = 16 short calls.
Usage: python src/check_keys.py
"""
import sys, pathlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from openai import OpenAI
import llm, collect

keys = llm.PROVIDERS["nvidia"]["keys"]
print(f"{len(keys)} NVIDIA keys found in .env")
bad = 0
for i, k in enumerate(keys, 1):
    cli = OpenAI(base_url=llm.PROVIDERS["nvidia"]["base_url"], api_key=k, timeout=120, max_retries=0)
    for m in collect.DEFAULT_MODELS:
        t0 = time.time()
        try:
            r = cli.chat.completions.create(model=llm.MODELS[m]["nvidia"], max_tokens=200,
                                            messages=[{"role": "user", "content": "Reply with the single word: ready"}])
            txt = llm.THINK_RE.sub("", r.choices[0].message.content or "").strip()
            print(f"  key {i}  {m:28s} OK    {time.time()-t0:5.1f}s  -> {txt[:30]!r}")
        except Exception as e:
            bad += 1
            print(f"  key {i}  {m:28s} FAIL  {type(e).__name__}: {str(e)[:120]}")
print("ALL OK" if bad == 0 else f"{bad} failures: send this output to Claude before running anything else")
