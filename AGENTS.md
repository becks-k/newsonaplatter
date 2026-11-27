
# Project Development Instructions

## General
- Treat PLAN.md as the source of truth for the project roadmap.
- Read PLAN.md before starting any implementation.
- Follow the phases in the order specified.
- Do not skip phases or change their scope without approval.

## Development Workflow
- Implement only one phase at a time.
- Before implementation, explain the proposed approach.
- Identify files that will be created or modified.
- Identify potential risks and dependencies.
- Ask for approval before starting each phase.

## Quality Assurance
- Write and run relevant tests.
- Do not introduce unnecessary dependencies.
- Follow existing project architecture and conventions.
- Do not break existing functionality.
- Report test results honestly.

## Phase Completion
A phase is complete only when:
1. All specified deliverables are implemented.
2. Acceptance criteria are satisfied.
3. Relevant tests pass.
4. Documentation is updated.
5. Changes are reviewed.

After completing a phase:
- Update PLAN.md.
- Record completed work and outstanding issues.
- Summarise files changed.
- Identify the next phase.
- Stop and wait for approval.

## Restrictions
- Never silently skip requirements.
- Never start the next phase automatically.
- Ask before making significant architectural changes.

## Technology
- Frontend: Node.js + React + TypeScript
- Backend: Python
- Database: PostgreSQL
- Styling: Tailwind CSS

## Architecture
- Ensure modularity across functions

## Coding Standards
- Avoid unnecessary dependencies.
- Avoid duplicating existing functionality.
- Prefer simple, maintainable solutions.
- Do not refactor unrelated code.
- Use PEP8 for Python code formatting.
- Use Prettier code formatting for Node.js + React + Typescript.

## Development Workflow
- Inspect relevant files before editing.
- Make focused changes.
- Run relevant tests after modifications.
- Run linting and type checks where applicable.
- Do not modify environment or deployment settings without approval.
