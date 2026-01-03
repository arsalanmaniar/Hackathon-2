"""
Validation functions and custom exception classes for the Todo Console Application.
"""
# Task T008: Implement ValidationError and TaskNotFoundError exception classes in src/validation.py
# Task T009: Implement validate_task_description function in src/validation.py
# Task T010: Implement validate_task_id function in src/validation.py
# Task T058: Implement comprehensive input validation in src/validation.py


class ValidationError(Exception):
    """
    Exception raised when validation fails for user input.
    """
    pass


class TaskNotFoundError(Exception):
    """
    Exception raised when a task with a given ID is not found.
    """
    pass


def validate_task_description(description: str) -> bool:
    """
    Validate that a task description is not empty or contains only whitespace.

    Args:
        description (str): The task description to validate

    Returns:
        bool: True if the description is valid, False otherwise

    Raises:
        ValidationError: If the description is empty or contains only whitespace
    """
    if not description or not description.strip():
        raise ValidationError("Task description cannot be empty or contain only whitespace")
    return True


def validate_task_id(task_id: int) -> bool:
    """
    Validate that a task ID is a positive integer.

    Args:
        task_id (int): The task ID to validate

    Returns:
        bool: True if the ID is valid, False otherwise

    Raises:
        ValidationError: If the ID is not a positive integer
    """
    if not isinstance(task_id, int) or task_id <= 0:
        raise ValidationError(f"Task ID must be a positive integer, got {task_id}")
    return True