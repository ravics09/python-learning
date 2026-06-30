# Agentic AI Frameworks Overview 🧰

Once you understand the raw agent loop (`03-simple-agent-loop.py`), frameworks save you from rebuilding plumbing: tool calling, memory, retries, streaming, and orchestration of multiple agents.

> **Advice:** build the from-scratch loop once so you understand what frameworks abstract. Then pick a framework.

## The major players

### LangChain / LangGraph
- The most popular ecosystem. **LangChain** = building blocks (LLMs, prompts, tools, memory, RAG). **LangGraph** = build agents as explicit state graphs (great for control & cycles).
- Best when: you want a large ecosystem and integrations.
- `pip install langchain langgraph langchain-openai`

### LlamaIndex
- Focused on **RAG** (Retrieval-Augmented Generation) — connecting LLMs to your own documents/data.
- Best when: your app is "chat with my data / knowledge base."
- `pip install llama-index`

### CrewAI
- **Multi-agent** orchestration: define agents with roles (researcher, writer, reviewer) that collaborate on a task.
- Best when: you want role-based teams of agents.
- `pip install crewai`

### Microsoft AutoGen
- Multi-agent **conversation** framework; agents talk to each other (and humans) to solve tasks, including code execution.
- Best when: research-style multi-agent collaboration.
- `pip install pyautogen`

### Provider-native SDKs
- **OpenAI** function calling / Assistants, **Anthropic** tool use, **Google** Gemini function calling. Lightweight, no extra framework.
- Best when: you want minimal dependencies and full control.

### Local models
- **Ollama** runs open models (Llama, Mistral, Qwen) on your machine. Great for privacy and zero API cost.
- `pip install ollama` (after installing the Ollama app)

## Core concepts you'll meet everywhere
| Concept | What it means |
| ------- | ------------- |
| **Prompt** | Instructions + context sent to the model |
| **Tool / Function calling** | Letting the LLM invoke your functions |
| **Memory** | Persisting conversation/state across turns |
| **RAG** | Retrieve relevant docs, then answer using them |
| **Embeddings** | Turning text into vectors for similarity search |
| **Vector DB** | Stores embeddings (Chroma, FAISS, Pinecone, pgvector) |
| **ReAct** | Reason + Act loop (the core agent pattern) |
| **Orchestration** | Coordinating multiple steps/agents/tools |

## A sensible learning order
1. Raw LLM calls + function calling (this folder). ✅
2. Add RAG with embeddings + a vector DB (LlamaIndex or LangChain).
3. Build a single tool-using agent (LangGraph).
4. Go multi-agent (CrewAI / AutoGen) only if your problem needs it.

## Minimal LangChain agent (reference)
```python
from langchain_openai import ChatOpenAI
from langchain.agents import create_react_agent, AgentExecutor
from langchain_core.tools import tool

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b

llm = ChatOpenAI(model="gpt-4o-mini")
# ... bind tools, create the agent graph, and invoke with a goal.
```

> Always pin versions in `requirements.txt` — these libraries evolve fast and APIs change between releases. Check the official docs for the current syntax.
