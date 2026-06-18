import yaml
import os
from typing import Dict, Any, List
from ..core.agent import AgentConfig, BaseAgent
from ..models.router import get_model
from ..memory.buffer import BufferMemory
from ..tools.common import FileReadTool, FileWriteTool
from ..tools.shell import BashExecTool
from ..tools.web import WebFetchTool, SearchTool
from ..tools.python import PythonExecTool

def load_agent_from_yaml(path: str) -> BaseAgent:
    with open(path, 'r') as f:
        config_data = yaml.safe_load(f)
    
    agent_config = AgentConfig(
        name=config_data["name"],
        description=config_data["description"],
        instructions=config_data["instructions"]
    )
    
    model_data = config_data.get("model", {"provider": "openai", "name": "gpt-4-turbo-preview"})
    llm = get_model(
        provider=model_data["provider"],
        model_name=model_data["name"],
        api_key=os.getenv(f"{model_data['provider'].upper()}_API_KEY")
    )
    
    tools = []
    tool_map = {
        "read_file": FileReadTool(),
        "write_file": FileWriteTool(),
        "bash_exec": BashExecTool(),
        "web_fetch": WebFetchTool(),
        "search": SearchTool(),
        "python_exec": PythonExecTool()
    }
    
    for tool_name in config_data.get("tools", []):
        if tool_name in tool_map:
            tools.append(tool_map[tool_name])
            
    memory = BufferMemory()
    
    return BaseAgent(config=agent_config, llm=llm, tools=tools, memory=memory)
