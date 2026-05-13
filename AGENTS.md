# AGENTS.md

Project guidance for code agents working in this repository.

## Read First

- Read this file before editing.
- Read `TODO.md` before modernization work.
- Treat the current dirty worktree as user work unless proven otherwise.

## Project Direction

- Modernize toward a simple `uv` managed Python project.
- Prefer a simple root `collatz/` package layout and root `tests/` layout.
- Keep notebooks as research artifacts, not the source of truth for reusable code.
- Move stable reusable logic into importable modules with focused tests.
- Keep exploratory notebooks concise, reproducible, and free of copied library code.

## Coding Rules

- Use Python 3.12.
- Prefer clear, typed, small functions over procedural notebook-style sprawl.
- Keep pure math and data-structure modules independent of notebook, plotting, and display dependencies.
- Avoid import-time prints, side effects, and heavyweight optional imports.
- Replace library `assert` validation with explicit exceptions when touching that code.
- Use absolute imports.
- Add tests before or alongside behavior-preserving rewrites.

## Workflow

- This is a single-contributor research project.
- Use a lightweight direct-to-main convention; no release process, PR ceremony, or long-lived version branch workflow is required unless the user asks.
- Use simple `x.y` versions only as reference labels for research milestones.
- Default commands:

```bash
uv sync --dev
uv run pytest
uv run ruff check tests tools collatz/cycles.py
uv run ruff format tests tools collatz/cycles.py
```

- Do not move or rewrite notebooks until their reusable code and test cases have been inventoried.
- Do not remove generated-looking files unless the user has approved the cleanup or the file is newly created by the agent.
- Keep PDFs local and untracked unless the user explicitly says a specific file is safe to commit.
- Do not use destructive git operations without explicit user approval.

## Documentation

- Track migration work in `TODO.md`.
- Keep root docs concise and actionable.
- Use `docs/` for notes, references, and archived design material.
