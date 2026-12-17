import os
import time
import logging
from typing import List, Dict, Any, Tuple
from openai import OpenAI
from dotenv import load_dotenv

# Load env variables from root .env without modifying it
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), ".env"))

logger = logging.getLogger("external_benchmark")

# Read NIM API Key from environment
PRIMARY_NIM_KEY = (
    os.getenv("NIM_API_KEY") 
    or os.getenv("NVIDIA_API_KEY") 
    or os.environ.get("NVIDIA_API_KEY_3", "")
)
SECONDARY_NIM_KEY = (
    os.getenv("NIM_API_KEY_BACKUP")
    or os.environ.get("NVIDIA_API_KEY_1", "")
)
NIM_BASE_URL = "https://integrate.api.nvidia.com/v1"
DEFAULT_MODEL = "meta/llama-3.2-11b-vision-instruct"

class RealLLMClient:
    """
    Dedicated, isolated LLM client executing authentic real API calls 
    against NVIDIA NIM for the external validation benchmark.
    Features automated dual-key failover and exponential backoff on 429 rate-limits.
    """
    def __init__(self, model: str = DEFAULT_MODEL, timeout: float = 90.0):
        self.model = model
        self.timeout = timeout
        self.keys = [PRIMARY_NIM_KEY, SECONDARY_NIM_KEY]
        self.current_key_idx = 0
        self.client = OpenAI(
            base_url=NIM_BASE_URL,
            api_key=self.keys[self.current_key_idx],
            timeout=timeout,
            max_retries=2
        )

    def _rotate_key(self):
        """Rotates to backup API key upon hitting rate limits."""
        self.current_key_idx = (self.current_key_idx + 1) % len(self.keys)
        logger.info(f"Rotating to API Key [{self.current_key_idx + 1}/{len(self.keys)}]")
        self.client = OpenAI(
            base_url=NIM_BASE_URL,
            api_key=self.keys[self.current_key_idx],
            timeout=self.timeout,
            max_retries=2
        )

    def generate(self, messages, temperature: float = 0.2, max_tokens: int = 1024) -> Dict[str, Any]:
        start_time = time.time()
        if isinstance(messages, str):
            messages = [{"role": "user", "content": messages}]
        
        last_error = None
        max_attempts = 5
        for attempt in range(max_attempts):
            try:
                # Slight pacing sleep to avoid burst triggers
                time.sleep(0.5)
                resp = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=temperature,
                    max_tokens=max_tokens
                )
                duration = round(time.time() - start_time, 3)
                
                content = resp.choices[0].message.content or ""
                prompt_tokens = resp.usage.prompt_tokens if resp.usage else len(str(messages).split()) * 2
                completion_tokens = resp.usage.completion_tokens if resp.usage else len(content.split()) * 2
                
                return {
                    "success": True,
                    "content": content,
                    "duration_seconds": duration,
                    "prompt_tokens": prompt_tokens,
                    "completion_tokens": completion_tokens,
                    "total_tokens": prompt_tokens + completion_tokens,
                    "model": self.model,
                    "provider": "nvidia_nim",
                    "error": None
                }
            except Exception as e:
                last_error = e
                err_str = str(e)
                # If rate-limited (429) or temporary server glitch (500/503), rotate key and back off
                is_rate_limit = "429" in err_str or "rate" in err_str.lower() or "500" in err_str or "503" in err_str
                if is_rate_limit:
                    self._rotate_key()
                    backoff = min(60, 10 * (attempt + 1))
                    logger.warning(f"RealLLMClient rate-limit/server error ({e}). Backing off for {backoff}s (Attempt {attempt+1}/{max_attempts})...")
                    time.sleep(backoff)
                else:
                    backoff = 2 * (attempt + 1)
                    logger.warning(f"RealLLMClient attempt {attempt+1}/{max_attempts} failed ({e}). Retrying in {backoff}s...")
                    time.sleep(backoff)
        
        duration = round(time.time() - start_time, 3)
        logger.error(f"RealLLMClient call failed after {max_attempts} attempts: {last_error}")
        return {
            "success": False,
            "content": "",
            "duration_seconds": duration,
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0,
            "model": self.model,
            "provider": "nvidia_nim",
            "error": str(last_error)
        }
