"""
Business logic layer for the Todo Console Application.
"""
# Task T011: Implement basic add_task functionality in src/manager.py
# Task T012: Implement view_tasks functionality in src/manager.py
# Task T016: Implement add_task with validation in src/manager.py
# Task T018: Add error handling for empty descriptions in src/manager.py
# Task T024: Implement view_tasks with proper formatting in src/manager.py
# Task T027: Handle empty task list scenario in src/manager.py
# Task T032: Implement toggle_complete functionality in src/manager.py
# Task T034: Add error handling for invalid task IDs in src/manager.py
# Task T040: Implement update_task functionality in src/manager.py
# Task T042: Add validation for empty descriptions in src/manager.py
# Task T043: Add error handling for invalid task IDs in src/manager.py
# Task T048: Implement delete_task functionality in src/manager.py
# Task T050: Add error handling for invalid task IDs in src/manager.py
# Task T057: Add proper error handling to prevent application crashes in all components

from typing import List, Dict, Any
from .models import TaskList
from .validation import validate_task_description, validate_task_id, ValidationError, TaskNotFoundError


class TaskManager:
    """
    Business logic layer that handles all task operations.
    """

    def __init__(self):
        """Initialize the TaskManager with a TaskList."""
        self.task_list: TaskList = TaskList()

    def add_task(self, description: str) -> int:
        """
        Add a new task to the task list with validation.

        Args:
            description (str): The task description

        Returns:
            int: The unique ID assigned to the new task

        Raises:
            ValidationError: If the description is empty or contains only whitespace
        """
        # Validate the task description
        validate_task_description(description)

        # Add the task to the list
        task_id = self.task_list.add_task(description)
        return task_id

    def view_tasks(self) -> List[Dict[str, Any]]:
        """
        Retrieve all tasks in the task list.

        Returns:
            List[Dict[str, Any]]: List of dictionaries containing task information with keys: id, description, completed
        """
        tasks = self.task_list.get_all_tasks()
        return [task.to_dict() for task in tasks]

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update the description of an existing task.

        Args:
            task_id (int): The ID of the task to update
            new_description (str): The new task description text

        Returns:
            bool: True if update was successful, False otherwise

        Raises:
            TaskNotFoundError: If task_id does not exist in the TaskList
            ValidationError: If new_description is empty or contains only whitespace
        """
        # Validate the task ID
        validate_task_id(task_id)

        # Validate the new description
        validate_task_description(new_description)

        # Check if the task exists
        if not self.task_list.task_exists(task_id):
            raise TaskNotFoundError(f"Task with ID {task_id} does not exist")

        # Update the task
        return self.task_list.update_task(task_id, new_description)

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from the task list.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if deletion was successful, False otherwise

        Raises:
            TaskNotFoundError: If task_id does not exist in the TaskList
        """
        # Validate the task ID
        validate_task_id(task_id)

        # Check if the task exists
        if not self.task_list.task_exists(task_id):
            raise TaskNotFoundError(f"Task with ID {task_id} does not exist")

        # Delete the task
        return self.task_list.delete_task(task_id)

    def toggle_complete(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to update

        Returns:
            bool: True if toggle was successful, False otherwise

        Raises:
            TaskNotFoundError: If task_id does not exist in the TaskList
        """
        # Validate the task ID
        validate_task_id(task_id)

        # Check if the task exists
        if not self.task_list.task_exists(task_id):
            raise TaskNotFoundError(f"Task with ID {task_id} does not exist")

        # Toggle the completion status
        return self.task_list.toggle_complete(task_id)