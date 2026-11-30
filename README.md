# StudySprint

A lightweight command-line study task manager built with Python.

StudySprint is a learning project focused on practising Python fundamentals through a small, useful application.

## Planned features

- Add tasks with a title, subject, and deadline
- View and organise tasks
- Mark tasks as complete
- Identify upcoming and overdue tasks
- Save tasks locally in JSON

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

The first version will use Python's standard library, so no third-party packages are required.

## Running the application

From the repository root:

```bash
python3 src/studysprint/main.py
```

## Development

Run the test suite with:

```bash
python3 -m unittest discover -s tests
```

## Project status

Early development. Features will be added incrementally, with tests and documentation as the project grows.
