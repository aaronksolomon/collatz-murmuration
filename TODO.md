# TODO

Active modernization plan for the Collatz project. Keep this file simple, reorderable, and focused on concrete next work.

## Priority: P0 Workspace Safety

- [ ] Preserve current uncommitted work before any large reorganization.
- [ ] Review the existing dirty worktree and decide what should be committed, archived, or folded into the migration.
- [x] Make an early planning/scaffold commit that excludes pre-existing exploratory changes.
- [x] Triage pre-existing tracked edits in package modules before rewriting those modules.
- [x] Promote operational `v2.0` versions of differing active research notebooks into `notebooks/`.
- [ ] Triage remaining active notebooks before stripping outputs, moving notebooks, or rewriting imports.
- [ ] Triage untracked references, docs, PDFs, and notebooks before adding ignore rules that would hide them.
- [x] Preserve the old `v2.0` operational notebook/code state under `archive/version-2.0-snapshot/`.
- [ ] Review `archive/version-2.0-snapshot/` for research results, examples, and tests to port into current modules/docs.
- [x] Add repo-local `AGENTS.md` with concise project rules for future agent work.
- [x] Update `.gitignore` for generated artifacts, notebook checkpoints, logs, temporary HTML, build output, and egg metadata.
- [x] Keep PDFs local and untracked because they may be copyrighted.
- [x] Move modernization work from `version-2.1` to `main` after preserving the remaining dirty worktree.
- [x] Drop version branches after confirming their commits are preserved on `main` or by tags/reference labels.
- [x] Use simple `x.y` version labels only for research milestone reference, not release ceremony.

## Priority: P0 uv Project Foundation

- [x] Add a root `pyproject.toml`.
- [x] Use a simple `uv` workflow with `uv sync --dev`, `uv run pytest`, and focused `uv run ruff` checks for modernized files.
- [x] Pin Python to `>=3.12,<3.13`.
- [ ] Add runtime dependencies only where they are actually needed.
- [ ] Move notebook-heavy and visualization dependencies into optional groups.
- [x] Add development dependencies for `pytest`, `ruff`, `mypy`, `ipykernel`, `nbformat`, and `nbclient`.
- [x] Replace root `requirements.txt` and old package-local `setup.py` with root uv project metadata.
- [ ] Commit `uv.lock` once the first test-suite commit is ready.

## Priority: P0 Package Layout

- [x] Move package code to root `collatz`.
- [x] Remove duplicate package metadata and stale `.egg-info` directories.
- [ ] Keep temporary import compatibility only where needed to avoid breaking active notebooks during migration.
- [ ] Establish clear module boundaries for core maps, sequence utilities, parity utilities, cosets, trees, plotting, display, and IO.
- [ ] Keep pure math modules independent of IPython, Bokeh, Matplotlib, Rich, and notebook runtime behavior.

## Priority: P0 Initial Test Suite

- [x] Create a root `tests/` directory.
- [x] Add focused tests for `math_utils` parity, division, base conversion, logs, and factorization behavior.
- [x] Add tests for `collatz_function`, `inv_collatz_map`, `generate_iterates`, and cycle detection.
- [x] Add tests for parity sequence helpers and binary sequence conversion helpers.
- [ ] Add smoke/regression tests for stable coset transforms before rewriting coset internals.
- [x] Add regression tests for `PowerCosetSymbolic`, generalized `Ctree`, and `inv_collatz_map`-backed tree construction.
- [ ] Convert useful notebook test cells into pytest tests instead of keeping assertions only in notebooks.
- [x] Convert stable cycle notebook formulas for parity-vector affine maps, denominators, numerators, AB block construction, and reverse residual sums into pytest-covered package code.
- [ ] Mark heavyweight optional dependency tests explicitly so the default suite stays fast.

## Priority: P1 Core Rewrite

- [ ] Split `coll_functions.py` into smaller modules by concern.
- [ ] Split `coset.py` into pure data models, symbolic transforms, persistence helpers, and notebook display helpers.
- [ ] Replace print-on-import optional dependency fallbacks with explicit optional dependency checks.
- [ ] Remove unused imports, dead helper functions, and notebook-only side effects from importable modules.
- [ ] Replace broad procedural helpers with small typed functions where behavior is stable.
- [ ] Use dataclasses for stable value objects such as cosets and transform results.
- [ ] Replace bare `assert` input validation in library code with clear exceptions.
- [ ] Add docstrings only where the mathematical contract is not obvious from the function name and tests.

## Priority: P1 Notebook Inventory

- [x] Add a read-only notebook inventory tool with imports, outputs, size, and candidate migration status.
- [x] Generate and review a committed notebook inventory report.
- [ ] Add notebook purpose metadata after manual review.
- [x] Add standard purpose/status headers to retained cycle notebooks.
- [ ] Categorize notebooks as `active`, `converted`, `archive`, or `remove`.
- [ ] Identify duplicated experiments across parity ratio, sequence parity, symbolic coset, partition layer, and cycle notebooks.
- [ ] Identify notebooks that depend on stale imports such as `collatz.output` or `collatz.plot`.
- [ ] Identify notebooks containing reusable functions that should become package code.
- [ ] Identify notebooks that are essentially tests and should become pytest files.

## Priority: P1 Notebook Cleanup

- [ ] Strip notebook outputs and execution counts unless output is intentionally part of documentation.
- [ ] Add a short purpose markdown cell to each retained active notebook.
- [ ] Add a standard header markdown cell to each retained notebook explaining what it does, why it exists, key inputs, key outputs, and current status.
- [ ] Link each retained notebook to related package modules, tests, and standalone docs where available.
- [x] Link cycle notebooks to `collatz.cycles`, `tests/test_cycles.py`, and cycle research documentation.
- [ ] Replace copied helper functions in notebooks with imports from `collatz`.
- [ ] Keep active notebooks concise: setup, experiment, result, and next question.
- [ ] Move old exploratory notebooks to `notebooks/archive/` after useful code and tests are extracted.
- [ ] Keep converted notebooks as lightweight examples rather than source-of-truth implementations.

## Priority: P1 Documentation

- [x] Rewrite `README.md` around the new setup, test workflow, notebook workflow, and repository map.
- [ ] Document the difference between library code, experiments, references, generated artifacts, and archived material.
- [ ] Create standalone markdown docs in `docs/` explaining the main code modules and how they fit together.
- [ ] Create standalone markdown docs in `docs/` summarizing major research threads, results, conjectures, and open questions.
- [ ] Create notebook companion docs in `docs/` for important notebook groups such as sequence parity, parity ratios, symbolic cosets, cycles, trees, and partition layers.
- [x] Create a cycle companion note in `docs/research/cycles.md` covering active notebooks, tested routines, and current cycle-length framing.
- [ ] Move GPT/math conversations into a consistent `docs/notes/` or `docs/archive/` structure.
- [x] Add a short development workflow section with the standard `uv` commands.
- [x] Add a testing section that explains default tests and focused lint checks.
- [x] Document the lightweight single-contributor direct-to-main workflow.
- [x] Document simple `x.y` version labels as research references rather than releases.

## Priority: P1 Research Exploration

- [ ] Prioritize the row-guided generalized-cycle program: scan promising
  `(m,n,u)` rows where `|2^n-m^u|` is small or factor-rich, compare
  `d_min(b;m)` hit rates against random-residue baselines, and use rare
  low-offset `mx+d` cycles to probe structured near misses.
- [ ] Build structured hit tables for rare generalized cycles, including `m`,
  `(n,u)`, `D`, factorization, `rho`, `gcd(D,rho)`, `d_min`, parity word,
  coordinates, sign, height, and simple run/AB summaries.
- [ ] Revisit the `Q_odd` denominator-persistence thread after the row-guided
  generalized-cycle scanner has produced enough examples to compare.
- [ ] Revisit the AB minimax/cycle-bound program using the newer cyclic
  quotient, `gcd(D,rho)`, and generalized `mx+d` near-miss data; check whether
  AB-balanced words correlate with unusually small `d_min` or absorbed
  denominator factors.

## Priority: P2 Tooling

- [x] Add `tools/notebook_inventory.py` to summarize notebook metadata and migration status.
- [ ] Add `tools/clean_notebooks.py` for output stripping and reproducibility cleanup.
- [ ] Add a small Makefile or task runner only if it remains simpler than direct `uv` commands.
- [ ] Consider pre-commit later, after the initial reorganization is stable.

## Priority: P2 Visualization and Apps

- [ ] Decide whether `GraphViewer` should become part of the main package, a documented example, or an archived experiment.
- [ ] Move plotting helpers behind optional dependencies.
- [ ] Separate pure graph/tree construction from display-specific rendering.
- [ ] Add tests for graph/tree data construction without requiring browser or notebook rendering.

## Priority: P2 GPT Output Converter

- [ ] Decide whether `GPTOutputConverter` belongs in this repo long term.
- [ ] If retained, move it under `collatz/` or `tools/` with a small CLI and pytest coverage.
- [ ] Replace ad hoc converter tests with real pytest tests.
- [ ] Remove debug prints from converter CLI behavior.

## Priority: P3 Cleanup Candidates

- [ ] Remove stale Spyder project files if no longer useful.
- [ ] Remove generated logs from version control after confirming no useful data is present.
- [ ] Remove temporary Bokeh and image HTML outputs from version control.
- [ ] Remove duplicate notebook checkpoints from version control.
- [ ] Normalize file and directory names that contain spaces once imports and references are stable.
- [ ] Ensure local PDFs are ignored and remove any tracked PDFs only with explicit approval.

## Open Decisions

- [ ] Choose final package name: keep `collatz` or use a more specific project name.
- [ ] Choose whether notebooks should remain first-class research artifacts or become examples only.
- [ ] Choose how much backward compatibility to preserve for old notebooks.
- [ ] Choose whether optional math dependencies such as `gmpy2`, `sympy`, `scipy`, and `z3` should be installed by default or in extras.
- [ ] Choose whether this repo should contain only Collatz work or also adjacent utilities like GPT conversion.
