## Web Search Agent

This repository contains a simple NVIDIA NeMo Agent Toolkit (NAT) agent that demonstrates web search capabilities using DuckDuckGo. The agent is built using LangChain and integrates with NAT's production-ready observability and profiling features.

**📖 For detailed explanations, architecture overview, and step-by-step tutorial, please read the [blog post](https://phansiri.github.io/blog/nvidia-nat-20251101/).** The blog post provides comprehensive guidance on understanding how NAT works, why it's powerful, and how to follow along with the implementation.

## Installation

You can use either `uv` (recommended) or `pip`.

### Using uv
```bash
uv sync
source .venv/bin/activate
```

## Usage

1) Evaluate the workflow with your YAML config:

```bash
nat eval --config_file=src/web_search_agent/configs/config.yml
```

2) Run the agent with your YAML config (requires --input or --input_file):

```bash
nat run --config_file=src/web_search_agent/configs/config.yml --input 'hello world!'
nat run --config_file=src/web_search_agent/configs/config.yml --input 'Who is the current US president! Get the todays data first.'
```

3) Serve the workflow with your YAML config:

```bash
nat serve --config_file=src/web_search_agent/configs/config.yml
```

4) Test the API endpoint with curl:

```bash
# Basic request
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"input_message": "What is the current date?"}'

# Request with a web search query
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"input_message": "Who is the current US president? Get the todays data first."}'
```
