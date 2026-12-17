import logging
import time
from typing import Dict, Any, List
from agents.registry import AgentRegistry
from agents.planner.planner_agent import PlannerAgent
from agents.research.research_agent import ResearchAgent
from agents.writing.writing_agent import WritingAgent
from agents.citation.citation_agent import CitationAgent
from agents.reviewer.reviewer_agent import ReviewerAgent

logger = logging.getLogger("trust_framework")

class VanillaMetaGPTOrchestrator:
    """
    Vanilla MetaGPT Baseline:
    Simulates a static Standard Operating Procedure (SOP) workflow.
    - Static, rigid step transitions
    - Role-based structured outputs
    - No dynamic retries under failures
    - No confidence calibration or Platt scaling
    - No dynamic trust updates or failure attribution
    """
    def __init__(self):
        self.registry = AgentRegistry()
        self.registry.register_agent("planner", PlannerAgent(model="google/gemma-2-2b-it"))
        self.registry.register_agent("research", ResearchAgent(model="meta/llama-3.2-11b-vision-instruct"))
        self.registry.register_agent("writing", WritingAgent(model="meta/llama-3.2-11b-vision-instruct"))
        self.registry.register_agent("citation", CitationAgent(model="google/gemma-2-2b-it"))
        self.registry.register_agent("reviewer", ReviewerAgent(model="meta/llama-3.2-11b-vision-instruct"))

    def run(self, task_spec: Dict[str, Any]) -> Dict[str, Any]:
        start_time = time.time()
        query = task_spec.get("query", "")
        
        logger.info(f"Vanilla MetaGPT: Running static SOP workflow for: '{query}'")
        
        # SOP Step 1: PRD / Structure Definition
        planner = self.registry.get_agent("planner")
        sop_1 = planner.execute({"description": f"Define SOP structure for: {query}"}, [])
        
        # SOP Step 2: Information Retrieval
        researcher = self.registry.get_agent("research")
        sop_2 = researcher.execute({"description": "Gather SOP facts"}, [{"response": sop_1.get("response", "")}])
        
        # SOP Step 3: Core Generation
        writer = self.registry.get_agent("writing")
        sop_3 = writer.execute({"description": "Generate SOP content"}, [{"response": sop_2.get("response", "")}])
        
        # SOP Step 4: Formatting & Citations
        citation_agent = self.registry.get_agent("citation")
        sop_4 = citation_agent.execute({"description": "Format citations for SOP"}, [{"response": sop_3.get("response", "")}])
        
        # SOP Step 5: Code Review / Output Approval (Static review)
        reviewer = self.registry.get_agent("reviewer")
        sop_5 = reviewer.execute({"description": "Perform SOP review"}, [{"response": sop_4.get("response", "")}])
        
        duration = time.time() - start_time
        
        return {
            "workflow_id": task_spec.get("id", "metagpt_run"),
            "query": query,
            "final_output": sop_4.get("response", ""),
            "duration_s": round(duration, 3),
            "paradigm": "Vanilla MetaGPT Static SOP",
            "supervision_active": False,
            "sop_completed": True
        }
