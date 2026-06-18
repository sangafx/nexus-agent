import pytest
from nexus.core.agent import AgentConfig, BaseAgent
from nexus.models.router import get_model
from nexus.memory.buffer import BufferMemory

def test_agent_init():
    config = AgentConfig(name="Test", description="Test", instructions="Test")
    llm = None 
    agent = BaseAgent(config, llm)
    assert agent.config.name == "Test"
