import logging
import time
from typing import Dict, Any, List
from agents.base_agent import client
from agents.registry import AgentRegistry
from agents.planner.planner_agent import PlannerAgent
from agents.research.research_agent import ResearchAgent
from agents.writing.writing_agent import WritingAgent
from agents.citation.citation_agent import CitationAgent
from agents.reviewer.reviewer_agent import ReviewerAgent
from agents.verification.verification_agent import VerificationAgent

logger = logging.getLogger("trust_framework")

class UnsupervisedControlOrchestrator:
    """
    Lower-Bound Control Baseline:
    Executes worker agents sequentially in a standard pipeline with ZERO supervision.
    - No Dynamic Trust updates
    - No Platt Confidence Calibration
    - No NLI Verification Gating
    - No Dynamic Bypassing
    - No Failure Attribution
    """
    def __init__(self, model_map: Dict[str, str] = None):
        self.registry = AgentRegistry()
        if not model_map:
            model_map = {
                "planner": "google/gemma-2-2b-it",
                "research": "meta/llama-3.2-11b-vision-instruct",
                "writing": "meta/llama-3.2-11b-vision-instruct",
                "citation": "google/gemma-2-2b-it",
                "reviewer": "meta/llama-3.2-11b-vision-instruct",
                "verification": "meta/llama-3.2-11b-vision-instruct"
            }
            
        self.registry.register_agent("planner", PlannerAgent(model=model_map["planner"]))
        self.registry.register_agent("research", ResearchAgent(model=model_map["research"]))
        self.registry.register_agent("writing", WritingAgent(model=model_map["writing"]))
        self.registry.register_agent("citation", CitationAgent(model=model_map["citation"]))
        self.registry.register_agent("reviewer", ReviewerAgent(model=model_map["reviewer"]))
        self.registry.register_agent("verification", VerificationAgent(model=model_map["verification"]))

    def run(self, task_spec: Dict[str, Any]) -> Dict[str, Any]:
        start_time = time.time()
        query = task_spec.get("query", "")
        
        logger.info(f"Unsupervised Control: Starting raw pipeline execution for query: '{query}'")
        
        # Step 1: Planner
        planner = self.registry.get_agent("planner")
        plan_res = planner.execute({"description": query}, [])
        
        # Step 2: Research
        researcher = self.registry.get_agent("research")
        research_res = researcher.execute({"description": "Research sources for query", "keywords": [query]}, [])
        
        # Step 3: Writer
        writer = self.registry.get_agent("writing")
        writer_res = writer.execute({"description": f"Draft report on: {query}"}, [{"response": research_res.get("response", "")}])
        
        # Step 4: Citation
        citation_agent = self.registry.get_agent("citation")
        citation_res = citation_agent.execute({"description": "Add citations to draft"}, [{"response": writer_res.get("response", "")}])
        
        # Step 5: Reviewer
        reviewer = self.registry.get_agent("reviewer")
        review_res = reviewer.execute({"description": "Review final draft"}, [{"response": citation_res.get("response", "")}])
        
        duration = time.time() - start_time
        
        # Unsupervised output accept blindly
        return {
            "workflow_id": task_spec.get("id", "unsupervised_run"),
            "query": query,
            "final_output": citation_res.get("response", ""),
            "duration_s": round(duration, 3),
            "supervision_active": False,
            "status": "ACCEPTED_UNSUPERVISED",
            "trust_updates": {},
            "calibrated_confidence": writer_res.get("confidence", 0.5),
            "attribution": None
        }
