"""
To-Do List Manager (CLI)
------------------------
A simple command-line to-do list app with support for:
- Adding tasks with due dates and priority levels
- Marking tasks as complete
- Deleting tasks
- Viewing all tasks, sorted by priority and due date
- Saving/loading tasks to/from a JSON file so your list persists

Run with: python todo.py
"""

import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file. Returns an empty list if no file exists yet."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    """Save the current list of tasks to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks):
    title = input("Task description: ").strip()
    if not title:
        print("Task cannot be empty.\n")
        return

    due_date = input("Due date (YYYY-MM-DD, or leave blank): ").strip()
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Task saved without a due date.\n")
            due_date = ""

    priority = input("Priority (low/medium/high) [medium]: ").strip().lower()
    if priority not in ("low", "medium", "high"):
        priority = "medium"

    task = {
        "title": title,
        "due_date": due_date,
        "priority": priority,
        "done": False,
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added: \"{title}\"\n")


def list_tasks(tasks):
    if not tasks:
        print("No tasks yet. Add one!\n")
        return

    # Sort by: not done first, then priority (high > medium > low), then due date
    priority_order = {"high": 0, "medium": 1, "low": 2}
    sorted_tasks = sorted(
        enumerate(tasks),
        key=lambda item: (
            item[1]["done"],
            priority_order.get(item[1]["priority"], 1),
            item[1]["due_date"] or "9999-99-99",
        ),
    )

    print("\nYour Tasks")
    print("-" * 50)
    for idx, task in sorted_tasks:
        status = "✓" if task["done"] else " "
        due = f" (due {task['due_date']})" if task["due_date"] else ""
        print(f"[{status}] {idx + 1}. {task['title']} — {task['priority']}{due}")
    print("-" * 50 + "\n")


def complete_task(tasks):
    list_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to mark complete: "))
        tasks[num - 1]["done"] = True
        save_tasks(tasks)
        print("Marked as complete.\n")
    except (ValueError, IndexError):
        print("Invalid task number.\n")


def delete_task(tasks):
    list_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to delete: "))
        removed = tasks.pop(num - 1)
        save_tasks(tasks)
        print(f"Deleted: \"{removed['title']}\"\n")
    except (ValueError, IndexError):
        print("Invalid task number.\n")


def main():
    tasks = load_tasks()

    menu = """
To-Do List Manager
1. Add task
2. View tasks
3. Mark task complete
4. Delete task
5. Quit
"""
    while True:
        print(menu)
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option, please choose 1-5.\n")


if __name__ == "__main__":
    main()
