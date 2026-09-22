# Artifact placement and presentation

Status: adopted process, 2026-09-21. Read for new files, moves, notebooks or figures.
Paths in code spans below are repository-relative. [Root contract](../../AGENTS.md).

## Files and names

| Location | Purpose |
|---|---|
| `working_data/` | Persistent local research outputs (untracked); default for probe CSVs, logs, plots, reports |
| `data/` | Small reviewed datasets/summaries tracked with the repo |
| `tmp/` | Disposable scratch only |

- Research workspace roots are directory-only containers: save all files in
  purpose-specific subdirectories, including navigation in `navigation/`,
  work ledgers in `work/`, and cleanup plans in `planning/`. This applies to
  the IA program root and constituent workspace roots, including nested
  workspaces; document folders such as `results/`, `directions/`, and
  `planning/` are leaf containers and may hold files. Do not create root-level
  README or pointer-file exceptions. Apply prospectively; migrate existing
  files through a reviewed path/dependency plan, preserving frozen records.
  Repository infrastructure roots retain their required configuration files.
- Keep new filenames compact for navigation and editor usability:
  - target at most 40 characters before the extension;
  - use at most six hyphen-separated semantic units;
  - prefer established workspace acronyms such as `IA`, `AOP`, `D1`, and
    `DIR` over spelling out repeated context;
  - prefer short sequence labels such as `01`, `02`, and `03` to dates;
  - include a date only when chronology is part of the artifact's identity,
    such as a snapshot, event record, or dated audit;
  - exception: every file created under a research workspace's `prompts/`
    folder must begin with an ISO date prefix, `YYYY-MM-DD-`; prompt chronology
    is part of the artifact identity, and the date prefix does not count toward
    the six-semantic-unit target;
  - encode only the core identity in the filename; put full scope and detail
    in the containing `README.md` and the file introduction;
  - exceed the 40-character target only when an established required suffix
    or genuinely distinguishing information cannot be represented safely
    within it.
- Apply this naming rule prospectively and when directly touching or replacing
  a recent artifact. Do not bulk-rename historical files solely for
  conformance.
- Do not move or rewrite notebooks until their reusable code and test cases have been inventoried.
- Do not remove generated-looking files without user approval.
- Keep PDFs untracked unless the user explicitly approves a specific file.
- A research workspace's `prompts/` folder is reserved for external-agent
  handoffs explicitly requested by the user. Probe preregistrations belong in
  `preregistrations/`; ordinary compute returns belong under the owning
  `working_data/` directory. See [computation](computation.md).

Coordination communications use the adopted
[date/sequence convention](../research/integer-admissibility/coordination/README.md#communication-names-and-timestamps).
Do not maintain a global TODO or research queue. Track a concrete implementation
plan locally only when requested. `docs/research/priorities.md` remains a
single-line pointer to IA directions. ADR decisions are immutable; append addenda.
External literature registers belong in workspace `references/sources.md` under
[the reference rules](../research/references/README.md).

Before moving research artifacts, inspect the layout registry and dependency
map; preserve frozen bytes and append-only prefixes. Resolve historical paths
with `tools/ia_layout.py --resolve OLD_PATH` (or `--resolve SOURCE --link TARGET`).
Do not bulk-rename or migrate history solely for conformance.

## Math notation

Research notes use `$...$` inline and fenced ` ```math ``` ` display blocks.
For project-wide Collatz notation and reserved symbols, read
`docs/research/integer-admissibility/reference/ia-canonical-symbol-glossary.md` before
introducing new central symbols. `docs/research/symbol-glossary.md` is the
frozen reference for pre-canonical documents and is not maintained.

| Item | Correct | Wrong |
|---|---|---|
| Greek | `$\rho$`, `$\rho_k(b)$` | bare `rho` |
| Min/max operators | `$\min_k \rho_k(b)$` | `min_k rho_k(b)` |
| Min/max quantities | `$\rho_{\min}$`, `$x_{\min}$` | |
| Multi-letter subscripts | `$Q_{\text{odd}}$`, `$b_{\text{AB}}$` | `$Q_{odd}$` |
| Exponentiation | `$2^n - 3^u$` | `2**n` |
| Sums | `$\sum_i b_i$` | `sum_i b_i` |

Code references (function names, module paths, file paths) use backtick spans, not math. The script `tools/repair_math.py` automates fixes on `docs/research/*.md`.

## Notebooks and plots

- Cells should follow the mathematical argument: definitions → computations → tables → plots → conclusions.
- Move display formatting, table construction, and plotting scaffolding into `collatz.display_utils` / `collatz.plot_utils`.
- Use Bokeh for interactive or multi-series plots; match the existing dark cycle plot style.
- Use colorblind-safe encodings: combine a perceptually ordered palette with line dashes, marker differences, or direct labels — do not rely on red/green alone.

Follow [notebook modernization](../notebook-import-modernization.md). Preserve
existing outputs unless an output-cleanup pass is explicitly authorized. For
new explainer notebooks, reproducible figure outputs may be omitted at creation;
older blanket clearing advice does not authorize stripping an existing notebook.
Loading or rendering saved data is not authorization to launch missing-data
research. Inspect helpers that may start computation before calling them.

## Diagrams and figure outputs

- **No ASCII art.**
- Flowcharts / decision trees / state machines → Mermaid (` ```mermaid ``` ` block).
- Research probe plots stay in `working_data/`. Reviewed documentation/explainer
  figures may use Bokeh PNGs beside their owning Markdown file:
  - Always place the legend outside the plot area.
  - Instantiate a **fresh Chrome driver per figure** (reuse causes session crashes after rendering errors).
  - Store PNGs in a subdirectory named after the markdown file, e.g. `docs/research/d1_d3_explainer/fig01_xxx.png`.
  - Embed with a relative path: `![caption](d1_d3_explainer/fig01_xxx.png)`.
  - Every set of Bokeh research plots must have a companion standalone script in `tools/generate_*.py`; it must print each saved file path.
