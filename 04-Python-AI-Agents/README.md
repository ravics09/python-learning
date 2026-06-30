# 04 — Python with AI / Agentic AI 🤖

Python is the dominant language for AI. This folder takes you from "call an LLM" to "build an autonomous agent that uses tools."

> **Prerequisite:** finish `01-Python-Tutorial` lessons 1–9 first (especially functions, dicts, classes, and decorators).

## What is "Agentic AI"?
A normal LLM call is one-shot: prompt in → text out. An **AI agent** wraps an LLM in a loop that can:
1. **Reason** about a goal,
2. **Choose tools** (functions, APIs, search, code execution),
3. **Act** by calling them,
4. **Observe** results, and
5. **Repeat** until the goal is done.

This loop (often called **ReAct** = Reason + Act) is what makes an agent feel "autonomous."

## Learning path

| # | File | Topic |
| - | ---- | ----- |
| 01 | [`01-llm-basics.py`](./01-llm-basics.py) | Calling an LLM API (the foundation) |
| 02 | [`02-tools-and-function-calling.py`](./02-tools-and-function-calling.py) | Giving the LLM tools to call |
| 03 | [`03-simple-agent-loop.py`](./03-simple-agent-loop.py) | A minimal agent loop from scratch (no framework) |
| 04 | [`04-frameworks-overview.md`](./04-frameworks-overview.md) | LangChain, LlamaIndex, CrewAI, etc. |

## The ecosystem at a glance
- **LLM SDKs:** `openai`, `anthropic`, `google-generativeai`, `ollama` (local models)
- **Agent frameworks:** LangChain / LangGraph, LlamaIndex, CrewAI, AutoGen, Strands
- **Vector DBs (for RAG/memory):** Chroma, FAISS, Pinecone, pgvector
- **Data/ML:** `numpy`, `pandas`, `scikit-learn`, `pytorch`, `transformers`

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install openai python-dotenv
# put your key in a .env file:  OPENAI_API_KEY=sk-...
```

> The example scripts are written to **degrade gracefully**: if no API key is set, they explain what they *would* do and run a mock instead, so you can read and run them safely without spending anything.
