from typing import List, Dict, Any, Optional
import anthropic
from ..core.model import BaseLLM, Message, LLMResponse

class AnthropicModel(BaseLLM):
    def __init__(self, model_name: str = "claude-3-opus-20240229", api_key: str = None):
        self.client = anthropic.AsyncAnthropic(api_key=api_key)
        self.model_name = model_name

    async def generate(self, messages: List[Message], tools: Optional[List[Dict[str, Any]]] = None, **kwargs) -> LLMResponse:
        system = ""
        user_messages = []
        for m in messages:
            if m.role == "system":
                system = m.content
            else:
                user_messages.append({"role": m.role, "content": m.content})
        
        # Note: Anthropic tool calling has a specific format not fully implemented here
        # This is a simplified version for Phase 1
        response = await self.client.messages.create(
            model=self.model_name,
            system=system,
            messages=user_messages,
            max_tokens=kwargs.get("max_tokens", 4096),
            **{k: v for k, v in kwargs.items() if k != "max_tokens"}
        )
        
        content = response.content[0].text
        return LLMResponse(
            content=content,
            raw=response,
            usage={
                "prompt_tokens": response.usage.input_tokens,
                "completion_tokens": response.usage.output_tokens,
                "total_tokens": response.usage.input_tokens + response.usage.output_tokens,
            }
        )
