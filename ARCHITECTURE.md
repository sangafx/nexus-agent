# Nexus Agent Framework Architecture

## Overview
Nexus is a modular, multi-model AI agent framework designed for orchestrating specialized agents into complex workflows. It prioritizes flexibility, extensibility, and cost-effectiveness by supporting both proprietary (OpenAI, Anthropic) and open-source (Ollama) LLMs.

## Core Components

### 1. Model Layer
- **BaseLLM**: Abstract interface for text generation and tool calling.
- **Implementations**: OpenAI, Anthropic, Ollama.
- **Router**: Dispatches requests to specific models based on agent configuration.

### 2. Agent Core
- **Agent**: The primary execution unit. Encapsulates a model, memory, and a set of tools.
- **AgentRuntime**: Manages the execution loop (Perceive -> Think -> Act -> Observe).
- **Config**: YAML-based configuration for defining agent personality, instructions, and parameters.

### 3. Tool System
- **BaseTool**: Abstract class for defining tools with automatic schema generation for LLMs.
- **Built-in Tools**:
    - `file_read` / `file_write`: Filesystem operations.
    - `bash_exec`: Shell command execution.
    - `python_exec`: Dynamic Python code execution.
    - `web_fetch`: HTTP client for web content retrieval.
    - `search`: Web search integration.

### 4. Memory System
- **Short-term**: In-memory conversation buffer for immediate context.
- **Long-term**: Persistent storage (JSON/SQLite) for maintaining state across sessions.

### 5. Orchestration
- **Sequential**: Chaining agents where the output of one is the input to the next.
- **Parallel**: Executing multiple agents concurrently for independent sub-tasks.
- **Conditional**: Routing tasks based on logic or agent output.

## Data Flow
1. **Input**: Task description provided via CLI or API.
2. **Orchestrator**: Determines which agent(s) should handle the task.
3. **Agent Loop**:
    - **Perceive**: Gather context from memory and tools.
    - **Think**: Model generates a plan or a direct response.
    - **Act**: If a tool is requested, execute it and gather observation.
    - **Observe**: Feed tool results back to the model.
4. **Output**: Final result returned to the user or next agent in the chain.

## Module Structure
```
src/nexus/
├── core/           # Base abstractions (Agent, Tool, Memory, LLM)
├── models/         # Model implementations (OpenAI, Anthropic, Ollama)
├── tools/          # Built-in tool implementations
├── memory/         # Memory implementations
├── orchestration/  # Orchestration patterns
├── cli/            # Command-line interface
└── utils/          # Configuration and helper utilities
```
