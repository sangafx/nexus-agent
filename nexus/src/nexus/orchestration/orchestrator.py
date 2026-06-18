from typing import List, Dict, Any, Optional
from ..core.agent import BaseAgent
from ..core.task import Task

class Orchestrator:
    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}

    def register_agent(self, agent: BaseAgent):
        self.agents[agent.config.name] = agent

    async def run_task(self, agent_name: str, task: Task) -> str:
        if agent_name not in self.agents:
            raise ValueError(f"Agent {agent_name} not found")
        
        agent = self.agents[agent_name]
        result = await agent.run(task.description)
        task.status = "completed"
        task.result = result
        return result
