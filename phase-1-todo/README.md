# Phase 1 Todo In-Memory Console App

A simple console-based todo application with in-memory storage, built with Python 3.13+.

## Features

- Add new tasks
- View all tasks
- Update task descriptions
- Delete tasks
- Mark tasks as complete/incomplete
- Sequential ID assignment
- Input validation
- Error handling

## Requirements

- Python 3.13+
- Windows, Linux, or macOS

## Setup

1. Create and activate virtual environment:
   ```bash
   uv venv .venv
   source .venv/Scripts/activate  # On Windows: .venv\Scripts\activate
   ```

2. The application uses only Python standard library, no additional packages needed.

## Usage

Run the application:
```bash
python src/main.py
```

The application will present a number-based menu system:
- 1. Add Task
- 2. View Tasks
- 3. Update Task
- 4. Delete Task
- 5. Mark Complete
- 0. Exit

## Project Structure

```
src/
├── models.py      # Task and TaskList classes
├── manager.py     # Business logic for task operations
├── cli.py         # CLI interface and menu system
├── validation.py  # Input validation and custom exceptions
└── main.py        # Application entry point
```

## Testing

Run the test suite:
```bash
python test_app.py
```

## Notes

- Data is stored in-memory only (no persistence)
- Tasks are lost when the application exits
- Sequential IDs are preserved even after task deletion