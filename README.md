# Collatz Project

Research code and notebooks for exploring Collatz and generalized Collatz dynamics.

This repository is being modernized from a notebook-heavy experimental workspace into a simple
`uv` managed Python project with reusable modules, focused tests, and cleaner notebooks. The
current migration plan lives in `TODO.md`.

## Current Layout

- `collatz_pkg/src/collatz/`: current importable package location during migration.
- `tests/`: pytest regression tests extracted from stable low-level behavior.
- `notebooks/`: exploratory and research notebooks.
- `tools/`: small maintenance tools for inventory and cleanup.
- `docs/`: notes, references, and archived research material.
- `GPTOutputConverter/`: legacy utility pending triage.
- `GraphViewer/`: legacy visualization experiment pending triage.

The target layout is a root `src/collatz/` package, but the package has not been moved yet so that
existing notebook work can be preserved and tested first.

## Setup

Install dependencies with `uv`:

```bash
uv sync --dev
```

Run the default test suite:

```bash
uv run pytest
```

Run focused linting for the modernized files:

```bash
uv run ruff check tests tools
```

Format modernized Python files:

```bash
uv run ruff format tests tools
```

## Notebook Inventory

Generate a read-only notebook migration report:

```bash
uv run python tools/notebook_inventory.py
```

CSV output is available for sorting or spreadsheet review:

```bash
uv run python tools/notebook_inventory.py --format csv
```

## Workflow

This is a single-contributor research project. Use lightweight direct-to-main work; no release
process, PR ceremony, or long-lived version branch workflow is required unless that changes later.
Simple `x.y` version numbers may be used as reference labels for research milestones.

Before large rewrites:

- Preserve or intentionally triage existing uncommitted work.
- Add focused tests for behavior that should survive the rewrite.
- Keep notebooks readable and reproducible, but move reusable logic into package modules.
- Do not strip, move, or archive notebooks until their useful code and examples have been inventoried.
- Keep copyrighted PDFs local and untracked.

## License

See `LICENSE.txt`.
