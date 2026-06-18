from typing import List, Dict, Any, Optional
import httpx
from ..core.model import BaseLLM, Message, LLMResponse

class OllamaModel(BaseLLM):
    def __init__(self, model_name: str = "llama3", base_url: str = "http://localhost:11434"):
        self.model_name = model_name
        self.base_url = f"{base_url}/api/chat"

    async def generate(self, messages: List[Message], tools: Optional[List[Dict[str, Any]]] = None, **kwargs) -> LLMResponse:
        payload = {
            "model": self.model_name,
            "messages": [m.model_dump(exclude_none=True) for m in messages],
            "stream": False,
            "options": kwargs
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(self.base_url, json=payload, timeout=60.0)
            response.raise_for_status()
            data = response.json()
            
        content = data["message"]["content"]
        return LLMResponse(
            content=content,
            raw=data,
            usage={
                "prompt_tokens": data.get("prompt_eval_count", 0),
                "completion_tokens": data.get("eval_count", 0),
                "total_tokens": data.get("prompt_eval_count", 0) + data.get("eval_count", 0),
            }
        )
