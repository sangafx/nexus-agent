# Nexus Agent Framework

A modular, multi-model AI agent framework that orchestrates specialized agents into complex workflows.

## Features
- **Multi-agent orchestration** — Chain specialized agents together (Sequential, Parallel, Conditional).
- **Model Router** — Support for OpenAI, Anthropic, and Ollama.
- **Advanced Tool System** — Built-in support for bash, python, web search, and web fetch.
- **Memory** — Short-term (buffer) and persistent memory.
- **CLI** — Run agents from the command line using YAML configurations.

## Architecture
See `ARCHITECTURE.md` in the shared directory for a deep dive.

## Installation
```bash
pip install -e .
```

## Quickstart
1. Define an agent in a YAML file (see `src/nexus/templates/`).
2. Run the agent via CLI:
```bash
nexus run src/nexus/templates/support.yaml "How do I install Nexus?"
```

## Agent Configuration
Example `researcher.yaml`:
```yaml
name: Researcher
description: Thorough web researcher
instructions: |
  Find accurate info on the topic and cite sources.
model:
  provider: openai
  name: gpt-4-turbo-preview
tools:
  - search
  - web_fetch
```
