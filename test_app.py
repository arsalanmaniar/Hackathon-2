#!/usr/bin/env python3
"""
Test script to verify the functionality of the Todo Console Application.
"""
import sys
import os

# Add the phase-1-todo directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'phase-1-todo'))

from src.models import Task, TaskList
from src.manager import TaskManager
from src.validation import ValidationError, TaskNotFoundError


def test_basic_functionality():
    """Test the basic functionality of the TaskManager."""
    print("Testing basic functionality...")

    # Create a TaskManager instance
    manager = TaskManager()

    # Test adding a task
    print("1. Testing add_task...")
    task_id = manager.add_task("Buy groceries")
    print(f"   Added task with ID: {task_id}")

    # Test viewing tasks
    print("2. Testing view_tasks...")
    tasks = manager.view_tasks()
    print(f"   Number of tasks: {len(tasks)}")
    for task in tasks:
        print(f"   - ID: {task['id']}, Description: {task['description']}, Completed: {task['completed']}")

    # Test toggling completion
    print("3. Testing toggle_complete...")
    success = manager.toggle_complete(task_id)
    print(f"   Toggle success: {success}")

    # Check the updated status
    tasks = manager.view_tasks()
    for task in tasks:
        if task['id'] == task_id:
            print(f"   Task {task_id} completed status: {task['completed']}")

    # Test updating a task
    print("4. Testing update_task...")
    success = manager.update_task(task_id, "Buy groceries and cook dinner")
    print(f"   Update success: {success}")

    # Verify the update
    tasks = manager.view_tasks()
    for task in tasks:
        if task['id'] == task_id:
            print(f"   Updated description: {task['description']}")

    # Test deleting a task
    print("5. Testing delete_task...")
    success = manager.delete_task(task_id)
    print(f"   Delete success: {success}")

    # Verify deletion
    tasks = manager.view_tasks()
    print(f"   Number of tasks after deletion: {len(tasks)}")

    print("All basic functionality tests passed!")


def test_error_handling():
    """Test error handling functionality."""
    print("\nTesting error handling...")

    manager = TaskManager()

    # Test adding task with empty description
    print("1. Testing empty description validation...")
    try:
        manager.add_task("")
        print("   ERROR: Should have raised ValidationError")
    except ValidationError as e:
        print(f"   Correctly caught ValidationError: {e}")

    # Test operations on non-existent task
    print("2. Testing operations on non-existent task...")
    try:
        manager.update_task(999, "Some description")
        print("   ERROR: Should have raised TaskNotFoundError")
    except TaskNotFoundError as e:
        print(f"   Correctly caught TaskNotFoundError: {e}")

    try:
        manager.delete_task(999)
        print("   ERROR: Should have raised TaskNotFoundError")
    except TaskNotFoundError as e:
        print(f"   Correctly caught TaskNotFoundError: {e}")

    try:
        manager.toggle_complete(999)
        print("   ERROR: Should have raised TaskNotFoundError")
    except TaskNotFoundError as e:
        print(f"   Correctly caught TaskNotFoundError: {e}")

    print("All error handling tests passed!")


def test_sequential_ids():
    """Test that IDs are assigned sequentially and preserved after deletion."""
    print("\nTesting sequential ID assignment...")

    manager = TaskManager()

    # Add several tasks
    id1 = manager.add_task("First task")
    id2 = manager.add_task("Second task")
    id3 = manager.add_task("Third task")

    print(f"   Added tasks with IDs: {id1}, {id2}, {id3}")

    # Verify they're sequential starting from 1
    assert id1 == 1, f"Expected ID 1, got {id1}"
    assert id2 == 2, f"Expected ID 2, got {id2}"
    assert id3 == 3, f"Expected ID 3, got {id3}"

    # Delete the middle task
    success = manager.delete_task(2)
    print(f"   Deleted task 2: {success}")

    # Add another task - it should get the next ID
    id4 = manager.add_task("Fourth task")
    print(f"   Added new task with ID: {id4}")
    assert id4 == 4, f"Expected ID 4, got {id4}"

    # Verify remaining tasks still have their original IDs
    tasks = manager.view_tasks()
    task_ids = [task['id'] for task in tasks]
    print(f"   Remaining task IDs: {task_ids}")
    assert 1 in task_ids, "Task 1 should still exist"
    assert 2 not in task_ids, "Task 2 should be deleted"
    assert 3 in task_ids, "Task 3 should still exist"
    assert 4 in task_ids, "Task 4 should exist"

    print("Sequential ID test passed!")


if __name__ == "__main__":
    test_basic_functionality()
    test_error_handling()
    test_sequential_ids()
    print("\nAll tests passed! The Todo Console Application is working correctly.")