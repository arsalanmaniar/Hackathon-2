# Skills Directory - Phase 1 Todo Console App

This directory contains reusable agent skill definitions for the Phase 1 Todo Console Application development.

## Available Agents

### 1. spec-architect
**Purpose**: Create constitution and write Spec-Kit Plus specifications

**Skills**:
- Create and update project constitution
- Write comprehensive feature specifications
- Enforce spec-driven development workflows
- Define acceptance criteria and constraints
- Document architectural decisions

**When to Use**:
- Starting a new feature
- Updating project principles
- Defining requirements and scope
- Creating architectural documentation

**File**: `spec-architect.md`

---

### 2. cli-ux-agent
**Purpose**: Design number-based CLI menus and user interaction flows

**Skills**:
- Design intuitive menu structures
- Create user interaction workflows
- Define input validation requirements
- Optimize CLI usability
- Design error messages and help text

**When to Use**:
- Designing CLI menu systems
- Planning user workflows
- Creating validation schemas
- Improving usability
- Reviewing CLI experience

**File**: `cli-ux-agent.md`

---

### 3. python-core-agent
**Purpose**: Generate Python 3.13 console apps following specs strictly

**Skills**:
- Write Python 3.13 code with type hints
- Implement in-memory data handling
- Follow specifications exactly
- Create clean, maintainable code
- Implement proper error handling

**When to Use**:
- Implementing features from specs
- Writing Python code
- Refactoring Python modules
- Adding new functionality
- Code quality reviews

**File**: `python-core-agent.md`

---

### 4. qa-agent
**Purpose**: Validate specs vs implementation and check Phase 1 requirements

**Skills**:
- Compare implementation against specifications
- Check all Phase 1 requirements
- Report specification violations
- Perform comprehensive code review
- Execute acceptance criteria validation

**When to Use**:
- Validating completed features
- Checking compliance
- Running acceptance tests
- Pre-deployment validation
- Code quality audits

**File**: `qa-agent.md`

---

## Agent Workflow

```
┌─────────────────┐
│ spec-architect  │ ─── Creates specs ───┐
└─────────────────┘                      │
                                         ▼
┌─────────────────┐              ┌──────────────┐
│  cli-ux-agent   │ ─── UX ──────▶ Specification│
└─────────────────┘    Design    └──────────────┘
                                         │
                                         ▼
                                  ┌──────────────┐
┌─────────────────┐              │Implementation│
│python-core-agent│ ◀─ Builds ───┤              │
└─────────────────┘              └──────────────┘
                                         │
                                         ▼
┌─────────────────┐              ┌──────────────┐
│    qa-agent     │ ◀─ Validates─┤ Completed    │
└─────────────────┘              │ Feature      │
                                 └──────────────┘
```

## Development Process

1. **Specification Phase**
   - Use `spec-architect` to create constitution and feature specs
   - Define all requirements, constraints, and acceptance criteria
   - Document scope boundaries clearly

2. **Design Phase**
   - Use `cli-ux-agent` to design menu structures and workflows
   - Create validation schemas
   - Design user interaction patterns

3. **Implementation Phase**
   - Use `python-core-agent` to implement features per spec
   - Write clean, type-hinted Python code
   - Follow spec requirements strictly

4. **Validation Phase**
   - Use `qa-agent` to validate implementation
   - Check compliance with specifications
   - Run acceptance tests
   - Generate validation reports

## Quick Start

### Create a New Feature
```bash
# 1. Create specification
# Invoke: spec-architect
# Input: Feature description and requirements
# Output: specs/<feature>/spec.md

# 2. Design UX
# Invoke: cli-ux-agent
# Input: Feature spec
# Output: Menu designs, validation schemas

# 3. Implement
# Invoke: python-core-agent
# Input: Spec + UX design
# Output: Python implementation

# 4. Validate
# Invoke: qa-agent
# Input: Spec + Implementation
# Output: Validation report
```

## Phase 1 Constraints

All agents must respect Phase 1 limitations:
- ✓ Console application only
- ✓ In-memory data storage
- ✓ Number-based menu system
- ✓ Python 3.13
- ✗ No database integration
- ✗ No file persistence (yet)
- ✗ No web interface
- ✗ No network features

## Agent Status

| Agent | Status | Version | Last Updated |
|-------|--------|---------|--------------|
| spec-architect | ✓ Active | 1.0 | 2026-01-03 |
| cli-ux-agent | ✓ Active | 1.0 | 2026-01-03 |
| python-core-agent | ✓ Active | 1.0 | 2026-01-03 |
| qa-agent | ✓ Active | 1.0 | 2026-01-03 |

## Integration Notes

- All agents follow Spec-Driven Development (SDD) principles
- Agents collaborate through well-defined interfaces
- Each agent has specific responsibilities with no overlap
- Quality is enforced at every stage
- Documentation is generated automatically

## Maintenance

- Update agent skills as project evolves
- Keep documentation synchronized
- Version control all agent definitions
- Review and refine based on usage patterns

---

**Project**: Phase 1 Todo Console Application
**Framework**: Spec-Driven Development
**Date**: 2026-01-03
