# CLI To-Do App 📋

A complete, runnable command-line task manager that saves tasks to a JSON file. Great first project to study how real Python programs are structured.

## Run it
```bash
cd 05-Python-Projects/cli-todo

python3 todo.py add "Learn Python decorators"
python3 todo.py add "Build a FastAPI endpoint"
python3 todo.py list
python3 todo.py done 1
python3 todo.py remove 2
python3 todo.py clear
```

## What it teaches
- Building a real CLI with `argparse` (subcommands + arguments)
- Reading/writing JSON with `pathlib` + `json`
- Working with lists of dicts, comprehensions, and generator expressions
- A clean `main()` + `if __name__ == "__main__"` entry point

## Files
- `todo.py` — the app
- `tasks.json` — created automatically on first `add` (ignored by git)

## Ideas to extend it
- Add task **priorities** and sort by them
- Add **due dates** and flag overdue tasks
- Add an **edit** command
- Replace JSON with **SQLite** (`sqlite3` module)
