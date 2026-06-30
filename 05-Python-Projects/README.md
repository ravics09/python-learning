# 05 — Python Projects 🛠️

Learning sticks when you build. This folder has a **graded list of project ideas** (beginner → advanced) plus a **complete, runnable starter project** so you have a working example to study.

## How to use
1. Pick a project at your current level.
2. Try to build it yourself before looking at any solution.
3. Commit each project in its own subfolder.

## Included starter project
- [`cli-todo/`](./cli-todo) — a fully working command-line To-Do app with JSON persistence. Study it, run it, then extend it.

---

## 🟢 Beginner projects
- **Number guessing game** — random number + input loop. (covers loops, conditionals, `input`, `random`)
- **Temperature converter** — C↔F↔K. (functions, arithmetic)
- **Tip calculator / EMI calculator** — (input parsing, formatting)
- **Word & character counter** — read text, count. (strings, dicts, `Counter`)
- **Password generator** — (`random`, `string` module)
- **CLI To-Do app** — ✅ included as the starter project below.

## 🟡 Intermediate projects
- **Expense tracker (CLI)** — categories, totals, persist to JSON/CSV.
- **Markdown → HTML converter** — parse and transform text.
- **Web scraper** — pull data from a page with `requests` + `beautifulsoup4`.
- **Weather CLI** — call a public weather API with `requests`.
- **REST API with FastAPI** — CRUD endpoints (your Express → FastAPI moment!).
- **File organizer** — sort files into folders by type using `pathlib`/`shutil`.

## 🔴 Advanced projects
- **URL shortener** — FastAPI + SQLite/PostgreSQL + SQLAlchemy.
- **Blog/REST API with auth** — JWT auth, password hashing, DB models.
- **Async web crawler** — `asyncio` + `aiohttp`, concurrency control.
- **Real-time chat** — WebSockets with FastAPI.
- **Data dashboard** — `pandas` + `streamlit` to visualize a dataset.

## 🤖 AI / Agentic projects (pairs with folder 04)
- **PDF Q&A bot (RAG)** — embed a PDF, answer questions about it.
- **Personal research agent** — agent that searches the web + summarizes.
- **Customer-support agent** — tool-using agent over a FAQ knowledge base.
- **Multi-agent content team** — researcher + writer + editor (CrewAI).

---

## Recommended stack as you grow
| Need | Library |
| ---- | ------- |
| HTTP requests | `requests` / `httpx` |
| Web API | `fastapi` + `uvicorn` |
| HTML parsing | `beautifulsoup4` |
| Data analysis | `pandas`, `numpy` |
| DB / ORM | `sqlalchemy`, `sqlite3` |
| CLI building | `argparse`, `typer`, `rich` |
| Testing | `pytest` |
| Env config | `python-dotenv` |
