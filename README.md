# Collatz Project

Research code and notebooks for exploring Collatz and generalized Collatz dynamics.

This repository is being modernized from a notebook-heavy experimental workspace into a simple
`uv` managed Python project with reusable modules, focused tests, and cleaner notebooks. The
repository no longer maintains a global TODO; concrete implementation plans are task-local.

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

The outward manuscript, Zenodo, Lean, Palomar, and outreach sequence is
coordinated from `docs/release/README.md`.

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

`docs/research/README.md` is the indexed source of truth for all cycle-related
research notes. `docs/research/thread-map.md` gives the high-level map of
active and parked threads with current status summaries. `docs/research/priorities.md`
is the epoch-independent pointer to the IA directions folder.

For the current integer-admissibility route, start with
`docs/research/integer-admissibility/README.md`.  The canonical current
directions are in
`docs/research/integer-admissibility/integer-admissibility-directions.md`; the
relocated ABC layer directions are in
`docs/research/integer-admissibility/direct-exclusion/abc/abc-program-directions.md`.  The old
general IAP directions file is preserved under
`docs/research/integer-admissibility/archive/` after the July 2026 scope
correction.

Completed theorem notes: `docs/research/ab-minimax/ab-minimax-proof.md` (AB minimax),
`docs/research/cycle-bounds/cycle-length-bound-proof.md` (finite cycle-length bound), and
`docs/research/ab-minimax/ab-h2-large-row-deficit-proof.md` (Hamming-2 large-row deficit).
Active IAP proof work lives in `docs/research/integer-admissibility/` — see
`docs/research/integer-admissibility/README.md` for the folder index.
The active floor-phase / carry ledgers remain
`docs/research/integer-admissibility/floor-phase-work/floor-phase-selector-work.md`
and
`docs/research/integer-admissibility/floor-phase-work/terminal-carry-rigidity-proof-work.md`.

## Explainers

`docs/explanations/` contains standalone explainer documents with supporting figures:

- `docs/explanations/cycle-bound-explainer.md` — accessible explanation of the
  cycle-bound program: AB minimax, lift-zero identity, shadow coordinates, and
  proof roadmap (with Bokeh figures in `docs/explanations/cycle_bound_explainer/`).
- `docs/explanations/d1-d3-routing-explainer.md` — D1/D3 routing and the
  harmful-middle selector condition explained step by step.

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
