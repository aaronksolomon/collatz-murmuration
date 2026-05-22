# Collatz Project

Research code and notebooks for exploring Collatz and generalized Collatz dynamics.

This repository is being modernized from a notebook-heavy experimental workspace into a simple
`uv` managed Python project with reusable modules, focused tests, and cleaner notebooks. The
current migration plan lives in `TODO.md`.

## Current Layout

- `collatz/`: importable package.
- `tests/`: pytest regression tests extracted from stable low-level behavior.
- `notebooks/`: exploratory and research notebooks.
- `tools/`: small maintenance tools for inventory and cleanup.
- `docs/`: notes, references, and archived research material.
- `GraphViewer/`: legacy visualization experiment pending triage.

See `docs/repository-materials.md` for how library code, experiments,
references, generated artifacts, and archived material are separated.
See `docs/module-boundaries.md` for the current package-boundary map and split
targets.

## Setup

Install dependencies with `uv`:

```bash
uv sync --dev
```

Notebook, display, and plotting dependencies are optional:

```bash
uv sync --dev --extra notebooks --extra display --extra viz
```

Run the default test suite:

```bash
uv run pytest
```

Run focused linting for the modernized files:

```bash
uv run ruff check tests tools collatz/cycles.py collatz/maps.py
```

Format modernized Python files:

```bash
uv run ruff format tests tools collatz/cycles.py collatz/maps.py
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

The current reviewed summary is committed at `docs/notebook-inventory.md`.

## Research Notes

The active written map for cycle-related work is `docs/research/README.md`.
Current source-of-truth results include:

- the AB minimax theorem in `docs/research/ab-minimax-proof.md`;
- the finite cycle-length bound in `docs/research/cycle-length-bound-proof.md`;
- parked Hercher and near-neutral bridge explorations in `docs/research/hercher.md`,
  `docs/research/hercher2.md`, and `docs/research/near-neutral-trajectories.md`.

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
