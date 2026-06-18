from typing import List, Dict, Any, Callable
from ..core.agent import BaseAgent
from ..core.task import Task
import asyncio

class SequentialChain:
    def __init__(self, agents: List[BaseAgent]):
        self.agents = agents

    async def run(self, initial_input: str) -> str:
        current_input = initial_input
        for agent in self.agents:
            current_input = await agent.run(current_input)
        return current_input

class ParallelFanOut:
    def __init__(self, agents: List[BaseAgent]):
        self.agents = agents

    async def run(self, input_text: str) -> List[str]:
        tasks = [agent.run(input_text) for agent in self.agents]
        return await asyncio.gather(*tasks)

class ConditionalRouter:
    def __init__(self, routes: Dict[str, BaseAgent], condition_fn: Callable[[str], str]):
        self.routes = routes
        self.condition_fn = condition_fn

    async def run(self, input_text: str) -> str:
        route_key = self.condition_fn(input_text)
        if route_key not in self.routes:
            raise ValueError(f"Route {route_key} not found")
        return await self.routes[route_key].run(input_text)
