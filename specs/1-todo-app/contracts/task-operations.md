# Task Operations Contract: Phase 1 Todo In-Memory Console App

**Feature**: Todo In-Memory Console App
**Date**: 2026-01-03

## Overview

This document defines the contract for task operations within the Todo Console Application. These are the internal function interfaces that will be implemented in the application.

## Function Contracts

### add_task(description: str) -> int

**Purpose**: Add a new task to the task list

**Parameters**:
- `description` (str): The task description text (required, non-empty)

**Returns**:
- `int`: The unique ID assigned to the new task

**Preconditions**:
- `description` must not be empty or contain only whitespace

**Postconditions**:
- A new Task object is created with the provided description
- The Task is added to the TaskList with a unique sequential ID
- The Task's completion status is set to False by default
- The assigned ID is returned

**Exceptions**:
- `ValidationError`: If description is empty or contains only whitespace

### view_tasks() -> List[Dict]

**Purpose**: Retrieve all tasks in the task list

**Parameters**: None

**Returns**:
- `List[Dict]`: List of dictionaries containing task information with keys: id, description, completed

**Preconditions**: None

**Postconditions**:
- Returns a list of all tasks in the system
- Each task is represented as a dictionary with id, description, and completed status
- Tasks are returned in the order they were added

**Exceptions**: None

### update_task(task_id: int, new_description: str) -> bool

**Purpose**: Update the description of an existing task

**Parameters**:
- `task_id` (int): The ID of the task to update (required, positive)
- `new_description` (str): The new task description text (required, non-empty)

**Returns**:
- `bool`: True if update was successful, False otherwise

**Preconditions**:
- `task_id` must exist in the TaskList
- `new_description` must not be empty or contain only whitespace

**Postconditions**:
- The task's description is updated to the new value
- All other task properties remain unchanged
- Returns True to indicate success

**Exceptions**:
- `TaskNotFoundError`: If task_id does not exist in the TaskList
- `ValidationError`: If new_description is empty or contains only whitespace

### delete_task(task_id: int) -> bool

**Purpose**: Remove a task from the task list

**Parameters**:
- `task_id` (int): The ID of the task to delete (required, positive)

**Returns**:
- `bool`: True if deletion was successful, False otherwise

**Preconditions**:
- `task_id` must exist in the TaskList

**Postconditions**:
- The task is removed from the TaskList
- All other task IDs remain unchanged
- Returns True to indicate success

**Exceptions**:
- `TaskNotFoundError`: If task_id does not exist in the TaskList

### toggle_complete(task_id: int) -> bool

**Purpose**: Toggle the completion status of a task

**Parameters**:
- `task_id` (int): The ID of the task to update (required, positive)

**Returns**:
- `bool`: True if toggle was successful, False otherwise

**Preconditions**:
- `task_id` must exist in the TaskList

**Postconditions**:
- The task's completion status is flipped (True becomes False, False becomes True)
- All other task properties remain unchanged
- Returns True to indicate success

**Exceptions**:
- `TaskNotFoundError`: If task_id does not exist in the TaskList