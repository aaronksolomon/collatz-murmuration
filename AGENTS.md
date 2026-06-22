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
- When delegating exploratory math, proof, or research review to subagents,
  keep prompts naive and open-ended by default.  Do not preload the agent with
  the current favored proof route, expected answer, or suspected obstruction
  unless the task explicitly requires critique of that specific route.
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
- Use `working_data/` for persistent local research outputs that should remain
  untracked, `data/` for small reviewed datasets or summaries that should be
  preserved with the repo, and `tmp/` only for disposable scratch.
- Long-running research jobs should stream progress.  Prefer tools that accept
  a progress option such as `--progress-every`; redirect both stdout and stderr
  to a `working_data/*.log` file and write durable outputs to `working_data/`.
  For detached jobs, use `screen -dmS NAME /bin/zsh SCRIPT` and record the
  session name, command, log path, output path, and status-check command in the
  relevant research note.  Avoid silent detached jobs unless the tool cannot
  reasonably report progress.
- `tnh-gen` is available from the sibling `../tnh-scholar` repo; from this
  repo prefer the explicit CLI path `../tnh-scholar/.venv/bin/tnh-gen`.
  For substantial proof, algebra, or review rounds, include a `tnh-gen` push
  when it can add independent value, usually with a focused input packet saved
  under `working_data/` and a prompt catalog under `working_data/tnh_gen_prompts/`.
  Use `--reasoning medium` by default for algebra/review pushes, and reserve
  `--reasoning high` for genuinely difficult proof rounds.  For long or
  expensive calls, always use durable
  file-backed output: pass `--output-file working_data/*.md` and redirect stdout
  and stderr to separate `working_data/*.stdout.log` and
  `working_data/*.stderr.log` files.  Launch expected long-running `tnh-gen`
  jobs detached from the start with `screen -dmS NAME /bin/zsh SCRIPT`; record
  the session name, exact command, output path, log paths, and status-check
  command in the relevant research note.  Use `--no-max-tokens-limit` for
  broad algebra/review calls when available; note that this currently resolves
  to the model registry maximum, not a literal unlimited provider request.
- Do not use destructive git operations without explicit user approval.

## Documentation

- Track migration work in `TODO.md`.
- Keep root docs concise and actionable.
- Use `docs/` for notes, references, and archived design material.
- For research probes that produce plots or data displays, save visuals under
  `working_data/` when feasible and link the image paths from the relevant
  working note or research doc.  Prefer compact visual summaries alongside
  numeric tables when they make a signal easier to audit later.

## Math Notation in Markdown (`docs/research/`)

Research notes use `$...$` for inline math and fenced ` ```math ``` ` blocks for display math (renders in VS Code via Markdown Preview Enhanced and on GitHub).

**Conventions for inline math:**

- Greek letters: `$\rho$`, `$\rho_k(b)$`, `$\rho_{\min}$` — always use `\rho`, never bare `rho`
- Minimum/maximum as operators (with index): `$\min_k \rho_k(b)$`, `$\max_b \min_k$`
- Minimum/maximum as quantities: `$\rho_{\min}$`, `$x_{\min}$`, `$\rho_{\min,\text{AB}}$`
- Multi-letter subscripts: wrap in braces and `\text{}` — e.g., `$Q_{\text{odd}}$`, `$b_{\text{AB}}$`
- Exponentiation: `$2^n - 3^u$` (LaTeX `^`), not `2**n` or `2^{**}n`
- Sums: `$\sum_i b_i$`, not `sum_i b_i`

**Code references stay as backtick code spans** (not math):
- Function names: `` `cyclic_numerator` ``, `` `cycle_coordinate_vector(b)` ``
- Module paths: `` `collatz.cycles` ``
- File paths: `` `cycles.md` ``, `` `notebooks/nb cycles/sparse_cycle.ipynb` ``

The script `tools/repair_math.py` automates these fixes on `docs/research/*.md`.

## Notebooks and Plots

- Keep notebook cells focused on the mathematical sequence of the argument:
  definitions, selected computations, resulting tables, plots, and conclusions.
- Move reusable display formatting, table construction, plotting scaffolding, and
  background helper code into importable modules such as `collatz.display_utils`
  and `collatz.plot_utils`.
- Prefer Bokeh for notebook plots when interaction or multi-series comparison is
  useful, and keep new research plots consistent with the existing dark cycle
  plot style.
- Use colorblind-safer encodings for multi-series plots: do not rely on
  red/green separation alone; combine a perceptually ordered palette with line
  dashes, marker differences, or direct labels where helpful.
