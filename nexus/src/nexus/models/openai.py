from typing import List, Dict, Any, Optional
import openai
from ..core.model import BaseLLM, Message, LLMResponse, ToolCall

class OpenAIModel(BaseLLM):
    def __init__(self, model_name: str = "gpt-4-turbo-preview", api_key: str = None):
        self.client = openai.AsyncOpenAI(api_key=api_key)
        self.model_name = model_name

    async def generate(self, messages: List[Message], tools: Optional[List[Dict[str, Any]]] = None, **kwargs) -> LLMResponse:
        openai_messages = []
        for m in messages:
            msg = {"role": m.role}
            if m.content is not None:
                msg["content"] = m.content
            if m.tool_calls:
                msg["tool_calls"] = [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {"name": tc.name, "arguments": str(tc.arguments)}
                    } for tc in m.tool_calls
                ]
            if m.tool_call_id:
                msg["tool_call_id"] = m.tool_call_id
                msg["role"] = "tool" # OpenAI expects 'tool' role for tool responses
            openai_messages.append(msg)

        payload = {
            "model": self.model_name,
            "messages": openai_messages,
            **kwargs
        }
        if tools:
            payload["tools"] = [{"type": "function", "function": t} for t in tools]

        response = await self.client.chat.completions.create(**payload)
        
        choice = response.choices[0]
        content = choice.message.content
        tool_calls = None
        if choice.message.tool_calls:
            import json
            tool_calls = [
                ToolCall(
                    id=tc.id,
                    name=tc.function.name,
                    arguments=json.loads(tc.function.arguments)
                ) for tc in choice.message.tool_calls
            ]

        return LLMResponse(
            content=content,
            tool_calls=tool_calls,
            raw=response,
            usage={
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens,
            }
        )
