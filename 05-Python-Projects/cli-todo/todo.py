"""
CLI To-Do App — a complete, runnable starter project
=====================================================

A command-line task manager that persists tasks to a JSON file.
It demonstrates many fundamentals working together:
  - functions & a main() entry point
  - argparse (building a real CLI)
  - reading/writing JSON files (pathlib + json)
  - dicts, lists, comprehensions
  - error handling

USAGE
-----
    python3 todo.py add "Learn Python decorators"
    python3 todo.py list
    python3 todo.py done 1
    python3 todo.py remove 1
    python3 todo.py clear

Tasks are saved next to this script in `tasks.json`.
"""

import argparse
import json
from datetime import datetime
from pathlib import Path

# Store the data file next to this script, regardless of where it's run from.
DATA_FILE = Path(__file__).parent / "tasks.json"


# ---------------------------------------------------------------------------
# Persistence helpers
# ---------------------------------------------------------------------------
def load_tasks() -> list[dict]:
    """Read tasks from the JSON file (returns [] if missing/corrupt)."""
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text())
    except json.JSONDecodeError:
        print("⚠️  tasks.json is corrupt — starting fresh.")
        return []


def save_tasks(tasks: list[dict]) -> None:
    """Write tasks back to the JSON file with nice indentation."""
    DATA_FILE.write_text(json.dumps(tasks, indent=2))


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------
def add_task(text: str) -> None:
    tasks = load_tasks()
    new_id = max((t["id"] for t in tasks), default=0) + 1
    tasks.append({
        "id": new_id,
        "text": text,
        "done": False,
        "created": datetime.now().isoformat(timespec="seconds"),
    })
    save_tasks(tasks)
    print(f"➕ Added task #{new_id}: {text}")


def list_tasks() -> None:
    tasks = load_tasks()
    if not tasks:
        print("📭 No tasks yet. Add one with:  python3 todo.py add \"...\"")
        return
    print("\n📋 Your tasks:")
    for t in tasks:
        mark = "✅" if t["done"] else "⬜"
        print(f"  {mark} [{t['id']}] {t['text']}")
    pending = sum(1 for t in tasks if not t["done"])
    print(f"\n  {pending} pending / {len(tasks)} total\n")


def complete_task(task_id: int) -> None:
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"✅ Completed task #{task_id}: {t['text']}")
            return
    print(f"❌ No task with id {task_id}")


def remove_task(task_id: int) -> None:
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print(f"❌ No task with id {task_id}")
        return
    save_tasks(new_tasks)
    print(f"🗑️  Removed task #{task_id}")


def clear_tasks() -> None:
    save_tasks([])
    print("🧹 Cleared all tasks.")


# ---------------------------------------------------------------------------
# CLI wiring with argparse
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="A simple CLI to-do manager.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a new task")
    p_add.add_argument("text", help="The task description")

    sub.add_parser("list", help="List all tasks")

    p_done = sub.add_parser("done", help="Mark a task as done")
    p_done.add_argument("id", type=int, help="Task id")

    p_rm = sub.add_parser("remove", help="Remove a task")
    p_rm.add_argument("id", type=int, help="Task id")

    sub.add_parser("clear", help="Remove all tasks")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "add":
        add_task(args.text)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        complete_task(args.id)
    elif args.command == "remove":
        remove_task(args.id)
    elif args.command == "clear":
        clear_tasks()


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# EXTEND IT YOURSELF
#   - Add priorities (low/med/high) and sort the list by priority.
#   - Add a `--due` date and highlight overdue tasks.
#   - Add an `edit <id> "new text"` command.
#   - Swap JSON storage for SQLite using the `sqlite3` module.
# ---------------------------------------------------------------------------
