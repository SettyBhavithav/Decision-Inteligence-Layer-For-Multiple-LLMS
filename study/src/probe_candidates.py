"""Morning helper: test possible replacements for the retired Mistral Large 4 with one tiny call each.

Uses key 1 only and makes one short call per candidate (no study data is touched).
Usage: ..\.venv\Scripts\python.exe src\probe_candidates.py
The ids come from the NVIDIA catalogue (build.nvidia.com, checked 2026-12-16); a FAIL with 404 means
the id or the endpoint is not available to this key.
"""
import sys, pathlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from openai import OpenAI
import llm

CANDIDATES = [
    "thinkingmachines/inkling-2-small",
    "thinkingmachines/inkling-2-mini",
    "stepfun-ai/step-5-preview",
    "nvidia/nemotron-3.5-super-vl-120b-a12b",
]
k = llm.PROVIDERS["nvidia"]["keys"][0]
cli = OpenAI(base_url=llm.PROVIDERS["nvidia"]["base_url"], api_key=k, timeout=90, max_retries=0)
for m in CANDIDATES:
    t0 = time.time()
    try:
        r = cli.chat.completions.create(model=m, max_tokens=300,
                                        messages=[{"role": "user", "content": "What is 17*23? Reply with the number only."}])
        txt = llm.THINK_RE.sub("", r.choices[0].message.content or "").strip()
        print(f"OK    {m:48s} {time.time()-t0:5.1f}s -> {txt[:30]!r}")
    except Exception as e:
        print(f"FAIL  {m:48s} {type(e).__name__}: {str(e)[:110]}")
