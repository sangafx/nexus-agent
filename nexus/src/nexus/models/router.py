from typing import Optional
from .openai import OpenAIModel
from .anthropic import AnthropicModel
from .ollama import OllamaModel
from ..core.model import BaseLLM

def get_model(provider: str, model_name: str, api_key: Optional[str] = None, base_url: Optional[str] = None) -> BaseLLM:
    if provider == "openai":
        return OpenAIModel(model_name=model_name, api_key=api_key)
    elif provider == "anthropic":
        return AnthropicModel(model_name=model_name, api_key=api_key)
    elif provider == "ollama":
        return OllamaModel(model_name=model_name, base_url=base_url or "http://localhost:11434")
    else:
        raise ValueError(f"Unsupported provider: {provider}")
