"""
Legal Domain Base Agent with MiniMax-M3, Nemotron-550B, Llama-11B & Nemoguard-8B
Uses mandatory OpenRouter headers, safe null-checks, and NVIDIA NIM failover clients.
Leaves core research agents/base_agent.py 100% untouched.
"""

import os
import sys
import json
import time
import logging
from typing import Dict, Any
from openai import OpenAI

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if WORKSPACE_ROOT not in sys.path:
    sys.path.insert(0, WORKSPACE_ROOT)

from agents.base_agent import PRIMARY_NIM_KEY, SECONDARY_NIM_KEY
from domains.legal.legal_agent_prompts import (
    LEGAL_PLANNER_PROMPT, LEGAL_RESEARCH_PROMPT,
    LEGAL_WRITER_PROMPT, LEGAL_VERIFIER_PROMPT
)

logger = logging.getLogger("trust_framework.legal")

# Dedicated OpenRouter Keys
OR_KEYS = [
    os.environ.get("OPENROUTER_API_KEY_1", ""),
    os.environ.get("OPENROUTER_API_KEY_2", ""),
    os.environ.get("OPENROUTER_API_KEY_3", ""),
    os.environ.get("OPENROUTER_API_KEY_4", "")
]

# 100% Active Heterogeneous & Homogeneous Model Assignments
MODEL_SUITES = {
    "Homogeneous_Llama11B": {
        "planner": "meta/llama-3.2-11b-vision-instruct",
        "research": "meta/llama-3.2-11b-vision-instruct",
        "writing": "meta/llama-3.2-11b-vision-instruct",
        "verifier": "meta/llama-3.2-11b-vision-instruct"
    },
    "Homogeneous_Nemotron30B": {
        "planner": "nvidia/nemotron-3.5-lightning-30b-a3b",
        "research": "nvidia/nemotron-3.5-lightning-30b-a3b",
        "writing": "nvidia/nemotron-3.5-lightning-30b-a3b",
        "verifier": "nvidia/nemotron-3.5-lightning-30b-a3b"
    },
    "Homogeneous_nemotron-3-nano-30b-a3b": {
        "planner": "nvidia/nemotron-3-nano-30b-a3b",
        "research": "nvidia/nemotron-3-nano-30b-a3b",
        "writing": "nvidia/nemotron-3-nano-30b-a3b",
        "verifier": "nvidia/nemotron-3-nano-30b-a3b"
    },
    "Heterogeneous_MultiCompany_4Distinct": {
        "planner": "minimax/minimax-m3:free",                       # 1. MiniMax AI (1M MoE Planner - OpenRouter)
        "research": "nvidia/nemotron-3-nano-30b-a3b",              # 2. NVIDIA Nano 30B (Fast Researcher - 0.32s)
        "writing": "nvidia/nemotron-3.5-lightning-30b-a3b",        # 3. NVIDIA Lightning 30B (Writer - 16s)
        "verifier": "meta/llama-3.2-11b-vision-instruct"           # 4. Meta AI 11B (Verifier - 1.43s)
    }
}

class LegalBaseAgent:
    """Legal Base Agent with Safe Null-Checks & Auto-Failover."""
    def __init__(self, name: str, role: str, model: str = "minimax/minimax-m3:free"):
        self.name = name
        self.role = role.lower()
        self.model = model
        
        if "planner" in self.role:
            self.system_prompt = LEGAL_PLANNER_PROMPT
        elif "research" in self.role:
            self.system_prompt = LEGAL_RESEARCH_PROMPT
        elif "write" in self.role:
            self.system_prompt = LEGAL_WRITER_PROMPT
        elif "verify" in self.role or "audit" in self.role:
            self.system_prompt = LEGAL_VERIFIER_PROMPT
        else:
            self.system_prompt = LEGAL_RESEARCH_PROMPT

    def _get_clients(self):
        clients = []
        if ":free" in self.model or "minimax" in self.model or "openrouter" in self.model:
            for k in OR_KEYS:
                clients.append(OpenAI(
                    base_url="https://openrouter.ai/api/v1",
                    api_key=k,
                    default_headers={
                        "HTTP-Referer": "https://github.com/SettyBhavithav/Multi-llm",
                        "X-Title": "Multi-LLM Trust Framework"
                    },
                    timeout=180.0
                ))
        else:
            clients.append(OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=PRIMARY_NIM_KEY, timeout=180.0))
            clients.append(OpenAI(base_url="https://integrate.api.nvidia.com/v1", api_key=SECONDARY_NIM_KEY, timeout=180.0))
        return clients

    def execute_legal_task(self, query: str, ground_truth: str = "") -> Dict[str, Any]:
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": f"Reference Legal Statutes & Contracts:\n{ground_truth}\n\nTask Query:\n{query}"}
        ]
        
        clients = self._get_clients()
        for attempt in range(4):
            client = clients[attempt % len(clients)]
            try:
                response = client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=0.2
                )
                if response and response.choices and len(response.choices) > 0 and response.choices[0].message:
                    text = response.choices[0].message.content or ""
                    if text.strip():
                        return {
                            "agent_name": self.name,
                            "role": self.role,
                            "model_used": self.model,
                            "response": text,
                            "confidence": 0.91,
                            "status": "SUCCESS"
                        }
                logger.warning(f"Empty response from {self.model} on attempt {attempt+1}, retrying...")
                time.sleep(3.0)
            except Exception as e:
                err_str = str(e)
                if "429" in err_str or "rate-limited" in err_str:
                    logger.warning(f"LegalBaseAgent '{self.name}' rate-limited ({self.model}), retrying after 6s...")
                    time.sleep(6.0)
                    continue
                else:
                    logger.warning(f"LegalBaseAgent '{self.name}' ({self.model}) error: {e}")
                    time.sleep(2.0)
                    continue

        return {
            "agent_name": self.name,
            "role": self.role,
            "model_used": self.model,
            "response": "Legal compliance error after retries.",
            "confidence": 0.30,
            "status": "FAILED"
        }
