# Tasks: Phase 1 Todo In-Memory Console App

**Feature**: Todo In-Memory Console App
**Branch**: 1-todo-app
**Created**: 2026-01-03
**Status**: Ready for Implementation

## Implementation Strategy

This project follows a phased approach where each user story is implemented as a complete, independently testable increment. The implementation starts with the foundational components and then adds user story functionality in priority order (P1, P2, etc.).

**MVP Scope**: The minimum viable product includes the core functionality for adding and viewing tasks (User Stories 1 and 2).

**Parallel Execution**: Tasks marked with [P] can be executed in parallel as they operate on different files or components with no dependencies.

## Dependencies

- **User Story 2 (View Tasks)** depends on foundational Task model from User Story 1
- **User Stories 3-5** depend on foundational Task model and manager from User Stories 1-2
- **CLI components** depend on underlying models and managers

## Parallel Execution Examples

- **US1**: T001 [P], T002 [P], T003 [P] - Different components can be developed in parallel
- **US2**: T006 [P], T007 [P] - Model and manager can be developed separately from CLI
- **US3-5**: All can be developed in parallel once foundational components exist

---

## Phase 1: Setup

**Goal**: Initialize project structure and foundational components

### Independent Test Criteria
- Project structure follows the planned architecture
- Basic Python project is set up with proper directory structure
- Entry point file exists and is executable

- [X] T001 Create project directory structure under src/ and tests/
- [X] T002 Create basic Python package structure with __init__.py files
- [X] T003 Set up main.py as application entry point with basic structure
- [X] T004 Create placeholder files for models.py, manager.py, cli.py, validation.py
- [X] T005 Create placeholder test files for all components

---

## Phase 2: Foundational Components

**Goal**: Implement core data models and validation logic that all user stories depend on

### Independent Test Criteria
- Task model correctly represents the data structure defined in the data model
- Validation functions properly validate input according to requirements
- TaskList maintains data integrity and follows all constraints

- [X] T006 [P] [US1] Implement Task class with id, description, completed properties in src/models.py
- [X] T007 [P] [US1] Implement TaskList class with dictionary-based storage in src/models.py
- [X] T008 [P] Implement ValidationError and TaskNotFoundError exception classes in src/validation.py
- [X] T009 [P] Implement validate_task_description function in src/validation.py
- [X] T010 [P] Implement validate_task_id function in src/validation.py
- [X] T011 [P] [US1] Implement basic add_task functionality in src/manager.py
- [X] T012 [P] [US2] Implement view_tasks functionality in src/manager.py

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1)

**Goal**: Enable users to add new tasks to their todo list with proper validation

### Independent Test Criteria
- User can add a task with a valid description
- Task is assigned the next available sequential ID
- Task is marked as incomplete by default
- Error is shown when trying to add a task with empty description
- All acceptance scenarios from spec are satisfied

### Acceptance Tests
- [ ] T013 [P] [US1] Write unit tests for add_task functionality in tests/test_manager.py
- [ ] T014 [P] [US1] Write unit tests for Task model in tests/test_models.py
- [ ] T015 [P] [US1] Write validation tests for empty descriptions in tests/test_validation.py

### Implementation Tasks
- [X] T016 [P] [US1] Implement add_task with validation in src/manager.py
- [X] T017 [P] [US1] Implement CLI interface for adding tasks in src/cli.py
- [X] T018 [P] [US1] Add error handling for empty descriptions in src/manager.py
- [X] T019 [P] [US1] Update TaskList to assign sequential IDs starting from 1 in src/models.py
- [X] T020 [P] [US1] Integrate add_task functionality with CLI menu in src/main.py

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to view all their tasks with proper formatting and status indicators

### Independent Test Criteria
- All tasks are displayed with ID, description, and completion status
- Empty list shows appropriate message
- Completed and incomplete tasks are clearly differentiated
- All acceptance scenarios from spec are satisfied

### Acceptance Tests
- [ ] T021 [P] [US2] Write unit tests for view_tasks functionality in tests/test_manager.py
- [ ] T022 [P] [US2] Write tests for empty task list scenario in tests/test_manager.py
- [ ] T023 [P] [US2] Write tests for different completion statuses in tests/test_manager.py

### Implementation Tasks
- [X] T024 [P] [US2] Implement view_tasks with proper formatting in src/manager.py
- [X] T025 [P] [US2] Implement CLI display for task list in src/cli.py
- [X] T026 [P] [US2] Add visual indicators for completion status in src/cli.py
- [X] T027 [P] [US2] Handle empty task list scenario in src/manager.py
- [X] T028 [P] [US2] Integrate view_tasks functionality with CLI menu in src/main.py

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Enable users to toggle task completion status with proper validation

### Independent Test Criteria
- User can mark an incomplete task as complete
- User can mark a completed task as incomplete
- Error is shown when trying to mark a task with invalid ID
- All acceptance scenarios from spec are satisfied

### Acceptance Tests
- [ ] T029 [P] [US3] Write unit tests for toggle_complete functionality in tests/test_manager.py
- [ ] T030 [P] [US3] Write tests for invalid task ID handling in tests/test_manager.py
- [ ] T031 [P] [US3] Write tests for status transitions in tests/test_manager.py

### Implementation Tasks
- [X] T032 [P] [US3] Implement toggle_complete functionality in src/manager.py
- [X] T033 [P] [US3] Implement CLI interface for toggling task status in src/cli.py
- [X] T034 [P] [US3] Add error handling for invalid task IDs in src/manager.py
- [X] T035 [P] [US3] Update Task model to support status toggling in src/models.py
- [X] T036 [P] [US3] Integrate toggle_complete functionality with CLI menu in src/main.py

---

## Phase 6: User Story 4 - Update Task Description (Priority: P2)

**Goal**: Enable users to update existing task descriptions with proper validation

### Independent Test Criteria
- User can update a task's description with valid text
- Error is shown when trying to update with invalid task ID
- Error is shown when trying to update with empty description
- All acceptance scenarios from spec are satisfied

### Acceptance Tests
- [ ] T037 [P] [US4] Write unit tests for update_task functionality in tests/test_manager.py
- [ ] T038 [P] [US4] Write tests for invalid task ID handling in tests/test_manager.py
- [ ] T039 [P] [US4] Write tests for empty description validation in tests/test_manager.py

### Implementation Tasks
- [X] T040 [P] [US4] Implement update_task functionality in src/manager.py
- [X] T041 [P] [US4] Implement CLI interface for updating tasks in src/cli.py
- [X] T042 [P] [US4] Add validation for empty descriptions in src/manager.py
- [X] T043 [P] [US4] Add error handling for invalid task IDs in src/manager.py
- [X] T044 [P] [US4] Integrate update_task functionality with CLI menu in src/main.py

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P2)

**Goal**: Enable users to delete tasks by ID while preserving other task IDs

### Independent Test Criteria
- User can delete a task using its valid ID
- Error is shown when trying to delete with invalid task ID
- Remaining tasks maintain their original IDs after deletion
- All acceptance scenarios from spec are satisfied

### Acceptance Tests
- [ ] T045 [P] [US5] Write unit tests for delete_task functionality in tests/test_manager.py
- [ ] T046 [P] [US5] Write tests for invalid task ID handling in tests/test_manager.py
- [ ] T047 [P] [US5] Write tests for ID preservation after deletion in tests/test_manager.py

### Implementation Tasks
- [X] T048 [P] [US5] Implement delete_task functionality in src/manager.py
- [X] T049 [P] [US5] Implement CLI interface for deleting tasks in src/cli.py
- [X] T050 [P] [US5] Add error handling for invalid task IDs in src/manager.py
- [X] T051 [P] [US5] Ensure task IDs remain constant after deletion in src/models.py
- [X] T052 [P] [US5] Integrate delete_task functionality with CLI menu in src/main.py

---

## Phase 8: CLI Menu System & Error Handling

**Goal**: Implement complete number-based CLI menu system with proper error handling

### Independent Test Criteria
- CLI presents numbered menu options (1-5 for features, 0 for exit)
- All error paths are handled gracefully without application crashes
- Input validation prevents invalid data from causing issues
- All functional requirements from spec are satisfied

### Acceptance Tests
- [ ] T053 [P] Write integration tests for CLI menu flow in tests/test_cli.py
- [ ] T054 [P] Write error handling tests in tests/test_cli.py
- [ ] T055 [P] Write input validation tests in tests/test_validation.py

### Implementation Tasks
- [X] T056 [P] Implement complete CLI menu loop in src/cli.py
- [X] T057 [P] Add proper error handling to prevent application crashes in all components
- [X] T058 [P] Implement comprehensive input validation in src/validation.py
- [X] T059 [P] Add graceful exit handling in src/main.py
- [X] T060 [P] Integrate all user stories into single CLI menu system in src/main.py

---

## Phase 9: Polish & Cross-Cutting Concerns

**Goal**: Complete the application with proper documentation, type hints, and final validation

### Independent Test Criteria
- All functions have proper type hints
- All public functions have docstrings
- Code follows PEP 8 standards
- All user stories work together as a complete system
- Performance requirements are met (responses under 1 second)

### Acceptance Tests
- [ ] T061 [P] Write comprehensive integration tests in tests/test_main.py
- [ ] T062 [P] Write performance tests to verify response times in tests/test_performance.py
- [ ] T063 [P] Run all existing tests to ensure no regressions

### Implementation Tasks
- [X] T064 [P] Add type hints to all functions and classes
- [X] T065 [P] Add docstrings to all public functions and classes
- [X] T066 [P] Perform final code review and cleanup
- [X] T067 [P] Verify all functional requirements from spec are implemented
- [X] T068 [P] Test complete application flow from start to finish