import json
import logging
from typing import List, Dict, Any
from agents.base_agent import client
from agents.planner.prompts import DECOMPOSITION_PROMPT

logger = logging.getLogger("trust_framework")

class TaskDecomposer:
    """Submodule 2: Decomposes the user query into structured subtasks with ID tags and dependency anchors."""
    def __init__(self, model: str = "nvidia/nvidia-nemotron-nano-9b-v2"):
        self.model = model

    def decompose(self, query: str) -> List[Dict[str, Any]]:
        try:
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": DECOMPOSITION_PROMPT},
                    {"role": "user", "content": f"Decompose query: '{query}'"}
                ],
                temperature=0.2,
                response_format={"type": "json_object"}
            )
            content = response.choices[0].message.content
            parsed = json.loads(content)
            
            subtasks = parsed.get("subtasks", [])
            
            # Normalize subtasks list to guarantee 'id', 'dependencies', and 'description'
            normalized = []
            for idx, t in enumerate(subtasks):
                if not isinstance(t, dict):
                    continue
                t_id = t.get("id") or t.get("task_id") or t.get("task") or t.get("number") or f"task_{idx}"
                deps = t.get("dependencies") or t.get("depends_on") or t.get("parent_tasks") or []
                if isinstance(deps, str):
                    deps = [d.strip() for d in deps.split(",") if d.strip()]
                elif not isinstance(deps, list):
                    deps = []
                
                t_copy = dict(t)
                t_copy["id"] = str(t_id)
                t_copy["dependencies"] = [str(d) for d in deps]
                if "description" not in t_copy:
                    t_copy["description"] = t.get("action") or t.get("task") or t.get("name") or "execute task"
                normalized.append(t_copy)
                
            logger.info(f"TaskDecomposer: Decomposed query into {len(normalized)} normalized subtasks.")
            return normalized
        except Exception as e:
            logger.error(f"TaskDecomposer: Decomposition error: {e}. Returning empty list.")
            return []
