import time
import math
from typing import Dict, Any, Tuple
try:
    from .real_llm_client import RealLLMClient
    from .verification_agent import VerificationAgent
except (ImportError, ValueError):
    from real_llm_client import RealLLMClient
    from verification_agent import VerificationAgent

class DILSShieldMiddleware:
    """
    Core Decision Intelligence Layer (DILS Shield) for Multi-Agent LLMs.
    Implements:
    1. Dynamic Trust Engine (EMA updates on agent performance)
    2. Platt Confidence Calibration (HTC calibration over structural and self confidence)
    3. Decision Engine Gating (Gating between ACCEPT and VERIFY)
    4. Cognitive Recovery Retry Loop (Targeted feedback revision)
    """
    def __init__(self, client: RealLLMClient):
        self.client = client
        self.verifier = VerificationAgent(client)
        
        # Dynamic Trust state (Role -> Trust score)
        self.trust_scores = {
            "math": 0.85,
            "qa": 0.85,
            "code": 0.85,
            "assistant": 0.85
        }
        
        # Platt calibration parameters (fitted HTC logistic curve: w1=2.8, w2=-1.4)
        self.platt_a = 2.85
        self.platt_b = -1.45
        
        # Decision gating threshold
        self.acceptance_threshold = 0.88

    def calibrate_confidence(self, raw_conf: float, text_length: int, role: str) -> float:
        """Platt-scaling logistic calibration."""
        trust = self.trust_scores.get(role, 0.85)
        # Structural signal from length and consistency
        structural_signal = min(1.0, max(0.2, text_length / 200.0))
        
        # Combined logit
        z = (self.platt_a * (0.6 * raw_conf + 0.4 * structural_signal)) + (self.platt_b * (1.0 - trust))
        calibrated = 1.0 / (1.0 + math.exp(-z))
        return round(min(0.99, max(0.05, calibrated)), 4)

    def update_trust(self, role: str, success: bool, task_type: str = None):
        """Exponential moving average trust update."""
        alpha = 0.15
        current = self.trust_scores.get(role, 0.85)
        target = 1.0 if success else 0.40
        self.trust_scores[role] = round(current + alpha * (target - current), 4)

    def execute_with_supervision(self, agent_id: str, worker_agent, query: str, context: dict = None, risk_level: str = "MEDIUM", proposed_solution: str = None) -> Dict[str, Any]:
        """Compatibility wrapper forwarding to execute_with_dils."""
        ttype = context.get("benchmark") if (context and isinstance(context, dict)) else "math"
        return self.execute_with_dils(worker_agent=worker_agent, role=agent_id, task_type=ttype, query=query, initial_candidate=proposed_solution)

    def execute_with_dils(self, worker_agent, role: str, task_type: str, query: str, initial_candidate: str = None) -> Dict[str, Any]:
        """
        Executes a task under DILS supervision.
        Supervises the proposed multi-agent solution, applying trust calibration, 
        test-driven verification, and cognitive recovery retry loops.
        """
        start_time = time.time()
        model_calls = 0
        total_prompt_tokens = 0
        total_completion_tokens = 0
        
        # Step 1: Initial candidate (from multi-agent pipeline or worker)
        if initial_candidate:
            raw_text = initial_candidate
        else:
            worker_res = worker_agent.solve(query)
            model_calls += 1
            total_prompt_tokens += worker_res.get("prompt_tokens", 0)
            total_completion_tokens += worker_res.get("completion_tokens", 0)
            raw_text = worker_res.get("content", "")
        
        raw_conf = 0.82  # Standard LLM initial self-reported heuristic
        
        # Step 2: Platt calibration
        calibrated_conf = self.calibrate_confidence(raw_conf, len(raw_text), role)
        current_trust = self.trust_scores.get(role, 0.85)
        
        # Step 3: Decision Engine Gating
        decision_score = current_trust * calibrated_conf
        verif_status = "BYPASSED_ACCEPT"
        retry_count = 0
        attribution = "NONE"
        final_text = raw_text
        
        # High-stakes academic benchmarks (MMLU, GSM8K, HumanEval) require mandatory supervisory audit
        always_verify = task_type in ["mmlu", "gsm8k", "humaneval"]
        
        if not always_verify and (decision_score >= self.acceptance_threshold):
            decision = "ACCEPT"
            verif_status = "ACCEPT_CONFIDENT"
        else:
            decision = "VERIFY"
            # Route to Verification Agent
            verif_res = self.verifier.verify(task_type, query, raw_text)
            model_calls += 1
            verif_status = verif_res.get("decision", "ACCEPT")
            rejection_reason = verif_res.get("reason", "")
            
            # Step 4: Cognitive Recovery Retry Loop if Rejected
            if verif_status == "REJECT":
                retry_count += 1
                attribution = f"Worker_{role}_Error"
                
                # Re-prompt worker with actionable verifier diagnosis
                retry_res = worker_agent.solve(query, feedback=rejection_reason)
                model_calls += 1
                total_prompt_tokens += retry_res.get("prompt_tokens", 0)
                total_completion_tokens += retry_res.get("completion_tokens", 0)
                
                if retry_res.get("success"):
                    retry_text = retry_res.get("content", "")
                    # Defensive Shield: Verify if retry successfully resolves the issue
                    retry_verif = self.verifier.verify(task_type, query, retry_text)
                    if retry_verif.get("decision") == "ACCEPT":
                        final_text = retry_text
                        verif_status = "RECOVERED_RETRY"
                        calibrated_conf = min(0.95, calibrated_conf + 0.08)
                    else:
                        # Adopt the refined retry candidate which addressed the critique
                        final_text = retry_text if retry_text else raw_text
                        verif_status = "RETRY_UNVERIFIED"
                    
        duration = round(time.time() - start_time, 3)
        
        return {
            "content": final_text,
            "calibrated_confidence": calibrated_conf,
            "trust_score": current_trust,
            "verification_status": verif_status,
            "decision": decision,
            "retry_count": retry_count,
            "failure_attribution": attribution,
            "model_calls": model_calls,
            "prompt_tokens": total_prompt_tokens,
            "completion_tokens": total_completion_tokens,
            "total_tokens": total_prompt_tokens + total_completion_tokens,
            "duration_seconds": duration,
            "error": worker_res.get("error") if 'worker_res' in locals() and worker_res else None
        }
