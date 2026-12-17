"""OpenAI-compatible LLM client for NVIDIA NIM with OpenRouter as backup.

* API keys are read from dils_v2_q1/.env only (NVIDIA_API_KEY, NVIDIA_API_KEY_2, ...
  and OPENROUTER_API_KEY). Nothing is hardcoded.
* Every call is written to logs/calls/<model>.jsonl with the full prompt, the full
  response, token counts, latency, provider and served model id. These files are
  the raw evidence; every table is rebuilt from them.
* The same file doubles as a cache: a call with the same (model, messages,
  temperature, max_tokens, sample index) is never paid for twice, so an
  interrupted run can be restarted safely.
* A call that still fails after all retries is logged with an "error" field and
  scored as wrong. It is never replaced by a made-up answer.
"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import pathlib
import random
import re
import threading
import time

from dotenv import dotenv_values
from openai import OpenAI

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOG_DIR = ROOT / "logs" / "calls"
LOG_DIR.mkdir(parents=True, exist_ok=True)

ENV = {**dotenv_values(ROOT / ".env"), **{k: v for k, v in os.environ.items() if k.startswith(("NVIDIA_API_KEY", "OPENROUTER_API_KEY"))}}

PROVIDERS = {
    "nvidia": dict(base_url="https://integrate.api.nvidia.com/v1",
                   keys=[v for k, v in sorted(ENV.items()) if k.startswith("NVIDIA_API_KEY") and v]),
    "openrouter": dict(base_url="https://openrouter.ai/api/v1",
                       keys=[v for k, v in sorted(ENV.items()) if k.startswith("OPENROUTER_API_KEY") and v]),
}

# Short name -> provider model ids. The backup is the SAME model on OpenRouter, never a
# different model, so a fallback cannot silently change what is being measured.
MODELS = {
    "nemotron-3.5-lightning-30b": {"nvidia": "nvidia/nemotron-3.5-lightning-30b-a3b",
                                   "openrouter": "nvidia/nemotron-3.5-lightning"},
    "mistral-large-4": {"nvidia": "mistralai/mistral-large-4-1t-a52b",
                        "openrouter": "mistralai/mistral-large-4-0"},
    "gemma-3-12b": {"nvidia": "google/gemma-3-12b-it",
                    "openrouter": "google/gemma-3-12b-it"},
    "glm-5.3-flash": {"nvidia": "z-ai/glm-5.3-flash",
                      "openrouter": "z-ai/glm-5.3-flash"},
    # spares, used only if one of the four above is unavailable
    "minimax-m3.1-flash": {"nvidia": "minimaxai/minimax-m3.1-flash",
                           "openrouter": "minimax/minimax-m3.1-flash"},
    "nemotron-3-ultra": {"nvidia": "nvidia/nemotron-3-ultra-550b-a55b",
                         "openrouter": "nvidia/nemotron-3-ultra-550b-a55b"},
    # added 2026-12-16 to replace the retired Mistral Large 4 (live test call answered correctly in 1.5 s)
    "inkling-2-small": {"nvidia": "thinkingmachines/inkling-2-small"},
    # possible replacements if Inkling 2 Small stays blocked (all answered a live test call on 2026-12-16)
    "inkling-2-mini": {"nvidia": "thinkingmachines/inkling-2-mini"},
    "step-5-preview": {"nvidia": "stepfun-ai/step-5-preview"},
    "nemotron-3.5-super-vl-120b": {"nvidia": "nvidia/nemotron-3.5-super-vl-120b-a12b"},
}

# Hidden reasoning: in the first pilot these models spent the whole 1024-token budget
# on reasoning and returned empty answers in about 1 call in 5. For a like-for-like
# comparison reasoning is switched off where the server supports it, and set to the
# lowest level for Mistral Large 4, which ignores the switch (tested 2026-12-14).
# These settings are part of the cache key, so calls made with other settings are
# never reused.
GEN_KW = {
    "nemotron-3.5-lightning-30b": {"extra_body": {"chat_template_kwargs": {"enable_thinking": False}}},
    "nemotron-3-ultra": {"extra_body": {"chat_template_kwargs": {"enable_thinking": False}}},
    "minimax-m3.1-flash": {"extra_body": {"chat_template_kwargs": {"enable_thinking": False}}},
    "mistral-large-4": {"reasoning_effort": "low"},
}

THINK_RE = re.compile(r"<think>.*?</think>", re.S)
_lock = threading.Lock()
_cache: dict[str, dict] = {}
_loaded: set[str] = set()
_clients: dict[tuple, OpenAI] = {}
_key_idx = {"nvidia": 0, "openrouter": 0}
# NIM's free tier allows roughly 40 requests/min per key. Concurrency is set PER KEY and
# calls are spread round-robin over all keys, so 4 keys give about 4x the throughput.
_per_key = {"nvidia": int(ENV.get("NVIDIA_CONCURRENCY") or 10), "openrouter": int(ENV.get("OPENROUTER_CONCURRENCY") or 6)}
_sem = {p: threading.Semaphore(_per_key[p] * max(1, len(PROVIDERS[p]["keys"]))) for p in PROVIDERS}


# Per-model cap on calls in flight. NVIDIA throttles some hosted models much harder than the 40 req/min
# account limit (MiniMax M3.1 Flash and Inkling 2 Small managed only about 13-15 calls/min in practice), and
# flooding them only produces 429s. Override with MODEL_CONCURRENCY_<short name with _ for ->=...
_MODEL_CAP = {"minimax-m3.1-flash": 6, "inkling-2-small": 24, "step-5-preview": 40}
# Inkling 2 Small reasons before answering (median 27 s, p99 156 s per call on 2026-12-16) and was NOT being
# refused, so with 8 calls in flight it was limited by this cap to about 7 calls/min; raised to 24. About 6% of
# its calls hit the 180 s timeout, so it gets 300 s.
_TIMEOUT = {"inkling-2-small": 300}
_model_sem: dict[str, threading.Semaphore] = {}


def _msem(model):
    with _lock:
        if model not in _model_sem:
            env = ENV.get("MODEL_CONCURRENCY_" + model.replace("-", "_").replace(".", "_"))
            _model_sem[model] = threading.Semaphore(int(env or _MODEL_CAP.get(model, 24)))
        return _model_sem[model]


def _key(model, messages, temperature, max_tokens, sample):
    blob = json.dumps([model, messages, temperature, max_tokens, sample, GEN_KW.get(model, {})],
                      sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()


def _load(model):
    if model in _loaded:
        return
    f = LOG_DIR / f"{model}.jsonl"
    if f.exists():
        for line in open(f, encoding="utf8"):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue  # a line cut off by a crash
            if not r.get("error"):
                _cache[r["key"]] = r
    _loaded.add(model)


# Client-side rate limit. NVIDIA's free tier allows about 40 requests a minute PER ACCOUNT.
# In the second pilot a burst of about 190 calls in one minute (after a 12-minute stall)
# went over the 4-key total of 160 and MiniMax got 39 refusals (429). Each key is now held
# to NVIDIA_RPM_PER_KEY requests in any 60-second window (default 35, a safety margin).
_rpm = {"nvidia": float(ENV.get("NVIDIA_RPM_PER_KEY") or 35),
        "openrouter": float(ENV.get("OPENROUTER_RPM_PER_KEY") or 60)}
_sent: dict[str, collections.deque] = collections.defaultdict(collections.deque)
ATTEMPT_LOG = ROOT / "logs" / "attempts.jsonl"  # every failed attempt, for diagnosis only


def _acquire_key(provider):
    """Pick the next key (round-robin) that is under its per-minute limit; wait if none is."""
    keys = PROVIDERS[provider]["keys"]
    while True:
        with _lock:
            now, wait = time.time(), 5.0
            for j in range(len(keys)):
                i = (_key_idx[provider] + j) % len(keys)
                dq = _sent[keys[i]]
                while dq and now - dq[0] >= 60:
                    dq.popleft()
                if len(dq) < _rpm[provider]:
                    dq.append(now)
                    _key_idx[provider] = i + 1
                    return keys[i]
                wait = min(wait, 60 - (now - dq[0]))
        time.sleep(max(0.2, wait))


def _client(provider):
    p = PROVIDERS[provider]
    if not p["keys"]:
        return None
    k = _acquire_key(provider)
    with _lock:
        if (provider, k) not in _clients:
            _clients[(provider, k)] = OpenAI(base_url=p["base_url"], api_key=k, timeout=180, max_retries=0)
        return _clients[(provider, k)]


def _log_attempt(model, tag, provider, attempt, err):
    with _lock:
        with open(ATTEMPT_LOG, "a", encoding="utf8") as f:
            f.write(json.dumps(dict(ts=time.strftime("%Y-%m-%dT%H:%M:%S"), model=model, tag=tag,
                                    provider=provider, attempt=attempt, error=err[:300])) + "\n")


def chat(model: str, messages: list[dict], *, temperature: float = 0.0, max_tokens: int = 4096,
         sample: int = 0, tag: str = "") -> dict:
    """One chat completion. Returns a dict with text, tokens, latency and provenance."""
    with _lock:
        _load(model)
    key = _key(model, messages, temperature, max_tokens, sample)
    if key in _cache:
        return _cache[key]

    last_err = None
    for provider in ("nvidia", "openrouter"):
        mid = MODELS[model].get(provider)
        if not mid or not PROVIDERS[provider]["keys"]:
            continue
        attempt, limited = 0, 0
        # 16k re-asks: the server tends to drop connections after ~4.5 min, so these get 3 attempts; if all
        # fail, collect.py keeps the original (empty or cut-off) answer, which is scored as wrong.
        max_attempts = 3 if max_tokens > 4096 else 10
        while attempt < max_attempts and limited < 60:
            t0 = time.time()
            try:
                with _msem(model), _sem[provider]:
                    cli = _client(provider)
                    t0 = time.time()
                    resp = cli.chat.completions.create(model=mid, messages=messages, temperature=temperature,
                                                       top_p=1.0 if temperature == 0 else 0.95,
                                                       max_tokens=max_tokens, seed=1000 + sample,
                                                       timeout=(900 if max_tokens > 4096 else _TIMEOUT.get(model, 300)),
                                                       **GEN_KW.get(model, {}))
                lat = time.time() - t0
                msg = resp.choices[0].message
                raw = msg.content or ""
                reasoning = getattr(msg, "reasoning_content", None) or (msg.model_extra or {}).get("reasoning") or ""
                rec = dict(key=key, model=model, provider=provider, served_model=resp.model or mid, tag=tag,
                           sample=sample, temperature=temperature, max_tokens=max_tokens, messages=messages,
                           raw=raw, text=THINK_RE.sub("", raw).strip(),
                           finish_reason=resp.choices[0].finish_reason, reasoning_chars=len(reasoning),
                           gen_kw=GEN_KW.get(model, {}),
                           prompt_tokens=getattr(resp.usage, "prompt_tokens", None),
                           completion_tokens=getattr(resp.usage, "completion_tokens", None),
                           latency_s=round(lat, 3), ts=time.strftime("%Y-%m-%dT%H:%M:%S"))
                with _lock:
                    with open(LOG_DIR / f"{model}.jsonl", "a", encoding="utf8") as f:
                        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    _cache[key] = rec
                return rec
            except Exception as e:  # noqa: BLE001 - logged and retried
                last_err = f"{provider}: {type(e).__name__}: {str(e)[:300]}"
                status = getattr(e, "status_code", None)
                _log_attempt(model, tag, provider, attempt, last_err)
                if status in (401, 403, 404, 410):
                    break  # key or model not available (410 = model retired): try the backup, no retries
                if status == 429:  # rate limited: wait and try again; does not use up one of the 10 attempts
                    limited += 1
                    time.sleep(15 + 15 * random.random())
                else:
                    attempt += 1
                    time.sleep(min(60, 2 ** attempt + random.random()))
    rec = dict(key=key, model=model, tag=tag, sample=sample, temperature=temperature, messages=messages,
               raw="", text="", error=last_err, prompt_tokens=0, completion_tokens=0, latency_s=None,
               ts=time.strftime("%Y-%m-%dT%H:%M:%S"))
    with _lock:
        with open(LOG_DIR / f"{model}.errors.jsonl", "a", encoding="utf8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def probe(model: str) -> dict:
    """Tiny live call used to verify that a model is actually served today."""
    r = chat(model, [{"role": "user", "content": "Reply with the single word: ready"}], max_tokens=200,
             tag="probe", sample=int(time.time()))
    return {"model": model, "ok": not r.get("error") and bool(r["text"]), "provider": r.get("provider"),
            "served_model": r.get("served_model"), "latency_s": r.get("latency_s"),
            "text": r["text"][:60], "error": r.get("error")}
