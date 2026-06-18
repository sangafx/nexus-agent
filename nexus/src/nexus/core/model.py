from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from pydantic import BaseModel

class ToolCall(BaseModel):
    id: str
    name: str
    arguments: Dict[str, Any]

class Message(BaseModel):
    role: str
    content: Optional[str] = None
    tool_calls: Optional[List[ToolCall]] = None
    tool_call_id: Optional[str] = None

class LLMResponse(BaseModel):
    content: Optional[str] = None
    tool_calls: Optional[List[ToolCall]] = None
    raw: Any
    usage: Dict[str, int]

class BaseLLM(ABC):
    @abstractmethod
    async def generate(self, messages: List[Message], tools: Optional[List[Dict[str, Any]]] = None, **kwargs) -> LLMResponse:
        pass
