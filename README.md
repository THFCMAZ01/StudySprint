# StudySprint

A small command-line study task manager built with Python. StudySprint helps students keep track of assignments and study tasks, their subjects, deadlines and completion status.

## Current features

- Add a study task with a title and subject
- Optionally set a deadline (`YYYY-MM-DD`)
- View all tasks and their completion status
- Mark a task as completed
- Validate required fields, dates and task IDs

## Requirements

- Python 3.10 or newer

No third-party packages are required for the current version.

## Run locally

```bash
git clone https://github.com/THFCMAZ01/StudySprint.git
cd StudySprint
PYTHONPATH=src python -m studysprint
```

## Project structure

```text
StudySprint/
├── src/
│   └── studysprint/
│       ├── __init__.py
│       ├── __main__.py
│       └── task.py
├── .gitignore
└── README.md
```

## Current limitation

Tasks are currently stored in memory. They disappear when the application exits. Persistent JSON storage and automated tests are planned next.

## Learning goals

This project is being developed incrementally to practise Python fundamentals, functions, modules, data classes, input validation, date handling, file storage and automated testing.
