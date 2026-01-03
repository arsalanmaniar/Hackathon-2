"""
Task and TaskList models for the Todo Console Application.
"""
# Task T006: Implement Task class with id, description, completed properties in src/models.py
# Task T007: Implement TaskList class with dictionary-based storage in src/models.py
# Task T019: Update TaskList to assign sequential IDs starting from 1 in src/models.py
# Task T051: Ensure task IDs remain constant after deletion in src/models.py

from typing import Dict, List, Optional, Any


class Task:
    """
    Represents a single todo item with properties for user-defined description and completion status.

    Attributes:
        id (int): Sequential numeric identifier, assigned automatically starting from 1
        description (str): User-provided text describing the task
        completed (bool): Boolean indicating whether the task is completed (default: False)
    """

    def __init__(self, task_id: int, description: str, completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): The unique identifier for the task
            description (str): The task description
            completed (bool): Whether the task is completed (default: False)
        """
        self.id = task_id
        self.description = description
        self.completed = completed

    def __repr__(self) -> str:
        """Return string representation of the task."""
        status = "✓" if self.completed else "○"
        return f"Task(id={self.id}, description='{self.description}', completed={self.completed})"

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the task to a dictionary representation.

        Returns:
            Dict[str, Any]: Dictionary with id, description, and completed keys
        """
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed
        }


class TaskList:
    """
    In-memory collection that stores all Task entities with efficient lookup capabilities.

    The TaskList maintains tasks in a dictionary mapping task IDs to Task objects,
    preserving task IDs even after other tasks are deleted.
    """

    def __init__(self):
        """Initialize an empty TaskList."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, description: str) -> int:
        """
        Add a new task to the task list.

        Args:
            description (str): The task description

        Returns:
            int: The unique ID assigned to the new task
        """
        task_id = self._next_id
        task = Task(task_id, description, completed=False)
        self._tasks[task_id] = task
        self._next_id += 1
        return task_id

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the task list, sorted by ID.

        Returns:
            List[Task]: List of all tasks sorted by ID
        """
        return sorted(self._tasks.values(), key=lambda x: x.id)

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update the description of an existing task.

        Args:
            task_id (int): The ID of the task to update
            new_description (str): The new description for the task

        Returns:
            bool: True if update was successful, False otherwise
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        task.description = new_description
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from the task list.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if deletion was successful, False otherwise
        """
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        # Note: We don't decrease _next_id to preserve ID uniqueness
        return True

    def toggle_complete(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to update

        Returns:
            bool: True if toggle was successful, False otherwise
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        task.completed = not task.completed
        return True

    def task_exists(self, task_id: int) -> bool:
        """
        Check if a task with the given ID exists.

        Args:
            task_id (int): The ID to check

        Returns:
            bool: True if the task exists, False otherwise
        """
        return task_id in self._tasks