from typing import List, Optional
from pydantic import BaseModel, ConfigDict
from .model import BaseLLM, Message, ToolCall
from .tool import BaseTool
from .memory import BaseMemory

class AgentConfig(BaseModel):
    name: str
    description: str
    instructions: str
    model_config = ConfigDict(arbitrary_types_allowed=True)

class BaseAgent:
    def __init__(
        self,
        config: AgentConfig,
        llm: BaseLLM,
        memory: Optional[BaseMemory] = None,
        tools: Optional[List[BaseTool]] = None
    ):
        self.config = config
        self.llm = llm
        self.memory = memory
        self.tools = tools or []

    async def run(self, input_text: str, max_iterations: int = 10) -> str:
        if self.memory:
            await self.memory.add(Message(role="user", content=input_text))
        
        system_message = Message(role="system", content=self.config.instructions)
        
        for i in range(max_iterations):
            messages = [system_message]
            if self.memory:
                messages.extend(await self.memory.get_all())
            else:
                messages.append(Message(role="user", content=input_text))
            
            # Prepare tools for LLM
            tools_spec = [t.metadata.model_dump() for t in self.tools] if self.tools else None
            
            try:
                response = await self.llm.generate(messages, tools=tools_spec)
            except Exception as e:
                return f"Error from LLM: {str(e)}"
            
            # Handle assistant message
            assistant_msg = Message(
                role="assistant", 
                content=response.content, 
                tool_calls=response.tool_calls
            )
            if self.memory:
                await self.memory.add(assistant_msg)
            
            if not response.tool_calls:
                return response.content or "No response from model."

            # Execute tool calls
            for tool_call in response.tool_calls:
                tool = next((t for t in self.tools if t.metadata.name == tool_call.name), None)
                if tool:
                    try:
                        observation = await tool.execute(**tool_call.arguments)
                        obs_msg = Message(
                            role="tool", 
                            content=str(observation), 
                            tool_call_id=tool_call.id
                        )
                        if self.memory:
                            await self.memory.add(obs_msg)
                    except Exception as e:
                        error_msg = Message(
                            role="tool", 
                            content=f"Error executing tool {tool_call.name}: {str(e)}", 
                            tool_call_id=tool_call.id
                        )
                        if self.memory:
                            await self.memory.add(error_msg)
                else:
                    error_msg = Message(
                        role="tool", 
                        content=f"Tool {tool_call.name} not found.", 
                        tool_call_id=tool_call.id
                    )
                    if self.memory:
                        await self.memory.add(error_msg)

        return "Reached maximum iterations without a final answer."
