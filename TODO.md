# TODO

Active modernization plan for the Collatz project. Keep this file simple, reorderable, and focused on concrete next work.

## Priority: P0 Workspace Safety

- [x] Preserve current uncommitted work before any large reorganization.
- [x] Review the existing dirty worktree and decide what should be committed, archived, or folded into the migration.
- [x] Make an early planning/scaffold commit that excludes pre-existing exploratory changes.
- [x] Triage pre-existing tracked edits in package modules before rewriting those modules.
- [x] Promote operational `v2.0` versions of differing active research notebooks into `notebooks/`.
- [ ] Triage remaining active notebooks before stripping outputs, moving notebooks, or rewriting imports.
- [ ] Triage untracked references, docs, PDFs, and notebooks before adding ignore rules that would hide them.
- [x] Triage current `tmp/` contents; promote useful research notes/artifacts,
  archive intentional records, and leave only ephemeral scratch output there.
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
- [x] Add runtime dependencies only where they are actually needed.
- [x] Move notebook-heavy and visualization dependencies into optional groups.
- [x] Add development dependencies for `pytest`, `ruff`, `mypy`, `ipykernel`, `nbformat`, and `nbclient`.
- [x] Replace root `requirements.txt` and old package-local `setup.py` with root uv project metadata.
- [x] Commit `uv.lock` once the first test-suite commit is ready.

## Priority: P0 Package Layout

- [x] Move package code to root `collatz`.
- [x] Remove duplicate package metadata and stale `.egg-info` directories.
- [ ] Keep temporary import compatibility only where needed to avoid breaking active notebooks during migration.
- [x] Establish clear module boundaries for core maps, sequence utilities, parity utilities, cosets, trees, plotting, display, and IO.
- [x] Keep pure math modules independent of IPython, Bokeh, Matplotlib, Rich, and notebook runtime behavior.

## Priority: P0 Initial Test Suite

- [x] Create a root `tests/` directory.
- [x] Add focused tests for `math_utils` parity, division, base conversion, logs, and factorization behavior.
- [x] Add tests for `collatz_function`, `inv_collatz_map`, `generate_iterates`, and cycle detection.
- [x] Add tests for parity sequence helpers and binary sequence conversion helpers.
- [x] Add smoke/regression tests for stable coset transforms before rewriting coset internals.
- [x] Add regression tests for `PowerCosetSymbolic`, generalized `Ctree`, and `inv_collatz_map`-backed tree construction.
- [ ] Convert useful notebook test cells into pytest tests instead of keeping assertions only in notebooks.
- [x] Convert stable cycle notebook formulas for parity-vector affine maps, denominators, numerators, AB block construction, and reverse residual sums into pytest-covered package code.
- [ ] Mark heavyweight optional dependency tests explicitly so the default suite stays fast.

## Priority: P1 Core Rewrite

- [ ] Split `coll_functions.py` into smaller modules by concern.
- [ ] Split `coset.py` into pure data models, symbolic transforms, persistence helpers, and notebook display helpers.
- [x] Replace print-on-import optional dependency fallbacks with explicit optional dependency checks.
- [ ] Remove unused imports, dead helper functions, and notebook-only side effects from importable modules.
- [ ] Replace duplicated direct-execution import bootstraps in tools with
  console scripts or another packaging-aware entrypoint once the tool CLI
  surface is stable.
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

- [x] Add headers, modernize obvious imports, and strip outputs from the retained tree and AB-tree exploration notebooks.
- [ ] Strip notebook outputs and execution counts unless output is intentionally part of documentation.
- [ ] Add a short purpose markdown cell to each retained active notebook.
- [ ] Add a standard header markdown cell to each retained notebook explaining what it does, why it exists, key inputs, key outputs, and current status.
- [ ] Link each retained notebook to related package modules, tests, and standalone docs where available.
- [x] Link cycle notebooks to `collatz.cycles`, `tests/test_cycles.py`, and cycle research documentation.
- [ ] Replace copied helper functions in notebooks with imports from `collatz`.
- [ ] Modernize notebook imports by group using `docs/notebook-import-modernization.md`.
- [ ] Keep active notebooks concise: setup, experiment, result, and next question.
- [ ] Move old exploratory notebooks to `notebooks/archive/` after useful code and tests are extracted.
- [ ] Keep converted notebooks as lightweight examples rather than source-of-truth implementations.

## Priority: P1 Documentation

- [x] Rewrite `README.md` around the new setup, test workflow, notebook workflow, and repository map.
- [x] Document the difference between library code, experiments, references, generated artifacts, and archived material.
- [x] Create standalone markdown docs in `docs/` explaining the main code modules and how they fit together.
- [x] Create standalone markdown docs in `docs/` summarizing major research threads, results, conjectures, and open questions.
- [ ] Create notebook companion docs in `docs/` for important notebook groups such as sequence parity, parity ratios, symbolic cosets, cycles, trees, and partition layers.
- [x] Create a notebook import modernization plan.
- [x] Create a cycle companion note in `docs/research/cycles.md` covering active notebooks, tested routines, and current cycle-length framing.
- [ ] Move GPT/math conversations into a consistent `docs/notes/` or `docs/archive/` structure.
- [x] Decide whether `tmp/ab-minimax-insights.md` should be promoted to
  `docs/research/` or folded into existing AB minimax notes.
- [x] Add a short development workflow section with the standard `uv` commands.
- [x] Add a testing section that explains default tests and focused lint checks.
- [x] Document the lightweight single-contributor direct-to-main workflow.
- [x] Document simple `x.y` version labels as research references rather than releases.

## Priority: P1 Research Doc Consistency and Reorganization

Audit and initial reorganization completed 2026-06-16.

### Phase 1 — Completed

- [x] Audit all research docs for cross-reference consistency and missing index entries.
- [x] Update root `README.md` Research Notes section.
- [x] Add 10 previously unindexed docs to `docs/research/README.md`.
- [x] Mark completed/parked items in `priorities.md` P2/P3 sections.
- [x] Align `theoretical-overview-map.md` "Current Practical Program" with `priorities.md`.

### Phase 2 — Subfolder reorganization (complete 2026-06-28)

Topic subfolders under `docs/research/`, each with a `README.md`:
`ab-minimax/`, `cycle-bounds/`, `integer-admissibility/`, `integer-supply/`,
`rho-cascade/`, `hercher/`, `generalized-cycles/`, `torus-analytic/`,
`surveys/`, `archive/`. Navigation files
(`README.md`, `thread-map.md`, `priorities.md`, `theoretical-overview-map.md`)
stay at root. All IAP proof docs moved to `integer-admissibility/`;
`ab-green-floor-loss-program.md` moved to `ab-minimax/`; cross-references
updated.

Explainer documents moved to `docs/explanations/` (cycle-bound-explainer,
d1-d3-routing-explainer) with supporting figures.

- [x] `step3-*` files → `integer-admissibility/`
- [x] `step4-*` files → `integer-admissibility/`
- [x] `lemma5-*` and `lemma1b-*` files → `integer-admissibility/`
- [x] `integer-admissibility-proof-outline*.md` → `integer-admissibility/`
- [x] `integer-admissibility-exact-lemmas.md` → `integer-admissibility/`
- [x] `l1b-work.md`, `floor-phase-selector-work*.md`, `terminal-carry-rigidity-proof-work.md` → `integer-admissibility/`
- [x] `d1-work.md`, `d3-bridge-harmful-middle.md`, `d1-d3-pivot-and-selector-crux.md` → `integer-admissibility/`
- [x] `l5-selector-separation-equivalence.md`, `l5_main_ab_rigidity_agent_memo.md` → `integer-admissibility/`
- [x] `gpt55-crux-review.md`, `hard-band-trajectory-scale-experiments.md`, `arch-s-adic-sturmian-directions.md` → `integer-admissibility/`
- [x] `ab-green-floor-loss-program.md` → `ab-minimax/`
- [x] `cycle-bound-explainer.md` and `d1-d3-routing-explainer.md` → `docs/explanations/`

## Priority: P0 Integer Admissibility Program (IAP) — Certificate Infrastructure

Added 2026-06-26. See `docs/research/integer-admissability-program-directions.md`.

- [x] Add `tools/probe_ab_sturmian_layer.py` as the Layer 1.5 report hub for
  AB/Sturmian foundation work, reusing row loaders and carry helpers from
  `probe_floor_phase_selector` and `lemma_f_symbolic_automaton`.
- [x] Implement `--report ab-sturmian-foundation` — per-row AB support,
  support-gap convention, continued-fraction/Ostrowski descriptors, active-phase
  summary, terminal index/context.
- [x] Implement `--report ab-local-factor-language` — certified local
  factor-language census by slope window and radius, deduped by factor and
  Ostrowski class.
- [x] Implement `--report ab-terminal-factor-exhaustion` — stabilization and
  novelty tracking for terminal factors across increasing `max_n`.
- [x] Implement `--report ab-active-phase-support` — phase atlas rows carrying
  local gap context, valley rank, rotation coordinate, and window/corridor type.
- [x] Implement `--report ab-factor-carry-interface` — join AB local/terminal
  factors to Lemma F carry-state families and bad-edge/bad-state observations.
- [x] Add `tests/test_probe_ab_sturmian_layer.py` covering factor enumeration,
  terminal-class summaries, and carry-interface joins on small rows.
- [ ] Upgrade the Lemma F symbolic frontier to accept a certified
  AB/Sturmian-derived terminal language backend once the Layer 1.5 reports
  stabilize.
- [x] Write a short theorem-facing note fixing the AB support/gap convention and
  the positive-D theorem-slope gap alphabet `\{1,2\}` interface used by the
  carry machinery.

- [x] Add `tools/probe_survivor_funnel.py` — survivor funnel ledger with all
  10 funnel stages; stages 5-8 fully integrated via block-certificate probe;
  stages 9-10 stub pending `probe_l5_adversarial_cap_residue` integration.
- [x] Add `tools/run_survivor_funnel_sweep.py` — B/L policy sweep runner with
  `v_log2_centered` B policy and `B_plus_offset` L policy; aggregate sweep CSV.
- [x] Add `tests/test_probe_survivor_funnel.py` — 33 unit and regression tests.
- [x] Launch detached screen sweeps for rows (233,147), (1024,646), (1569221,989944).
  Sessions: funnel_233_147, funnel_1024_646, funnel_stress.
  Logs: working_data/funnel_*_sweep.{stdout,stderr}.log
- [x] Launch 12h stress runs (2026-06-26):
  - funnel_233_B28: (233,147) B=28, 3 L values, est 10.5h.
  - funnel_89_relax: (89,56) B=25, centered_gate=100, est 4.5h; exercises all 10 stages.
  Logs: working_data/funnel_stress_233_147_B28.stderr.log
        working_data/funnel_89_56_B25_cgate100.stderr.log
- [x] Integrate stages 9-10 (selector cells, harmful-middle hits) via
  `classify_selector_stages` using `transport_data_to_entrance_fast`,
  `active_cell_interval_for_root`, `interval_rank`, and `harmful_middle_audit`.
- [x] Replace Fraction-based profile with exact integer rho recurrence (GMP-backed Python
  bignum). Removes PROFILE_N_LIMIT; profile now works for any n. Timing: O(n^2/64) GMP
  word-ops (~1s at n=25K, ~30s at n=125K, ~40min at n=1.5M). gmpy2 added as dependency.
- [x] Launch 12h large-n sweep (2026-06-27): rows (24727,15601), (125743,79335),
  (301994,190537), (1569221,989944). Session: funnel_large_n.
  Log: working_data/funnel_large_n_sweep.stderr.log
  Expected: 0 records at all tested B values (B_min >> B_max for these rows),
  but AB profile metadata (m_A estimates, cold/hot) computed for each row.
- [ ] Cache D/ab_rho_min across (B,L) runs for same row in sweep tool (currently
  recomputed per run; ~9× overhead for large-n sweeps).
- [ ] Implement `tools/probe_dangerous_row_enumerator.py` — enumerate hot rows.
- [ ] Implement `tools/probe_v_step_absorber.py` — v-step absorber theorem table.
- [ ] Implement `tools/probe_carry_classification.py` — first-contact carry table.

### ABC Layer 2 mechanics / sprint deliverables

Added 2026-07-03; doc cleanup completed 2026-07-04. Track against
`docs/research/integer-admissibility/abc-layer2-work.md` plus its append-only
two-determinant repair addendum.

- [x] P1 endpoint spectrum extractor — `tools/probe_abc_layer2_p1_endpoint_spectrum.py`
- [x] P2 slack difference table — parent-anchor `PhiZ` values and `h` / defect differences
- [x] P3 defect mechanism audit — determinant-one vs positive-defect comparison panel
- [x] P4 selector-motion table — `tau`, `W`, `G=tau-W`, and finite-difference tracking
- [x] P5 support-adjacency classifier — explicit `p-1=q_j+\eta` classification surface
- [x] P6 two-determinant / two-strip diagnostic — bounded sprint tooling and ranking layer
- [x] Positive-defect P6 panel summary — interpret detached near-miss run and decide promotion/demotion
- [x] Large-row Layer 2 performance pass — reduce full-`t` exact cost on largest baseline rows

### ABC Layer 2 / L2-R28 critical-window sprint (2026-07-06)

- [x] `probe_abc_layer2_l2r28_critical_window_census.py` — compact critical-window census
- [x] `probe_abc_layer2_l2r28_cut_diagnostic.py` — reflected-root global-minimum cut diagnostic
- [x] `probe_abc_layer2_l2r28_lemma_a_check.py` — Lemma A lower-approximant selection rule check
- [x] `probe_abc_layer2_l2r28_theorem_checklist.py` — theorem-facing finite critical-window checklist
- [x] `abc-layer2-work-03.md` — blackboard ledger for this session

## Research Priorities

Active mathematical experiment sequencing lives in
`docs/research/priorities.md`. Keep this TODO focused on repository structure,
workspace safety, documentation, testing, tooling, and cleanup.

## Priority: P2 Tooling

- [x] Add `tools/notebook_inventory.py` to summarize notebook metadata and migration status.
- [x] Add `tools/clean_notebooks.py` for output stripping and reproducibility cleanup.
- [ ] Add a small Makefile or task runner only if it remains simpler than direct `uv` commands.
- [ ] Consider pre-commit later, after the initial reorganization is stable.

## Priority: P2 Visualization and Apps

- [x] Decide whether `GraphViewer` should become part of the main package, a documented example, or an archived experiment: archive as a legacy experiment unless future work proves it has reusable graph-viewer logic.
- [ ] Move plotting helpers behind optional dependencies.
- [ ] Separate pure graph/tree construction from display-specific rendering.
- [x] Add tests for graph/tree data construction without requiring browser or notebook rendering.

## Priority: P2 GPT Output Converter

- [x] Decide whether `GPTOutputConverter` belongs in this repo long term: no, it is dead code for this project.
- [x] Remove the legacy `GPTOutputConverter/` utility and its Spyder project files.

## Priority: P3 Cleanup Candidates

- [ ] Remove stale Spyder project files if no longer useful.
- [ ] Remove generated logs from version control after confirming no useful data is present.
- [ ] Remove temporary Bokeh and image HTML outputs from version control.
- [ ] Remove duplicate notebook checkpoints from version control.
- [ ] Normalize file and directory names that contain spaces once imports and references are stable.
- [ ] Ensure local PDFs are ignored and remove any tracked PDFs only with explicit approval.

## Priority: P0 Theory-Result Index

Added 2026-06-29. Build `docs/research/theory-result-index.md`: a concise,
category-grouped catalog of every named lemma/theorem across the research
notes, each tagged with a status from the fixed taxonomy below. Skip lemmas
that live only in `archive/` subfolders (any folder named `archive/`) —
treat those as superseded/non-canonical by convention; only re-include a
result if a non-archived doc still states or relies on it.

**Status taxonomy** (fixed, use exactly these labels):

- **Open** — stated, not yet proved, disproved, or certified.
- **Proved** — complete symbolic/logical argument.
- **Data-supported** — no counterexample found in computational search; not a proof.
- **Certified** — verified by an automated certificate/checker over a stated finite range (give the range).
- **Falsified** — counterexample found / disproved.
- **Superseded** — replaced by a later cleaner/stronger statement; kept for provenance only.

**Stages** (work one at a time, update this checklist as each completes):

- [x] Stage 0 — scaffold `docs/research/theory-result-index.md` with the
  status legend and one section per topic subfolder.
- [x] Stage 1 — `cycle-bounds/` + `ab-minimax/`: AB minimax theorem, finite
  cycle-length bound, Hamming-2 large-row deficit, cyclic-matrix-lattice results.
- [x] Stage 2 — `integer-admissibility/` part A (non-archive only):
  `floor-phase-work/` (Lemmas A–F, Beatty/Christoffel/Hensel chain, Lemma F
  automaton) and `lemma1-work/` + `d1-d3-work/` (L1B branch lemmas, D1/D3).
- [x] Stage 3 — `integer-admissibility/` part B (non-archive only):
  `lemma5-work/` (cap-residue sublemmas, L5B scale proof, global-pullback
  positivity, two-contact program) plus the v4-frozen outline and IAP
  directions status table.
- [x] Stage 4 — `rho-cascade/` + `hercher/`: dyadic affine cascade exact
  results, local-ladder conjecture, effective-diffuseness theorem target,
  Knight high-cycle bridge.
- [x] Stage 5 — `integer-supply/` + `generalized-cycles/` + `torus-analytic/`:
  integer-supply cylinder/scale-cap results, generalized `mx+q` fiber
  formula and hit-table findings, torus closure equation derivation.
- [x] Stage 6 — `surveys/` + cross-cutting root docs + final pass: wrote
  Surveys And Cross-Cutting section (surveys/ has no named results; added
  Target A–E and AB/Sturmian Selector Lift Gap Conjecture from
  `arch-s-adic-sturmian-directions.md`); fixed 9 entries missing algebraic
  expressions; added Notation And Glossary section (~80 symbols/terms).

## Priority: P1 Working Data Index and Organization

Added 2026-07-01. Organize and index `working_data/` (~1690 root-level files:
~250 MD reports, 616 CSVs, 340 logs, 109 .zsh scripts, plus existing subfolders).
Folder map: `working_data/FOLDER_MAP.md`. Index files: `working_data/INDEX_REPORTS.md`
and `working_data/INDEX_DATA.md`.

**Folder groups to create (~29 new subdirs at `working_data/`):**
`ab_layer0/`, `ab_lorenz/`, `ab_sturmian_green/`,
`augmented_state/`, `candidate_lorenz/`, `cylinder_supply/`, `d1_d3_work/`,
`entry_scale_trie/`, `floor_phase/`, `ga_ordering/`, `hercher/`, `l1b_hse/`,
`l5_adversarial_cap/`, `l5_cap_windows/`, `l5_hidden_pressure/`, `l5_selector/`,
`l5_diagnostics/`, `large_defect/`, `local_ladder/`, `residue_spectrum/`,
`rho_cascade/`, `run_block_bridge/`, `scale_cap_ab/`, `scale_cap_symbolic/`,
`supply/`, `terminal_deficit/`, `tnh_gen_notes/`, `torus/`, `trajectory/`.

**Stages** (work one group at a time; update this checklist as each completes):

- [x] Stage 0 — Define folder map (`working_data/FOLDER_MAP.md`), scaffold
  `working_data/INDEX_REPORTS.md` and `working_data/INDEX_DATA.md`.
- [x] Stage 1 — AB / Sturmian group: create `ab_layer0/`, `ab_lorenz/`,
  `ab_sturmian_green/`; move matching `ab_layer0_*`, `ab_lorenz_*`,
  `ab_green_*`, `ab_sturmian_*` files.
- [x] Stage 2 — Augmented state, candidate Lorenz: create `augmented_state/`,
  `candidate_lorenz/`; move matching files.  All `abc_*` files left untouched
  (WIP — do not move or reorganize).
- [x] Stage 3 — Cylinder/supply/ext-tail: create `cylinder_supply/`, `supply/`;
  move `cylinder_*`, `integer_tail_*`, `prefix_*`, `two_sided_cylinder_*`,
  `ext_tail_survey_*`, `supply_*` files.
- [x] Stage 4 — D1/D3, entry/trie, floor phase, GA, Hercher, local ladder,
  rho cascade, run block bridge: create the corresponding folders; move
  matching files.
- [x] Stage 5 — L1B/HSE group: create `l1b_hse/`; move `l1b_*`,
  `high_suffix_escape_*`, `low_entry_range_*`, `l5_l1b_*` files.
- [x] Stage 6 — L5 group: create `l5_adversarial_cap/`, `l5_cap_windows/`,
  `l5_hidden_pressure/`, `l5_selector/`, `l5_diagnostics/`; move all `l5_*`
  and `l5b_*` files by prefix.
- [x] Stage 7 — Scale cap / symbolic / residue / torus / trajectory / terminal:
  create `scale_cap_ab/`, `scale_cap_symbolic/`, `residue_spectrum/`, `torus/`,
  `trajectory/`, `terminal_deficit/`, `large_defect/`; move matching files.
- [x] Stage 8 — tnh-gen notes: create `tnh_gen_notes/`; move all root-level
  `tnh_gen_*.md` input/output packets and logs there (leave `tnh_gen_prompts/`
  intact).
- [x] Stage 8b — Additional families found during execution: created
  `adversarial_trace/`, `beam_supply/`, `closure_entry/`, `funnel_jobs/`,
  `hard_band_high_row/`, `integer_cone/`, `integer_itinerary/`,
  `low_entry_mtail/`, `misc_infra/`, `phase_structure/`, `return_window/`,
  `run_scripts/`, `step3/`, `step4/`, `word_cylinder/`; moved all matching
  files.  Root now contains only `abc_*` (WIP) and index/planning files.
- [x] Stage 9 — Build `INDEX_REPORTS.md`: read each MD report in each subfolder
  and write a one-to-three line entry: report name, tool/probe that generated
  it, research topic, key findings or status. **Done 2026-07-02** — 30 sections,
  2,280 lines covering all research folders.
- [x] Stage 10 — Build `INDEX_DATA.md`: for each CSV family (grouped by
  probe name and row parameters), write a catalog entry: filename pattern,
  tool, parameters, what is stored, cross-link to the relevant MD report.
  **Done 2026-07-02** — 1,268 lines covering all CSV families across root-level
  and miscellaneous probe folders.

## Open Decisions

- [ ] Choose final package name: keep `collatz` or use a more specific project name.
- [ ] Choose whether notebooks should remain first-class research artifacts or become examples only.
- [ ] Choose how much backward compatibility to preserve for old notebooks.
- [ ] Choose whether optional math dependencies such as `gmpy2`, `sympy`, `scipy`, and `z3` should be installed by default or in extras.
- [ ] Choose whether this repo should contain only Collatz work or also adjacent utilities like GPT conversion.
