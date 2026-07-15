# To-Do List Manager (CLI)

A simple command-line to-do list app built in Python. Add tasks with due dates and
priority levels, mark them complete, delete them, and your list is automatically saved
to a file so it's still there next time you run the program.

## Features
- Add tasks with a description, due date, and priority (low/medium/high)
- View all tasks, automatically sorted by priority and due date
- Mark tasks as complete
- Delete tasks
- Tasks persist between runs (saved to `tasks.json`)

## Requirements
- Python 3.7 or higher (no extra libraries needed — uses only the standard library)

## How to Run
1. Make sure Python is installed. Check with:
   ```bash
   python3 --version
   ```
2. Download or clone this project.
3. Open a terminal in the project folder and run:
   ```bash
   python3 todo.py
   ```
4. Follow the on-screen menu to add, view, complete, or delete tasks.

## Example
```
To-Do List Manager
1. Add task
2. View tasks
3. Mark task complete
4. Delete task
5. Quit

Choose an option (1-5): 1
Task description: Finish resume
Due date (YYYY-MM-DD, or leave blank): 2026-07-20
Priority (low/medium/high) [medium]: high
Added: "Finish resume"
```

## Project Structure
```
todo-list-cli/
├── todo.py        # Main application code
├── tasks.json      # Auto-created after you add your first task
└── README.md       # This file
```

## Possible Improvements (nice to add if you want to extend it)
- Add task categories/tags
- Add recurring tasks
- Add a simple GUI using `tkinter`
- Add color output using a library like `rich`
