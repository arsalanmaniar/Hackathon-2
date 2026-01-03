# Quickstart Guide: Phase 1 Todo In-Memory Console App

**Feature**: Todo In-Memory Console App
**Date**: 2026-01-03

## Prerequisites

- Python 3.13 or higher
- Windows, Linux, or macOS operating system
- Terminal/console access

## Setup

1. Ensure Python 3.13+ is installed:
   ```bash
   python --version
   ```

2. Clone or navigate to the project directory

3. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

## Running the Application

1. Navigate to the project root directory
2. Execute the main application file:
   ```bash
   python src/main.py
   ```

## Using the Application

The application presents a number-based menu system:

```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
0. Exit

Enter choice (0-5):
```

### Available Operations

1. **Add Task**: Enter a task description to create a new task
   - Input: Task description text
   - Output: Confirmation with assigned task ID

2. **View Tasks**: Display all tasks with their ID, description, and status
   - Output: Numbered list of all tasks

3. **Update Task**: Modify an existing task's description
   - Input: Task ID and new description
   - Output: Confirmation of update

4. **Delete Task**: Remove a task by ID
   - Input: Task ID
   - Output: Confirmation of deletion

5. **Mark Complete**: Toggle a task's completion status
   - Input: Task ID
   - Output: Confirmation of status change

0. **Exit**: Quit the application (data will be lost)

## Error Handling

- Invalid task IDs will show an appropriate error message
- Empty task descriptions are not allowed
- Invalid menu choices will prompt for valid input

## Development

### File Structure
- `src/models.py`: Task data model
- `src/manager.py`: Task business logic
- `src/cli.py`: Command-line interface
- `src/validation.py`: Input validation
- `src/main.py`: Application entry point

### Running Tests
```bash
python -m pytest tests/
```

### Code Standards
- All functions must have type hints
- Follow PEP 8 style guidelines
- Include docstrings for public functions
- Handle all errors gracefully