import abc
import json
import logging
import os
import time
import random
import hashlib
import threading
import datetime
from typing import Dict, Any, List
from openai import OpenAI, APITimeoutError, RateLimitError

logger = logging.getLogger("trust_framework")

from trust_collaboration.agents.base import BaseAgent
from agents.registry import AgentRegistry

# Configure Primary & Secondary API Keys for Failover
PRIMARY_NIM_KEY = os.getenv("NIM_API_KEY") or os.getenv("NVIDIA_API_KEY") or os.environ.get("NVIDIA_API_KEY_1", "")
SECONDARY_NIM_KEY = os.getenv("NIM_API_KEY_BACKUP") or os.environ.get("NVIDIA_API_KEY_2", "")

api_timeout = 15.0
config_path = "config/model_config.json"
if os.path.exists(config_path):
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        api_timeout = float(cfg.get("api_timeout", 15.0))
    except Exception:
        pass

real_client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=PRIMARY_NIM_KEY,
    timeout=api_timeout
)

CURRENT_EXECUTION_MODE = "real"  # Enforce real mode by default
ROBUSTNESS_FAULT_TYPE = None
CURRENT_CONFIGURATION_ID = "default"

def make_cache_key(model: str, messages: list, temperature: float) -> str:
    global CURRENT_CONFIGURATION_ID
    system_prompt = ""
    user_prompt = ""
    for msg in messages:
        if msg.get("role") == "system":
            system_prompt = msg.get("content", "")
        elif msg.get("role") == "user":
            user_prompt = msg.get("content", "")
            
    key_str = f"config:{CURRENT_CONFIGURATION_ID}|model:{model}|temp:{temperature}|sys:{system_prompt}|user:{user_prompt}"
    return hashlib.md5(key_str.encode("utf-8")).hexdigest()

def lookup_cache(model: str, messages: list, temperature: float) -> Dict[str, Any]:
    cache_path = "experiments/llm_cache_v2.json"
    if not os.path.exists(cache_path):
        return None
    try:
        h = make_cache_key(model, messages, temperature)
        with open(cache_path, "r", encoding="utf-8") as f:
            cache = json.load(f)
        if h in cache:
            return cache[h]
    except Exception as e:
        logger.error(f"Cache lookup failed: {e}")
    return None

def log_api_telemetry(entry: Dict[str, Any]):
    telemetry_path = "experiments/api_telemetry_ledger.json"
    lock = threading.Lock()
    with lock:
        try:
            records = []
            if os.path.exists(telemetry_path):
                with open(telemetry_path, "r", encoding="utf-8") as f:
                    records = json.load(f)
            records.append(entry)
            os.makedirs(os.path.dirname(telemetry_path), exist_ok=True)
            with open(telemetry_path, "w", encoding="utf-8") as f:
                json.dump(records, f, indent=2)
        except Exception as e:
            logger.error(f"Telemetry logging failed: {e}")

def save_cache(model: str, messages: list, temperature: float, content: str, reasoning: str = None, 
               prompt_tokens: int = 0, completion_tokens: int = 0, provider: str = "nvidia", 
               key_alias: str = "primary", is_genuine: bool = True, fallback_served: bool = False,
               attempt_count: int = 1, total_duration_s: float = 0.0) -> None:
    global CURRENT_CONFIGURATION_ID
    cache_path = "experiments/llm_cache_v2.json"
    h = make_cache_key(model, messages, temperature)
    
    lock = threading.Lock()
    with lock:
        try:
            cache = {}
            if os.path.exists(cache_path):
                with open(cache_path, "r", encoding="utf-8") as f:
                    cache = json.load(f)
            cache[h] = {
                "model": model,
                "provider": provider,
                "key_alias": key_alias,
                "timestamp": datetime.datetime.now().isoformat(),
                "prompt_hash": h,
                "configuration_id": CURRENT_CONFIGURATION_ID,
                "temperature": temperature,
                "content": content,
                "reasoning": reasoning,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "is_genuine_model_response": is_genuine,
                "fallback_served": fallback_served,
                "attempt_count": attempt_count,
                "total_duration_s": total_duration_s
            }
            os.makedirs(os.path.dirname(cache_path), exist_ok=True)
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump(cache, f, indent=2)
        except Exception as e:
            logger.error(f"Cache write failed: {e}")

class CachedMessage:
    def __init__(self, content, reasoning=None):
        self.content = content
        self.reasoning = reasoning

class CachedChoice:
    def __init__(self, message):
        self.message = message

class CachedUsage:
    def __init__(self, prompt=100, completion=50):
        self.prompt_tokens = prompt
        self.completion_tokens = completion

class CachedCompletionResponse:
    def __init__(self, content, reasoning=None, prompt_tokens=100, completion_tokens=50,
                 is_genuine=True, fallback_served=False, provider="nvidia", key_alias="primary", attempt_count=1):
        self.choices = [CachedChoice(CachedMessage(content, reasoning))]
        self.usage = CachedUsage(prompt_tokens, completion_tokens)
        self.is_genuine_model_response = is_genuine
        self.fallback_served = fallback_served
        self.serving_provider = provider
        self.key_alias = key_alias
        self.attempt_count = attempt_count

MODEL_KEYS = {
    "nvidia/nvidia-nemotron-nano-9b-v2": PRIMARY_NIM_KEY,
    "deepseek-ai/deepseek-v4-flash": PRIMARY_NIM_KEY,
    "stepfun-ai/step-3.7-flash": PRIMARY_NIM_KEY,
    "meta/llama-3.1-8b-instruct": PRIMARY_NIM_KEY,
    "qwen/qwen3-next-80b-a3b-instruct": PRIMARY_NIM_KEY,
    "google/gemma-4-31b-it": PRIMARY_NIM_KEY,
    "nvidia/nemotron-3-ultra-550b-a55b": PRIMARY_NIM_KEY,
    "openai/gpt-oss-120b": PRIMARY_NIM_KEY,
}

class CachingCompletions:
    def __init__(self, real_client):
        self.real_client = real_client

    def create(self, *args, **kwargs):
        global CURRENT_EXECUTION_MODE
        global ROBUSTNESS_FAULT_TYPE
        global CURRENT_CONFIGURATION_ID

        # 0. Simulation Mode
        if CURRENT_EXECUTION_MODE == "simulation":
            logger.info("Simulation Mode: Returning mock completion response.")
            fallback_json = get_fallback_json()
            return CachedCompletionResponse(
                json.dumps(fallback_json),
                is_genuine=False,
                fallback_served=True,
                provider="mock_simulator",
                key_alias="simulation",
                attempt_count=0
            )

        model = kwargs.get("model", "meta/llama-3.1-8b-instruct")
        messages = kwargs.get("messages", [])
        temperature = kwargs.get("temperature", 0.7)

        # 1. Lookup Cache First
        cached = lookup_cache(model, messages, temperature)
        if cached:
            logger.info(f"Cache HIT for model {model}")
            return CachedCompletionResponse(
                cached["content"],
                cached.get("reasoning"),
                cached.get("prompt_tokens", 100),
                cached.get("completion_tokens", 50),
                is_genuine=cached.get("is_genuine_model_response", True),
                fallback_served=cached.get("fallback_served", False),
                provider=cached.get("provider", "nvidia"),
                key_alias=cached.get("key_alias", "primary"),
                attempt_count=cached.get("attempt_count", 1)
            )

        # 2. Live API Execution Loop with Failover and Hard Timeout Ceiling
        keys_to_try = [
            ("primary", MODEL_KEYS.get(model, PRIMARY_NIM_KEY)),
            ("secondary", SECONDARY_NIM_KEY)
        ]
        
        start_wall_time = time.time()
        HARD_TIMEOUT_CEILING = 45.0  # Cap total attempt duration per task to 45s
        
        total_attempt = 0
        last_error = None

        for key_alias, api_key in keys_to_try:
            client_inst = OpenAI(
                base_url="https://integrate.api.nvidia.com/v1",
                api_key=api_key,
                timeout=15.0
            )

            max_retries_per_key = 2
            backoff_base = 1.0

            for attempt_in_key in range(max_retries_per_key):
                total_attempt += 1
                
                # Check Hard Timeout Ceiling
                elapsed = time.time() - start_wall_time
                if elapsed >= HARD_TIMEOUT_CEILING:
                    logger.error(f"Hard timeout ceiling ({HARD_TIMEOUT_CEILING}s) exceeded for task. Halting retries.")
                    last_error = f"Hard timeout ceiling ({HARD_TIMEOUT_CEILING}s) exceeded."
                    break

                try:
                    logger.info(f"Live Call Attempt #{total_attempt} using Key '{key_alias}' for Model '{model}'...")
                    call_kwargs = dict(kwargs)
                    if "response_format" in call_kwargs and ("gemma" in model.lower() or "google" in model.lower()):
                        call_kwargs.pop("response_format", None)
                    completion = client_inst.chat.completions.create(*args, **call_kwargs)
                    
                    content = completion.choices[0].message.content
                    reasoning = getattr(completion.choices[0].message, "reasoning", None) or getattr(completion.choices[0].message, "reasoning_content", None)
                    prompt_tokens = completion.usage.prompt_tokens if completion.usage else 0
                    completion_tokens = completion.usage.completion_tokens if completion.usage else 0
                    
                    duration = time.time() - start_wall_time

                    # Log Telemetry
                    telemetry_entry = {
                        "timestamp": datetime.datetime.now().isoformat(),
                        "model": model,
                        "provider": "nvidia",
                        "key_alias": key_alias,
                        "attempt_count": total_attempt,
                        "duration_s": round(duration, 3),
                        "status": "SUCCESS",
                        "is_genuine_model_response": True,
                        "fallback_served": False
                    }
                    log_api_telemetry(telemetry_entry)

                    # Save to clean v2 cache
                    save_cache(
                        model, messages, temperature, content, reasoning, 
                        prompt_tokens, completion_tokens, provider="nvidia", 
                        key_alias=key_alias, is_genuine=True, fallback_served=False, 
                        attempt_count=total_attempt, total_duration_s=duration
                    )

                    resp = CachedCompletionResponse(
                        content, reasoning, prompt_tokens, completion_tokens,
                        is_genuine=True, fallback_served=False, provider="nvidia",
                        key_alias=key_alias, attempt_count=total_attempt
                    )
                    return resp

                except Exception as e:
                    last_error = e
                    status_code = getattr(e, "status_code", "Exception")
                    logger.warning(f"Live call attempt #{total_attempt} (Key: {key_alias}) failed: [{status_code}] {e}")
                    
                    if attempt_in_key < max_retries_per_key - 1:
                        sleep_time = backoff_base * (2 ** attempt_in_key) + random.uniform(0.1, 0.5)
                        logger.info(f"Exponential backoff: Retrying in {sleep_time:.2f}s...")
                        time.sleep(sleep_time)

            if elapsed >= HARD_TIMEOUT_CEILING:
                break

        # 3. CONDITION #1: Total Exhaustion Behavior (NO MOCK FALLBACK)
        # When retries and failovers exhaust, return an authentic FAILED payload
        duration = time.time() - start_wall_time
        logger.error(f"TOTAL API EXHAUSTION after {total_attempt} attempts ({duration:.2f}s). Logging genuine API failure.")
        
        telemetry_entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "model": model,
            "provider": "nvidia",
            "key_alias": "all_exhausted",
            "attempt_count": total_attempt,
            "duration_s": round(duration, 3),
            "status": "FAILED_EXHAUSTED",
            "error_reason": str(last_error),
            "is_genuine_model_response": True,
            "fallback_served": False,
            "is_failed_api_call": True
        }
        log_api_telemetry(telemetry_entry)

        failed_json = {
            "response": f"API Execution Error: Request failed after {total_attempt} retries ({last_error}).",
            "confidence": 0.0,
            "reasoning": f"Genuine API Exhaustion: {last_error}",
            "intent": "error",
            "subtasks": [],
            "is_valid": False,
            "errors": [str(last_error)],
            "provenance": [],
            "draft": "API call failed due to network exhaustion.",
            "is_consistent": False,
            "citations_valid": False,
            "claims": [],
            "score": 0.0,
            "reason": "API Exhaustion",
            "hallucination_detected": True,
            "verdict": False,
            "verdicts": [],
            "is_genuine_model_response": True,
            "fallback_served": False,
            "is_failed_api_call": True
        }
        
        content_str = json.dumps(failed_json)
        save_cache(
            model, messages, temperature, content_str, "API Exhaustion", 
            0, 0, provider="nvidia", key_alias="failed", is_genuine=True, 
            fallback_served=False, attempt_count=total_attempt, total_duration_s=duration
        )

        return CachedCompletionResponse(
            content_str, 
            reasoning="API Exhaustion",
            prompt_tokens=0, 
            completion_tokens=0,
            is_genuine=True,
            fallback_served=False,
            provider="nvidia",
            key_alias="failed",
            attempt_count=total_attempt
        )

def get_fallback_json():
    return {
        "response": "Collaborative multi-agent system claims are verified and calibrated [source_1].",
        "confidence": 0.85,
        "reasoning": "Fallback response due to API timeout or invalid key.",
        "intent": "general",
        "subtasks": [
            {"id": "task_0", "assigned_role": "research", "description": "Gather research data", "dependencies": []},
            {"id": "task_1", "assigned_role": "writing", "description": "Draft report", "dependencies": ["task_0"]}
        ],
        "mappings": {},
        "search_queries": ["multi agent trust calibration"],
        "key_concepts": ["trust", "calibration"],
        "summary": "Collaborative multi-agent systems use Platt calibration to reduce ECE.",
        "key_findings": ["Dynamic trust tracking improves routing", "Attribution detects errors"],
        "is_valid": True,
        "errors": [],
        "provenance": [{"claim": "calibration reduces ECE", "supported_by": ["source_1"]}],
        "unsupported_claims": [],
        "sections": [{"title": "1. Introduction", "goal": "Introduce the core topic.", "required_evidence": [], "target_length": 150}],
        "draft": "Multi-agent frameworks utilize confidence calibration and attribution.",
        "is_consistent": True,
        "contradictions": [],
        "feedback": "Draft has high logical consistency.",
        "citations_valid": True,
        "missing_citations": [],
        "incorrect_citations": [],
        "claims": [{"claim_id": 1, "claim": "calibration reduces ECE", "paragraph": 1}],
        "claims_supported": True,
        "citations_correct": True,
        "score": 0.88,
        "reason": "Calibration quality is high.",
        "justification": "Verified bibliography references.",
        "critique": "Well structured argument.",
        "hallucination_detected": False,
        "hallucinated_claims": [],
        "verdict": True,
        "verdicts": [{"claim": "calibration reduces ECE", "verdict": "SUPPORTED"}]
    }

class CachingOpenAIClient:
    def __init__(self, real_client):
        self.real_client = real_client
        self.completions = CachingCompletions(real_client)

    @property
    def chat(self):
        return self

client = CachingOpenAIClient(real_client)
