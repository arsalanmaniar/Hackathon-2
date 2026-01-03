# Data Model: Phase 1 Todo In-Memory Console App

**Feature**: Todo In-Memory Console App
**Date**: 2026-01-03

## Task Entity

**Definition**: Represents a single todo item with properties for user-defined description and completion status

**Fields**:
- `id` (int): Sequential numeric identifier, assigned automatically starting from 1
- `description` (str): User-provided text describing the task
- `completed` (bool): Boolean indicating whether the task is completed (default: False)

**Validation Rules**:
- `id` must be a positive integer
- `description` must not be empty or contain only whitespace
- `completed` must be a boolean value

**State Transitions**:
- New Task: `completed = False` (default)
- Mark Complete: `completed = True`
- Mark Incomplete: `completed = False`

## TaskList Collection

**Definition**: In-memory collection that stores all Task entities with efficient lookup capabilities

**Structure**: Dictionary mapping task IDs (int) to Task objects
- Key: `id` (int) - The unique task identifier
- Value: `Task` object - The complete task data

**Operations**:
- Add Task: Insert new Task object with next available ID
- Get Task: Retrieve Task by ID
- Update Task: Modify Task properties by ID
- Delete Task: Remove Task by ID
- List All Tasks: Return all Task objects in insertion order

**Constraints**:
- Task IDs must be unique within the collection
- Task IDs must remain constant even after other tasks are deleted
- Empty descriptions are not allowed
- Task objects must maintain their ID after creation (no ID reassignment)

## Task Operations

### Creation
- Automatically assigns the next available sequential ID
- Sets completion status to False by default
- Validates that description is not empty

### Retrieval
- Provides efficient O(1) lookup by ID
- Returns appropriate error for invalid IDs

### Update
- Modifies only the description field
- Preserves the original ID
- Validates that new description is not empty

### Deletion
- Removes the task from the collection
- Maintains all other task IDs unchanged
- Validates that the ID exists before deletion

### Status Toggle
- Changes only the completion status
- Preserves all other properties
- Validates that the ID exists before modification