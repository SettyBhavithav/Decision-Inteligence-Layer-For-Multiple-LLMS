import logging
from typing import Dict, Any, Optional, List

logger = logging.getLogger("trust_framework")

class AgentRegistry:
    def __init__(self):
        self._agents: Dict[str, Any] = {}

    def clear(self):
        self._agents.clear()

    def register_agent(self, role: str, agent: Any):
        role_key = role.lower()
        self._agents[role_key] = agent
        logger.info(f"AgentRegistry: Registered agent '{getattr(agent, 'name', role)}' under role '{role_key}'")

    def register(self, role: str, agent: Any):
        self.register_agent(role, agent)

    def get_agent(self, role: str) -> Optional[Any]:
        return self._agents.get(role.lower())

    def list_roles(self) -> List[str]:
        return list(self._agents.keys())
