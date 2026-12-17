import time
from typing import Dict, Any

class BaselinePipeline:
    """
    Unsupervised Multi-Agent Baseline (Collaborative Peer-Review / Multi-Agent Debate without DILS):
    Executes multiple agents collaborating in an unsupervised pipeline:
    - Worker Agent (Agent 1) generates initial candidate solution.
    - Peer Reviewer Agent (Agent 2) critiques and refines the solution.
    - Model Calls: 2 (Multi-Agent collaboration)
    
    KEY RESEARCH DEFICIENCIES (Absence of DILS Middleware):
    - No Dynamic Trust Memory (treats hallucinating agents as 100% trustworthy).
    - No Platt Confidence Calibration (no ECE minimization).
    - No Risk-Aware Verification Gating (blindly outputs peer consensus).
    - No Structured Failure Attribution or Cognitive Recovery.
    """
    def __init__(self, reviewer_client=None):
        self.reviewer_client = reviewer_client

    def execute_baseline(self, worker_agent, query: str, task_type: str = "") -> Dict[str, Any]:
        start_time = time.time()
        if not task_type and ("def " in query or "def " in str(worker_agent)):
            task_type = "humaneval"
        
        # 1. Agent 1 (Worker Agent) generates initial solution
        worker_res = worker_agent.solve(query)
        initial_content = worker_res.get("content", "")
        p_tok = worker_res.get("prompt_tokens", 0)
        c_tok = worker_res.get("completion_tokens", 0)
        calls = 1
        err = worker_res.get("error")

        final_content = initial_content

        def _build_review_prompt(task_t: str, q: str, init_c: str) -> str:
            if task_t == "humaneval" or "def " in q or "def " in init_c:
                return (
                    f"You are an expert Python software engineering peer reviewer.\n"
                    f"Task: {q}\n\n"
                    f"Draft Solution Proposed by Agent 1:\n{init_c}\n\n"
                    f"Review the draft solution. Provide ONLY the complete, correct Python function inside a ```python ``` block. "
                    f"Do not output conversational text, thinking steps, or explanations."
                )
            return (
                f"You are a peer reviewer agent in a multi-agent system.\n"
                f"Original Task: {q}\n\n"
                f"Draft Solution Proposed by Agent 1:\n{init_c}\n\n"
                f"Please review this draft solution, verify or refine it, and provide your final complete answer."
            )

        # 2. Agent 2 (Peer Reviewer Agent) reviews without DILS supervision
        if not err and self.reviewer_client:
            review_prompt = _build_review_prompt(task_type, query, initial_content)
            try:
                review_res = self.reviewer_client.generate(review_prompt, temperature=0.2, max_tokens=1024)
                if review_res.get("content"):
                    final_content = review_res["content"]
                p_tok += review_res.get("prompt_tokens", 0)
                c_tok += review_res.get("completion_tokens", 0)
                calls += 1
            except Exception as e:
                # If peer review fails, fallback to initial content
                pass
        elif not err and hasattr(worker_agent, "llm_client") and worker_agent.llm_client:
            # Self-peer review using worker client if dedicated reviewer client not provided
            review_prompt = _build_review_prompt(task_type, query, initial_content)
            try:
                review_res = worker_agent.llm_client.generate(review_prompt, temperature=0.2, max_tokens=1024)
                if review_res.get("content"):
                    final_content = review_res["content"]
                p_tok += review_res.get("prompt_tokens", 0)
                c_tok += review_res.get("completion_tokens", 0)
                calls += 1
            except Exception:
                pass

        duration = round(time.time() - start_time, 3)

        return {
            "content": final_content,
            "confidence": None,  # No confidence calibration in baseline
            "calibrated_confidence": None,
            "trust_score": 1.0,  # Static uncalibrated trust (blind trust)
            "verification_status": "NONE (Unsupervised Multi-Agent Peer Review)",
            "decision": "ACCEPT_BLIND_CONSENSUS",
            "retry_count": 0,
            "failure_attribution": "NONE",
            "model_calls": calls,
            "prompt_tokens": p_tok,
            "completion_tokens": c_tok,
            "total_tokens": p_tok + c_tok,
            "duration_seconds": duration,
            "error": err
        }
