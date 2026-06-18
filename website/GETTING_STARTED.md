# Getting Started with Nexus

**Nexus** is a modular, multi-model AI agent framework that orchestrates free/open-source LLMs, tool-calling, and memory to tackle complex, multi-step workflows — all without monthly subscription costs.

## Prerequisites

- Python 3.10+
- pip

## Install

```bash
pip install nexus-agent
```

Optional: Install with specific LLM provider support:

```bash
pip install nexus-agent[openai]      # OpenAI (GPT-4, etc.)
pip install nexus-agent[anthropic]   # Anthropic (Claude)
pip install nexus-agent[all]         # All providers
```

## Run Your First Agent in 3 Minutes

### 1. (Optional) Pull a local model with Ollama

```bash
# Install Ollama from https://ollama.ai, then:
ollama pull mistral
```

### 2. Create an agent

Create a file called `my_agent.py`:

```python
from nexus import Agent

agent = Agent(
    model="ollama/mistral",          # Free local model
    system_prompt="You are a helpful assistant."
)

response = agent.run("What is Nexus? Explain it in one sentence.")
print(response)
```

### 3. Run it

```bash
python my_agent.py
```

That's it! 🎉

## Next Steps

- **[Read the Quickstart Docs](docs/quickstart.html)** — Step-by-step guide with more detail
- **[Core Concepts](docs/core-concepts.html)** — Learn about Agents, Tools, Memory, and Models
- **[Examples](docs/examples.html)** — Real-world agent configurations
- **[API Reference](docs/api-reference.html)** — Complete API documentation

## Using Different Models

```python
# Free local model (requires Ollama)
agent = Agent(model="ollama/mistral")

# OpenAI
agent = Agent(model="openai/gpt-4")

# Anthropic
agent = Agent(model="anthropic/claude-3-opus")
```

## Chaining Agents

```python
from nexus import Agent, Chain

researcher = Agent(model="ollama/mistral", tools=["web_search"])
writer = Agent(model="openai/gpt-4")

pipeline = Chain([researcher, writer])
result = pipeline.run("Research quantum computing breakthroughs in 2025")
```

## Need Help?

- [GitHub Issues](https://github.com/nexus-agent/nexus/issues)
- [Documentation](docs/)

---

*Nexus is MIT licensed. Free to use, modify, and distribute.*