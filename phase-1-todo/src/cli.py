"""
CLI interface for the Todo Console Application.
"""
# Task T017: Implement CLI interface for adding tasks in src/cli.py
# Task T025: Implement CLI display for task list in src/cli.py
# Task T026: Add visual indicators for completion status in src/cli.py
# Task T033: Implement CLI interface for toggling task status in src/cli.py
# Task T041: Implement CLI interface for updating tasks in src/cli.py
# Task T049: Implement CLI interface for deleting tasks in src/cli.py
# Task T056: Implement complete CLI menu loop in src/cli.py
# Task T060: Integrate all user stories into single CLI menu system in src/main.py

from typing import Optional, List, Dict, Any
from .manager import TaskManager


class TodoCLI:
    """
    Command-line interface for the Todo Console Application.
    Implements a number-based menu system as required by the constitution.
    """

    def __init__(self):
        """Initialize the CLI with a TaskManager."""
        self.manager: TaskManager = TaskManager()

    def display_menu(self):
        """Display the main menu options."""
        print("\n=== Todo Application ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete")
        print("0. Exit")
        print()

    def get_user_choice(self) -> int:
        """
        Get and validate user menu choice.

        Returns:
            int: The user's menu choice (0-5)
        """
        while True:
            try:
                choice = input("Enter choice (0-5): ").strip()
                choice_int = int(choice)
                if 0 <= choice_int <= 5:
                    return choice_int
                else:
                    print("Invalid choice. Please enter a number between 0 and 5.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def add_task(self):
        """Handle adding a new task."""
        try:
            description = input("Enter task description: ").strip()
            task_id = self.manager.add_task(description)
            print(f"Task added successfully with ID: {task_id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred while adding the task: {e}")

    def view_tasks(self):
        """Handle viewing all tasks."""
        try:
            tasks = self.manager.view_tasks()

            if not tasks:
                print("\nNo tasks in the list.")
                return

            print("\n--- Task List ---")
            for task in tasks:
                status = "✓" if task["completed"] else "○"
                print(f"{task['id']}. [{status}] {task['description']}")
        except Exception as e:
            print(f"An error occurred while viewing tasks: {e}")

    def update_task(self):
        """Handle updating a task description."""
        try:
            if not self._has_tasks():
                print("No tasks available to update.")
                return

            task_id = self._get_task_id()
            if task_id is None:
                return

            new_description = input(f"Enter new description for task {task_id}: ").strip()
            success = self.manager.update_task(task_id, new_description)
            if success:
                print(f"Task {task_id} updated successfully.")
            else:
                print(f"Failed to update task {task_id}.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred while updating the task: {e}")

    def delete_task(self):
        """Handle deleting a task."""
        try:
            if not self._has_tasks():
                print("No tasks available to delete.")
                return

            task_id = self._get_task_id()
            if task_id is None:
                return

            success = self.manager.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully.")
            else:
                print(f"Failed to delete task {task_id}.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred while deleting the task: {e}")

    def toggle_complete(self):
        """Handle toggling task completion status."""
        try:
            if not self._has_tasks():
                print("No tasks available to mark.")
                return

            task_id = self._get_task_id()
            if task_id is None:
                return

            success = self.manager.toggle_complete(task_id)
            if success:
                # Get the updated task to show the new status
                tasks = self.manager.view_tasks()
                task = next((t for t in tasks if t['id'] == task_id), None)
                if task:
                    status = "completed" if task["completed"] else "incomplete"
                    print(f"Task {task_id} marked as {status}.")
            else:
                print(f"Failed to toggle completion status for task {task_id}.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred while toggling task completion: {e}")

    def _has_tasks(self) -> bool:
        """
        Check if there are any tasks in the system.

        Returns:
            bool: True if there are tasks, False otherwise
        """
        tasks = self.manager.view_tasks()
        return len(tasks) > 0

    def _get_task_id(self) -> Optional[int]:
        """
        Get and validate a task ID from the user.

        Returns:
            Optional[int]: The task ID if valid, None if cancelled or invalid
        """
        try:
            task_id_input = input("Enter task ID: ").strip()
            if not task_id_input:
                print("No task ID entered.")
                return None

            task_id = int(task_id_input)
            if task_id <= 0:
                print("Task ID must be a positive integer.")
                return None

            # Check if the task exists
            tasks = self.manager.view_tasks()
            if not any(task['id'] == task_id for task in tasks):
                print(f"Task with ID {task_id} does not exist.")
                return None

            return task_id
        except ValueError:
            print("Invalid task ID. Please enter a valid integer.")
            return None

    def run(self):
        """Run the main CLI loop."""
        print("Welcome to the Todo Console Application!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_task()
            elif choice == 2:
                self.view_tasks()
            elif choice == 3:
                self.update_task()
            elif choice == 4:
                self.delete_task()
            elif choice == 5:
                self.toggle_complete()
            elif choice == 0:
                print("Thank you for using the Todo Console Application. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")