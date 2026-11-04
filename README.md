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

See [repository materials](docs/repository-materials.md) for how library code, experiments,
references, generated artifacts, and archived material are separated.
See [module boundaries](docs/module-boundaries.md) for the current package-boundary map and split
targets.

The outward manuscript, Zenodo, Lean, Palomar, and outreach sequence is
coordinated from `docs/release/README.md`.

## Setup

Use Python 3.12.16 or later in the 3.12 series and `uv` 0.13.6 or later.
These minimums include protections for the
[emSign certificate incident](https://discuss.python.org/t/information-for-python-users-regarding-emudhra-emsign-ca-certificate-security-incident/109576).
The project also requires `certifi>=2026.10.19`; updating the lockfile alone
does not update existing environments. Install dependencies with `uv`:

```bash
uv sync --dev
```

Notebook, display and plotting extras are available (see `pyproject.toml` for
the actual dependency split):

```bash
uv sync --dev --extra notebooks --extra display --extra viz
```

Agents run affected test files only; the full suite requires an explicit user
request. For that requested full run:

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

## Research entry points

- [Agent contract](AGENTS.md): short task router and preservation/authority rules.
- [Research navigation](docs/research/README.md): discovery, not a duplicate strategy.
- [IA program](docs/research/integer-admissibility/navigation/README.md) and
  [stable direction pointer](docs/research/integer-admissibility/directions/integer-admissibility-directions.md):
  current program selection; local directions may contain later accepted work.
- [Coordination](docs/research/integer-admissibility/coordination/README.md):
  maintainer/GPT/Codex decisions, source baselines and current exchanges.
- [Theory index](docs/research/theory-result-index.md): search by result ID;
  read the referenced source instead of loading the entire catalog.
- [AB minimax](docs/research/ab-minimax/ab-minimax-proof.md) and
  [cycle-bound source](docs/research/cycle-bounds/cycle-bounds-results.md):
  established source libraries with their own exact scope.

Local raw data and logs in `working_data/` do not travel with Git. Tracked
mathematical statements identify their evidence boundaries and certificate sources.

## Explainers

`docs/explanations/` contains standalone explainer documents with supporting figures:

- `docs/explanations/cycle-bound-explainer.md` — accessible explanation of the
  cycle-bound program: AB minimax, lift-zero identity, shadow coordinates, and
  proof roadmap (with Bokeh figures in `docs/explanations/cycle_bound_explainer/`).
- `docs/explanations/d1-d3-routing-explainer.md` — D1/D3 routing and the
  harmful-middle selector condition explained step by step.

## Workflow

Use lightweight direct-to-main integration under the [coordination protocol](docs/research/integer-admissibility/coordination/README.md);
no PR ceremony is required. Manuscript/publication work follows the separate
[release rules](docs/release/README.md) and manuscript submission gate.
Simple `x.y` version numbers may be used as reference labels for research milestones.

Before large rewrites:

- Preserve or intentionally triage existing uncommitted work.
- Add focused tests for behavior that should survive the rewrite.
- Keep notebooks readable and reproducible, but move reusable logic into package modules.
- Do not strip, move, or archive notebooks until their useful code and examples have been inventoried.
- Keep copyrighted PDFs local and untracked.

## License

See `LICENSE.txt`.
