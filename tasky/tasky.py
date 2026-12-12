"""Tasky: a tiny command-line to-do app."""

import json
import sys
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks(path=DATA_FILE):
    if not path.exists():
        return []
    return json.loads(path.read_text())


def save_tasks(tasks, path=DATA_FILE):
    path.write_text(json.dumps(tasks, indent=2))


def next_id(tasks):
    return max((task["id"] for task in tasks), default=0) + 1


def add_task(tasks, title):
    task = {"id": next_id(tasks), "title": title, "done": False}
    tasks.append(task)
    return task


def complete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return task
    raise ValueError(f"No task with id {task_id}")

def remove_task(tasks, task_id):
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            return tasks.pop(index)
    raise ValueError(f"No task with id {task_id}")


def format_tasks(tasks):
    if not tasks:
        return "Nothing to do. Enjoy your day!"
    lines = []
    for task in tasks:
        mark = "x" if task["done"] else " "
        lines.append(f"[{mark}] {task['id']}. {task['title']}")
    return "\n".join(lines)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    tasks = load_tasks()

    if not argv or argv[0] == "list":
        print(format_tasks(tasks))
    elif argv[0] == "add" and len(argv) > 1:
        task = add_task(tasks, " ".join(argv[1:]))
        save_tasks(tasks)
        print(f"Added task {task['id']}: {task['title']}")
    elif argv[0] == "done" and len(argv) == 2:
        task = complete_task(tasks, int(argv[1]))
        save_tasks(tasks)
        print(f"Completed task {task['id']}: {task['title']}")
    elif argv[0] == "remove" and len(argv) == 2:
        task = remove_task(tasks, int(argv[1]))
        save_tasks(tasks)
        print(f"Removed task {task['id']}: {task['title']}")
    else:
        print("Usage: python tasky.py [list | add <title> | done <id>]")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
