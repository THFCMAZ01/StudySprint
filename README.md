# StudySprint

A lightweight command-line study task manager built with Python.

StudySprint is a learning project focused on practising Python fundamentals through a small, useful application.

## Implemented features

- Add tasks with a title and subject
- View saved tasks and their completion status
- Mark tasks as completed
- Validate empty task details and invalid task selections
- Save tasks locally in JSON
- Load saved tasks when the application starts
- Handle missing, empty, and invalid JSON files

## Planned features

- Add task deadlines
- Identify upcoming and overdue tasks
- Improve task organisation

## Project structure

```text
StudySprint/
├── src/
│   └── studysprint/
│       ├── __init__.py
│       └── main.py
├── tests/
│   └── test_main.py
├── data/
│   └── .gitkeep
├── .gitignore
└── README.md
```

## Requirements

- Python 3.12 or later

StudySprint currently uses Python's standard library. No third-party packages are required.

## Running the application

From the repository root:

```bash
python3 src/studysprint/main.py
```

## Running tests

From the repository root:

```bash
python3 -m unittest discover -s tests -v
```

## Project status

The initial CLI task manager is implemented, with automated tests covering its main functionality. Further features will be added incrementally.
