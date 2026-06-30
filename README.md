# Python Learning — From MERN to Python 🐍

A structured journey to learn Python from **basics to expert level**, written for developers coming from a **MERN (MongoDB, Express, React, Node.js) / JavaScript** background.

Wherever it helps, concepts are explained with **JavaScript → Python** comparisons so you can map what you already know onto new syntax.

---

## 📁 Repository Structure

| Folder | What's inside |
| ------ | ------------- |
| [`01-Python-Tutorial`](./01-Python-Tutorial) | Step-by-step lessons from basics to advanced |
| [`02-Python-Interview-Questions`](./02-Python-Interview-Questions) | Categorized interview Q&A (basic → advanced) |
| [`03-Python-Cheatsheet`](./03-Python-Cheatsheet) | Quick-reference cheatsheets for syntax & libs |
| [`04-Python-AI-Agents`](./04-Python-AI-Agents) | Building AI / agentic-AI apps in Python |
| [`05-Python-Projects`](./05-Python-Projects) | Hands-on projects to apply what you learn |
| [`06-Python-Rapidfire`](./06-Python-Rapidfire) | Fast one-liner Q&A drills for revision |

---

## 🗺️ Suggested Learning Roadmap

### Phase 1 — Foundations (Week 1–2)
- Python setup, virtual environments, `pip`
- Variables, data types, operators
- Strings, lists, tuples, dicts, sets
- Control flow & loops
- Functions & scope

### Phase 2 — Core (Week 3–4)
- Comprehensions (list/dict/set)
- Modules, packages & imports
- File I/O
- Error handling
- Object-Oriented Programming (classes, inheritance, dunder methods)

### Phase 3 — Intermediate (Week 5–6)
- Iterators & generators
- Decorators & closures
- Context managers
- `*args` / `**kwargs`
- Standard library tour (`collections`, `itertools`, `datetime`, `json`, `os`, `pathlib`)

### Phase 4 — Advanced (Week 7–8)
- Type hints & `typing`
- Async programming (`asyncio`, `async`/`await`)
- Concurrency (threads vs processes, the GIL)
- Testing (`pytest`)
- Packaging & publishing

### Phase 5 — Applied (Week 9+)
- Web APIs with **FastAPI** / **Flask**
- Data handling with **pandas**
- AI / agentic AI development
- Build the projects in `05-Python-Projects`

---

## ⚡ Quick Start

```bash
# Check your Python version (3.10+ recommended)
python3 --version

# Create a virtual environment (like node_modules, but for Python)
python3 -m venv .venv

# Activate it
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows

# Install a package
pip install requests

# Freeze dependencies (like package.json)
pip freeze > requirements.txt
```

---

## 🧠 MERN → Python: The 60-Second Mental Model

| JavaScript / Node | Python |
| ----------------- | ------ |
| `const`, `let` | just `x = 5` (no keyword) |
| `npm` / `yarn` | `pip` |
| `package.json` | `requirements.txt` / `pyproject.toml` |
| `node_modules` | virtual environment (`.venv`) |
| `{}` object | `dict` |
| `[]` array | `list` |
| `null` / `undefined` | `None` |
| `===` | `==` (Python `==` is value equality) |
| `async`/`await` | `async`/`await` (very similar!) |
| `JSON.parse` / `stringify` | `json.loads` / `json.dumps` |
| arrow fn `() => {}` | `lambda` / `def` |
| `console.log` | `print()` |

---

Happy learning! Start with [`01-Python-Tutorial`](./01-Python-Tutorial) and work your way down. 🚀
