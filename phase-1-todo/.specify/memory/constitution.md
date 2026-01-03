<!--
Sync Impact Report - Constitution Update
=========================================
Version: 0.0.0 → 1.0.0
Date: 2026-01-03
Change Type: MAJOR (Initial constitution creation)

Principles Added:
  1. Spec-Driven Development (NON-NEGOTIABLE)
  2. Phase 1 Scope Enforcement
  3. Python 3.13+ Console Application
  4. In-Memory Data Storage Only
  5. Number-Based CLI Menu System
  6. Windows Compatibility

Sections Added:
  - Core Principles (6 principles)
  - Phase 1 Technical Constraints
  - Development Workflow
  - Governance

Templates Status:
  ✅ .specify/templates/spec-template.md - Aligned with SDD principles
  ✅ .specify/templates/plan-template.md - Aligned with Phase 1 constraints
  ✅ .specify/templates/tasks-template.md - Aligned with workflow requirements

Follow-up TODOs: None
-->

# Phase 1 Todo Console App Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)

Spec-Driven Development (SDD) is the foundation of this project and MUST be followed
without exception:

- **No Manual Coding**: All implementation MUST originate from approved specifications.
  No code may be written without a corresponding spec document.
- **Spec-Kit Plus Lifecycle**: The complete lifecycle MUST be followed:
  1. Create specification (`/sp.specify`)
  2. Create implementation plan (`/sp.plan`)
  3. Generate tasks (`/sp.tasks`)
  4. Implement features (`/sp.implement`)
  5. Validate with QA (`qa-agent`)
- **Approval Gates**: Each phase requires explicit approval before proceeding to the next.
- **Traceability**: Every line of code MUST trace back to a requirement in the spec.
- **Scope Protection**: Features not in the spec are explicitly forbidden, even if
  beneficial or obvious.

**Rationale**: SDD ensures quality, maintainability, and prevents scope creep. Manual
coding bypasses critical design and review stages, leading to technical debt.

### II. Phase 1 Scope Enforcement

This project is strictly limited to Phase 1 features. Any work outside this scope is
forbidden:

**Allowed Phase 1 Features**:
- Add Task: Create new todo items with title and description
- View Tasks: Display all tasks in a numbered list
- Update Task: Modify existing task properties
- Delete Task: Remove tasks by ID
- Mark Complete: Toggle task completion status

**Explicitly Forbidden** (reserved for future phases):
- File persistence (JSON, database, or any storage beyond session memory)
- Priority levels and tags
- Due dates and scheduling
- Filtering and sorting
- Search functionality
- Multi-user support
- Network features
- Web or GUI interfaces
- Authentication or authorization
- Export/import capabilities

**Enforcement**: Code reviews and QA validation MUST reject any out-of-scope features.

**Rationale**: Phase discipline prevents feature creep, ensures focus, and creates a
solid foundation for future expansion.

### III. Python 3.13+ Console Application

All code MUST be written in Python 3.13 or higher with strict standards:

- **Type Hints Required**: All function signatures MUST include type hints using the
  `typing` module and Python 3.13 features.
- **PEP 8 Compliance**: Code style MUST follow PEP 8 standards without exception.
- **Console Only**: Application MUST run entirely in a terminal/console environment.
- **Standard Library First**: Prefer standard library over third-party dependencies.
- **Docstrings Mandatory**: All public functions, classes, and modules MUST have
  comprehensive docstrings.
- **Error Handling**: All error paths MUST be handled explicitly with typed exceptions.

**Rationale**: Python 3.13 provides modern features for type safety and performance.
Strict standards ensure maintainability and code quality.

### IV. In-Memory Data Storage Only

Phase 1 MUST use in-memory storage exclusively:

- **No File I/O**: MUST NOT write to or read from any files for data persistence.
- **No Database**: MUST NOT integrate with SQLite, PostgreSQL, or any database.
- **Session-Based**: Data exists only during program execution and is lost on exit.
- **Dictionary/List Storage**: Use Python dictionaries and lists for data structures.
- **No Caching Libraries**: MUST NOT use Redis, Memcached, or similar tools.

**Exception**: Reading application code and displaying help text is permitted.

**Rationale**: In-memory storage keeps Phase 1 simple and focused on core logic before
adding persistence complexity in future phases.

### V. Number-Based CLI Menu System

The CLI MUST use a number-based menu navigation system:

- **Numbered Options**: Every menu MUST display numbered choices (1, 2, 3, etc.).
- **Zero for Exit/Back**: Option 0 MUST consistently mean "Exit" or "Back to previous".
- **Clear Prompts**: All input prompts MUST show valid options and format examples.
- **Input Validation**: All user input MUST be validated before processing.
- **Error Messages**: Validation failures MUST display clear, actionable error messages.
- **No Arguments Mode**: Support interactive menu mode without command-line arguments.
- **Help Always Available**: Help text MUST be accessible from every menu.

**Menu Example**:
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

**Rationale**: Number-based menus are intuitive, accessible, and easy to implement with
strong validation.

### VI. Windows Compatibility

The application MUST run flawlessly on Windows operating systems:

- **Path Handling**: Use `pathlib` or `os.path` for all path operations (no hardcoded
  `/` or `\` separators).
- **Line Endings**: Handle both CRLF (`\r\n`) and LF (`\n`) gracefully.
- **Console Encoding**: Support UTF-8 encoding explicitly for Windows console.
- **No Unix-Specific Features**: MUST NOT use Unix-only system calls, signals, or
  file permissions.
- **Testing on Windows**: All features MUST be tested on Windows before approval.
- **Clear Instructions**: Documentation MUST include Windows-specific setup if needed.

**Rationale**: Windows is a primary development environment for this project. Linux/Mac
compatibility is secondary but should not be broken.

## Phase 1 Technical Constraints

### Code Organization

- **Source Location**: All application code MUST reside under `/src` directory.
- **Module Structure**: Organize code into logical modules:
  - `/src/models.py` - Data models and structures
  - `/src/manager.py` - Business logic and CRUD operations
  - `/src/cli.py` - CLI interface and menu system
  - `/src/validation.py` - Input validation logic
  - `/src/main.py` - Application entry point
- **Test Location**: All tests MUST reside under `/tests` directory mirroring `/src`.
- **No Root Files**: Application logic MUST NOT exist in repository root.

### Dependency Management

- **Standard Library Only**: Phase 1 MUST use only Python standard library.
- **No External Dependencies**: MUST NOT add `requirements.txt` dependencies.
- **Future Preparation**: Prepare `requirements.txt` for Phase 2+ but keep it empty
  for Phase 1.

### Error Handling Standards

- **Custom Exceptions**: Define domain-specific exceptions (e.g., `ValidationError`,
  `TaskNotFoundError`).
- **User-Friendly Messages**: Never expose stack traces to end users.
- **Logging**: Use Python `logging` module for debugging (log to stderr only).
- **Graceful Degradation**: Application MUST never crash; always handle errors and
  return to menu.

### Testing Requirements

- **Unit Tests Mandatory**: Every function and method MUST have unit tests.
- **Coverage Minimum**: Achieve minimum 80% code coverage.
- **Test Isolation**: Tests MUST NOT depend on external state or other tests.
- **Test Naming**: Use descriptive names: `test_create_task_with_valid_input()`.
- **Edge Cases**: Test empty inputs, null values, boundary conditions, invalid types.

## Development Workflow

### Specification Phase

1. **Create Spec**: Run `/sp.specify` with feature description.
2. **Review Spec**: Validate spec completeness and Phase 1 compliance.
3. **Clarify**: Run `/sp.clarify` if requirements are ambiguous.
4. **Approve**: Explicit user approval required before planning.

### Planning Phase

1. **Create Plan**: Run `/sp.plan` to generate implementation plan.
2. **Architecture Review**: Verify plan follows constitution principles.
3. **Phase 1 Check**: Ensure no out-of-scope features in plan.
4. **Approve**: Explicit user approval required before task generation.

### Task Generation Phase

1. **Generate Tasks**: Run `/sp.tasks` to create actionable task list.
2. **Dependency Order**: Tasks MUST be properly ordered by dependencies.
3. **Test Tasks**: Include explicit test-writing tasks.
4. **Approve**: Explicit user approval required before implementation.

### Implementation Phase

1. **Red-Green-Refactor**: Follow TDD cycle strictly:
   - Write failing test (Red)
   - Implement minimum code to pass (Green)
   - Refactor for quality (Refactor)
2. **Code Under `/src`**: All implementation code goes in `/src` directory.
3. **Type Hints**: Add type hints as code is written.
4. **Incremental Commits**: Commit after each completed task.

### Quality Assurance Phase

1. **Run QA Agent**: Use `qa-agent` to validate implementation.
2. **Spec Compliance**: Verify all spec requirements met.
3. **Phase 1 Compliance**: Confirm no scope violations.
4. **Test Execution**: Run full test suite and verify coverage.
5. **Fix Violations**: Address all QA findings before approval.

### Documentation Phase

1. **Code Comments**: Document complex logic inline.
2. **Docstrings**: Ensure all public APIs documented.
3. **README Update**: Update README with new features.
4. **User Guide**: Provide usage examples for CLI.

## Governance

### Amendment Procedure

This constitution may be amended through the following process:

1. **Proposal**: Submit proposed amendment with rationale.
2. **Impact Analysis**: Assess impact on existing code and specifications.
3. **Template Updates**: Update all dependent templates and documentation.
4. **Versioning**: Increment version according to semantic versioning rules.
5. **Approval**: Requires explicit approval before taking effect.
6. **Migration**: Create migration plan if existing code affected.

### Versioning Policy

Constitution versions follow semantic versioning (MAJOR.MINOR.PATCH):

- **MAJOR**: Backward-incompatible changes (principle removal/redefinition)
- **MINOR**: Backward-compatible additions (new principles/sections)
- **PATCH**: Clarifications, typos, wording improvements

### Compliance Verification

All work MUST be verified against this constitution:

- **Pre-Implementation**: Specs MUST cite relevant constitution principles.
- **During Implementation**: Code reviews MUST verify compliance.
- **Post-Implementation**: QA validation MUST check adherence.
- **Violations**: Any constitution violation MUST be corrected before merge.

### Authority

This constitution supersedes all other development practices, coding standards, or
informal agreements. In case of conflict, the constitution takes precedence.

### Exception Process

Exceptions to constitutional principles require:

1. Written justification documenting the specific principle and reason for exception
2. Risk assessment of the deviation
3. Explicit approval from project stakeholders
4. Documentation in project ADR (Architecture Decision Record)
5. Sunset clause defining when exception expires

**Version**: 1.0.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03
