# TODO — Historical Completed And Deferred Ledger

Archived: 2026-07-14

This file preserves former global checklists as a historical ledger. Checked
items are completed. Unchecked items are inactive unless explicitly
reactivated in a task-local plan. Do not add new work here.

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

## Priority: P0 IA AB-Isolation And Structural-Amplification Program

Added 2026-07-14 after agreement among the human lead, GPT theory agent, and
Codex.  The objective is expedient exclusion of nontrivial integer cycles, not
preservation of the repository's current proof architecture.  Existing results
must be used within their proved scope; new structural theorems may replace the
current IA routing entirely.

### Stage 1 — Preserve and promote the new algebra

- [x] Create an immutable, standalone AB-isolation synthesis snapshot with
  claim-by-claim status and provenance.
- [x] Prove-check and promote the legal maximum-rooted bridge bijection.
- [x] Promote the unconditional nonzero-bridge isolation wall and its support,
  height, excursion, and band-depth consequences.
- [x] Promote the laminar interval-token decomposition.
- [x] Promote the unrestricted rooted rank-one minimum theorem; retain
  primitivity and canonical plateau tie-breaking as separate debts.
- [x] Record the large-row scaling bounds, including
  $G_0/m_A\asymp 1/u$, before interpreting the wall as a full-width result.
- [x] Update `docs/research/theory-result-index.md` only after each promoted
  statement has a checked theorem source.

### Stage 2 — Audit the IA interfaces

- [x] Reconcile $M_{u,z}$, the mechanical rooted numerator, $R(w_A)$, and the
  AB minimum coordinate $m_A$ without silently identifying distinct objects.
- [x] State the exact Layer 0 lower-bound import and distinguish its infinite
  survivor strip from any finite computed row panel.
- [x] Audit maximum-root tie-breaking, primitive-necklace reduction, and the
  logical relationship between residue divisibility and carry coordinates.
- [x] Audit the exact scope of the existing ABC zero-bridge / parent-anchor
  obstruction and every proposed Layer 2 or RLL routing interface.
- [x] Produce one compact current debt matrix; do not scatter new priorities
  across parallel direction files.

### Stage 3 — Build neutral row and band computation

- [ ] Derive and test fast Christoffel/Euclidean evaluators for $M_{u,z}$,
  $M_{u,z}\bmod 2D$, the minimum eligible singleton weight, and interval-token
  sums without explicit expansion of enormous mechanical words.  Exact and
  modular $M_{u,z}$ plus the singleton minimum are complete; fast arbitrary
  interval-token sums remain.
- [x] Build a streaming, detached width-and-band probe with focused tests.
- [x] Validate the probe against the exhaustive $n\le18$ canonical-loss data.
- [ ] Run a moderate exact row panel and a declared near-critical
  continued-fraction row panel before attempting larger searches.
- [x] Run the moderate exact panel through $n=256$ and the declared six-row
  existing IA panel through $(1{,}569{,}221,989{,}944)$.
- [x] Report full-width status, excluded top bands, first attainable band,
  bandwise support caps, and exact completeness limitations.
- [x] Keep compute summaries factual: literal mathematical observations are
  allowed, but program interpretation and next-step recommendations are not.

### Stage 4 — Search for structural amplification

- [ ] Measure the successive restrictions from legal bridges to primitive
  words and exact residue-band compatibility without treating equivalent
  residue and carry formulations as independent evidence.
- [ ] Attack singleton, one-interval, and rank-two residue nonattainment where
  the band diagnostic proves those ranks exhaustive.
- [ ] Search for primitivity, canonical-root, residue, carry, or cyclic-closure
  structure that amplifies the unrestricted $O(m_A/u)$ wall toward the full
  surviving Archimedean width.
- [ ] Return neutral compute packets to the GPT theory agent for interpretation
  and theorem generation.

### Stage 5 — Reorient the canonical IA program

- [ ] Archive the pre-isolation IA directions only after the audit and first
  diagnostic are complete.
- [ ] Rewrite the canonical IA directions around the strongest surviving
  global route; treat top-band isolation, full-width amplification, sparse
  residue/carry cells, ABC, and RLL as replaceable modules rather than a fixed
  proof plan.
- [ ] Update IA navigation and debt references, leaving one canonical current
  directions file and clearly archived superseded strategies.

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
`docs/research/integer-admissibility/direct-exclusion/abc-layer2-work.md` plus its append-only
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

### IAP Terminology and Explainer Correctness Reset (2026-07-13)

Added after external review of
`docs/explanations/integer-admissibility-explainer.md`. Treat this as a
multi-stage cleanup before expanding the explainer series. Goal: make the
public-facing explainers and canonical research notes agree on scope, theorem
status, row domains, and terminology.

**Current IA explainer terminology decisions**

These boxes record implementation in
`docs/explanations/integer-admissibility-explainer.md`. Repo-wide propagation
remains separately tracked in Stage 2.

- [x] Adopt a stable root/necklace convention:
  - `word` / `rooted word` for an ordered binary string with a chosen start;
  - `necklace` for a cyclic equivalence class of rotations;
  - state AB uniqueness as "unique floor-maximizing necklace", with rooted
    maximizers exactly its cyclic rotations.
- [x] Standardize the AB-supported row domain:
  `1/2 <= u/n < 1/log_2(3)` for positive-denominator A/B block rows, with
  `a = 2n - 3u >= 0` and `b = 2u - n >= 0`.
- [x] Separate `parity word` from `branch word`: integer trajectories have
  parity words; rational branch compositions use branch labels, with
  odd-denominator parity explained only when needed.
- [x] Replace loose "cocycle" usage:
  - local multiplier `a_j`;
  - segment multiplier `A(j,k)`;
  - one-period multiplier `A_cyc`;
  - first-order nonhomogeneous periodic recurrence for
    `g_{j+1} - a_j g_j = kappa_j`;
  - reserve "cocycle", "monodromy", and "twisted coboundary" for specialist
    research contexts where those abstractions do actual work.
- [x] Fix proof-status labels in the current explainer: Layer 0 and Layer 1 are
  unconditional in the narrow AB mechanical program; Layer 2 remains
  conditional on named debts unless the canonical proof file is updated to
  close them.
- [x] Standardize empirical/proved language in the current explainer: use
  `Proved`, `Data-supported`, `Certified`, `Open`, and `Conditional` consistently with
  `docs/research/theory-result-index.md`; avoid presenting probe-consistent
  null models as theorems.

**Stage 0 — Audit and source of truth**

- [x] Start `docs/research/symbol-glossary.md` as the working canonical symbol
  glossary, seeded from the IA explainer glossary, and link it from `AGENTS.md`.
- [ ] Make a terminology audit table in
  `docs/research/integer-admissibility/terminology-cleanup.md` covering:
  AB-supported rows, rooted words/necklaces, branch/parity words, fixed-point
  profiles, cylinder residues, transport/cocycle terms, and proof-status
  labels.
- [ ] Identify canonical source docs for each term/theorem and mark stale or
  superseded docs, without rewriting archived originals.
- [x] Cross-check the current explainer against:
  `ab-minimax/ab-minimax-proof.md`,
  `ab-mechanical-obstruction-proof/ab-obstruction-proof-v2.md`,
  `integer-admissibility/cycle-bridge-work.md`, and
  `theory-result-index.md`.

**Stage 1 — Immediate correctness pass on current explainer**

- [x] Restrict AB construction and AB minimax statements to the AB-supported
  positive-denominator strip.
- [x] Rewrite the AB minimax proof sketch so run normalization covers both
  long zero-runs and long one-runs before reducing to `A=10`, `B=110` blocks.
- [x] Replace "unique AB word" claims with necklace/rooted-rotation language.
- [x] Correct the opening proof-status box and §10 so the narrow AB result is
  described as routed through Layers 0-1 and reduced to explicit Layer 2 debts,
  not as a completed cycle exclusion unless the debts are actually closed.
- [x] Soften divisibility-null language to "observed / data-supported /
  consistent with random-residue null model" unless a theorem is cited.
- [x] Rewrite §4 as a first-order nonhomogeneous recurrence with periodic
  coefficients and a periodic boundary condition;
  remove or sharply shorten the algebraic-topology detour.
- [x] Clarify that each canonical residue is defined modulo `2^n`, while the
  one-step transition between rotated roots is determined only modulo
  `H=2^(n-1)`; choosing the next representative introduces the bounded
  carry/source term.
- [x] Define exact return quality as `Q_j = +infinity` when the return gap is
  zero; use large finite `Q_j` only for near-returns.
- [x] Tighten shadow/phase claims by stating selector/minimum-phase and sign
  hypotheses explicitly; mark remaining phase-location claims as empirical.
- [x] Reserve capital `Q` for return quality (`Q_j`, threshold `Q_min`) and
  rename other collided uses in the IA explainer: determinant parent
  `U_par/V_par`, selector entrance `Y_b`, AB parent-anchor interval
  `\mathcal A_p`, selector harmful-middle interval `\mathcal M_p`,
  atlas cells `\mathcal C_i`.

**Original review coverage ledger**

This ledger covers the remaining recommendations from the comprehensive GPT
review, including the smaller §1, Green-kernel, shadow, naming, and organization
points that are easy to lose behind the five headline corrections above.

- [x] Replace the inaccurate "independent sub-problems" framing with the two
  possible counterexample behaviors, and call `T_0,T_1` the shortcut Collatz
  branches rather than the fully accelerated odd-only map.
- [x] Distinguish rational branch words from integer parity words throughout
  the opening construction; describe the rational object as a branch-labeled
  cycle rather than assuming its labels are already realized integer parities.
- [x] Rename `rho(w)` the rooted-word **translation numerator**, retain
  **rooted cycle numerator** only in the fixed-point context, and define the
  phase-indexed translation-numerator profile because `rho` is root-dependent.
- [x] In the Green-kernel section, derive the flip-forcing identity, distinguish
  the local multiplier from segment and one-period multipliers, note that
  `A_Delta=A_cyc` for row-preserving comparisons, and avoid claiming that the
  representation is indispensable to every possible proof.
- [x] Use the positive-denominator inequality itself instead of the ambiguous
  geometric phrase "above the critical line".
- [x] Standardize the current explainer's main overloaded terms: **cyclic
  profile** for `(X_j)`, **floor** for its minimum, **entry exponent** for
  `log_2 R_j`, and separate notation for return quality, determinant parents,
  parent-anchor intervals, harmful-middle intervals, and atlas cells.
- [x] Correct the shadow discussion so a small floor controls `X_B` only under
  a minimum-phase/selector hypothesis, and any deviation-sign restriction is
  stated as a branch hypothesis rather than a consequence of the identity.
- [x] Derive the branch-dependent normalized carry-source range in the
  explainer from the supported modulus-loss identity
  `R_{j+1} = T_{w_j}(R_j) + kappa_j H`: `kappa_j in {0,1}` on zero branches
  and `kappa_j in {-2,-1,0,1}` on one branches.
- [x] Audit imported exact statements in the Green/carry and triangular-address
  sections for canonical lemma links, so readers can distinguish short local
  derivations from proof results imported from research notes.
- [x] Reserve **cyclic profile** and **floor** in the current explainer's main
  prose as well as the glossary; use **minimum neighborhood** for local
  geometry instead of the overloaded "lower envelope" wording. Repo-wide
  propagation remains a Stage 2 task.
- [x] Keep the undergraduate mathematical framework, proved structural
  results, certified computations, data-supported phenomena, conditional
  programs, open conjectures, glossary, and repository navigation visibly
  separated through a claim-status key, section map, and local status labels.

**Stage 2 — Repo-wide terminology refactor**

- [ ] Update non-archived explanation docs under `docs/explanations/` to the
  new terminology, especially `layer2a-*`, `layer2b-*`, `layer2c-*`,
  `layer2d-*`, and `d1-d3-routing-explainer.md`.
- [ ] Update non-archived research READMEs and canonical proof summaries under
  `docs/research/integer-admissibility/`, `docs/research/ab-minimax/`, and
  `docs/research/rho-cascade/` where they use stale AB/cocycle/status wording.
- [ ] Update `docs/research/theory-result-index.md` entries if any result
  status changes from the cleanup.
- [ ] Search tools and tests for user-facing terminology strings; rename only
  CLI/output labels where the old term would mislead, preserving code APIs
  unless a separate migration is worth it.

**Stage 3 — Explainer restructure**

- [x] Distinguish the explainer's genres in place with a claim-status taxonomy,
  section-level status map, and local labels for mixed sections.
- [ ] Decide whether the current monolithic explainer remains the overview or
  becomes a staging draft for the Layer 0/1/2 explainer series.
- [ ] Rebuild the planned Layer 0/1/2 notebook outlines after the terminology
  reset, so visualizations teach the corrected vocabulary from the start.
- [ ] Keep empirical panels adjacent to status caveats and raw-data/probe links.

**Stage 4 — Completeness and consistency sweep**

- [ ] Add a lightweight doc lint checklist for major explainers:
  row-domain stated, rooted/necklace distinction stated, proof status stated,
  empirical claims labeled, canonical references linked, and archived sources
  not cited as current unless explicitly marked.
- [ ] Run a repo-wide grep checklist before each explainer release:
  `unique AB word`, `positive-denominator row`, `cocycle condition`,
  `cycle exclusion`, `proof complete`, `divisibility turns out`,
  `integer admissibility = divisibility`.
- [ ] Re-read all non-archived IAP docs after the terminology pass and log
  remaining inconsistencies in this TODO section rather than scattering notes.
- [ ] Only after the terminology reset, resume figure/notebook generation for
  the Layer 0/1/2 explainer series.

### Explainer Document Series — Layer 0 → Layer 2 (2026-07-06)

Following the 2026-07-09 scope correction, treat this section as the explainer
build plan to resume **after** the terminology and correctness reset above.
The target is three self-contained documents covering the narrow AB mechanical
obstruction program, the conditional Layer 2 debts, and the bridge problem
needed for any full cycle result.

**Target audience: advanced undergraduate mathematics.** This means the explainers must do
the extra lifting to introduce every non-elementary concept from scratch: Beatty sequences,
continued fractions and Farey neighbors, Sturmian sequences and the cylinder interval picture,
rotation coding, segment multipliers and periodic recurrences, Christoffel words and their combinatorial structure,
centered walks and lower-record conditions, and the Layer 2 forbidden-arc geometry. No
graduate-level prior knowledge assumed.

Implementation details (code layout, display standards, module plan, build order) are in
`docs/explanations/impl-note.md`.

**Workflow: notebooks first, then standalone docs.**
Each explainer is developed as an interactive Jupyter notebook under `notebooks/nb explainers/`.
Notebooks serve as the exploratory space: they contain explanatory markdown cells, runnable
examples on small concrete rows, embedded visualizations, and interactive widgets where useful.
Once a notebook is clean and complete, convert it to a standalone markdown explainer doc in
`docs/explanations/`. This gives both an interactive artifact and a readable reference.

**Visualization notebooks (parallel track).**
Build dedicated visualization notebooks under `notebooks/nb lattices/` before or alongside the
explainer notebooks. These generate the figures that feed into the explainers. The existing
`notebooks/nb lattices/lattice_explore.ipynb` uses a log₃(x) lambda-layer idiom
(trajectories vs power-of-3 bands); this is a different frame from what the new material needs.
New visualizations required:

1. **Rotation-circle / cylinder-arc diagram** — plot {jα} mod 1 as points on the unit
   interval; shade cylinder intervals as colored arcs; animate or step through support
   index j. Needed for Layer 1.
2. **Beatty/support-gap bar chart** — color-coded strip showing g_j ∈ {1,2} for a small row;
   highlight the main cylinder band [n−u, n−u+M). Needed for Layer 1.
3. **CF convergent tree diagram** — show the Stern–Brocot / CF tree path to a near-critical
   row; highlight the determinant parent U_par/V_par and the semiconvergent chain. Needed for Layer 1.
4. **Forbidden arc diagram** — unit circle with arc [0,R) shaded; plot the intercept β_i
   values and show they land outside the forbidden zone. Concretizes Lemma B. Needed for Layer 2.
5. **Centered walk staircase** — plot C_j = Σ(c_k − λ*) for a small Christoffel word;
   mark j=0 and j=m; show j=m is the global minimum (the endpoint-root condition). Needed
   for Layer 2.
6. **Run-skeleton / valley graph** — AB word valleys as nodes, B^b A run-blocks as edges;
   annotate φ_i values; animate or highlight the reflected cut i_h. Needed for Layer 2.

---

**Concepts requiring explicit undergraduate-level introduction** (work into the notebooks;
do not assume prior knowledge):

*Layer 0 notebook prerequisites:*
- Accelerated Collatz map T_0, T_1 and parity words (already in `cycle-bound-explainer.md`;
  recap concisely)
- Beatty sequences: what {⌊jα⌋} looks like geometrically; why the AB word arises from
  balancing A and B blocks as uniformly as possible
- AB Minimax Theorem: intuition (any swap that creates a longer run of 0s lowers the floor)
  before stating the formal result

*Layer 1 notebook prerequisites:*
- Continued fractions from scratch: the CF algorithm for log₂3; convergents p_k/q_k;
  the Farey neighbor / CF parent condition Q_par·n − P·u = 1; semiconvergent chains
- Irrational rotation on the circle: why {jα} mod 1 is equidistributed; what a
  "cylinder interval" is (a contiguous arc of rotation points corresponding to a fixed
  local pattern); why cylinder intervals are described by linear fractional functions of s
- Integer wall depth: the Diophantine coordinate δ measuring position within a cylinder;
  why δ = (j−1)n − (p−2)u is an integer and lives in [0, M)

*Layer 2 notebook prerequisites:*
- First-order periodic recurrences: local and segment multipliers, repeated
  substitution around one period, and how segment products compose when
  segments concatenate
- Green transport and profile response: how a small word perturbation (flip) propagates
  through the cyclic profile via the Green function; intuition via a concrete flip example
- Christoffel words: definition as balanced binary words; connection to Beatty sequences
  and the Stern–Brocot tree; why the run skeleton B^{2+c_i}A is a binary Christoffel word
- Centered walks and lower-record conditions: define C_j = Σ(c_k − λ*); explain what it
  means for j=m to be a strict global minimum (the endpoint-root condition E_{ρ*});
  build intuition with small examples before stating the proof target
- Forbidden arc geometry: how the Lemma B intercept structure [0, R) arises from the
  affine barrier; why R = max_{L∈D} {Lα} and the union of arcs collapses to a single arc

---

**Notebook and doc targets:**

Layer 0 notebook: `notebooks/nb explainers/layer0_archimedean_narrowing.ipynb`
- Parity words, AB word construction, AB Minimax (with swap intuition and worked example)
- Direct envelope M(n,u) < z/ε and Barina threshold; survivor strip
- Interactive: slider over rows showing M(n,u) vs threshold; AB profile plot for chosen row

Layer 1 notebook: `notebooks/nb explainers/layer1_sturmian_cylinder_mechanics.ipynb`
- CF intro → rotation circle → cylinder intervals → support-gap bar chart for small row
- Main cylinder 2212121, wall depth δ, radius-3 partition
- Determinant-one forcing: active phase p = P+2; triangular address (J,δ)
- Semiconvergent chain; parent-anchor endpoint interface
- Interactive: choose a row, see CF tree path, cylinder arcs, and active phase highlighted

Layer 2 notebook: `notebooks/nb explainers/layer2_christoffel_obstruction.ipynb`
- Periodic recurrence → Green response → three-term decomposition (G_prof + σ_Δ + T_drift)
- Valley Band Lemma: interactive demo on small words showing min always at A→B boundary
- Run-skeleton reduction: derive binary Christoffel structure c_i ∈ {0,1}
- Christoffel words primer with examples; centered walk C_j on concrete words
- Endpoint-root set E_{ρ*}: definition, examples, relationship to lower-record cuts
- Reflected cut i_h: show on concrete rows that the triangular address maps to a lower record
- Forbidden arc diagram and Lemma B exclusion
- Status of remaining proof debts (§5.8–5.9)

Visualizations live inside the explainer notebooks, not in separate files. Each diagram
appears immediately adjacent to the prose that references it. If any viz utility functions
are genuinely shared across notebooks (e.g. a rotation-circle renderer used in both Layer 1
and Layer 2), extract them to `collatz/explainer_viz.py` rather than a separate notebook.

Standalone docs (written after notebooks are clean, using the notebook figures):
- `docs/explanations/layer0-explainer.md`
- `docs/explanations/layer1-explainer.md`
- `docs/explanations/layer2-explainer.md`

---

**Work sequence:**

- [ ] Create `notebooks/nb explainers/` folder; add `collatz/explainer_viz.py` stub for
      shared rendering helpers (rotation circle, support-gap bar, walk staircase, etc.)
- [ ] Build `notebooks/nb explainers/layer0_archimedean_narrowing.ipynb` — AB minimax
      walkthrough; AB profile plot; (n,u) plane with critical line and survivor strip;
      interactive slider over rows showing M(n,u) vs threshold
- [ ] Build `notebooks/nb explainers/layer1_sturmian_cylinder_mechanics.ipynb` — CF intro
      with convergent tree; rotation-circle with cylinder arc intervals; support-gap bar
      chart; main cylinder 2212121 demo; determinant-one forcing; triangular address grid
- [ ] Build `notebooks/nb explainers/layer2_christoffel_obstruction.ipynb` — transport
      via a periodic-recurrence primer; Green response on concrete flip; Valley Band Lemma demo; run-skeleton
      derivation; Christoffel word primer; centered walk staircase; endpoint-root set;
      forbidden arc / Lemma B diagram; reflected cut i_h demo; proof debt status
- [ ] Convert layer0 notebook to `docs/explanations/layer0-explainer.md`
- [ ] Convert layer1 notebook to `docs/explanations/layer1-explainer.md`
- [ ] Convert layer2 notebook to `docs/explanations/layer2-explainer.md`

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

## Completed/Superseded — IA Direction 13 Boundary Transport

Archived: 2026-08-25

The 2026-08-24 Direction-13 queue activated the exact cyclic-boundary epoch,
EIS Direction 02, BHC Direction 02, and `IA13-CDIR-04`. Its `BD-0` and `BD-1`
computations completed. `XRS-R21` superseded the proposed universal backward-
trace cap, while `BHC-R11`--`BHC-R13` completed and froze the standard
phasewise categorical route. The unresolved multiseam, pointwise zero, and
positive-realization obligations were retyped rather than discarded in
active IA Direction 14. `BD-2` did not open and was not transferred.

## Later Archived Queue — IA Directions Through 10

Archived: 2026-08-16

The former live `TODO.md` IA Loss-Ladder Closure section accumulated the
completed and superseded Direction 05--10 activation batches together with
open ER/MCC, GES, sheet, loss-ladder, Fourier, fixed-row compression, and
cross-row tasks. Direction 11 replaced that mixed historical queue with one
compact endpoint-image checklist.

The mathematical and chronological content remains preserved in the frozen
sequential IA directions, dated reset snapshots, module work ledgers, and the
2026-08-15 theory-return intake/audits. None of the unchecked predecessor
items is active unless Direction 11 explicitly reintroduces it.

## Completed/Superseded — IA Direction 14.1 Single-Track Queue

Archived: 2026-08-26

Direction 14.1 separately queued absolute-phase separation, affine positive
girth, lossy closure, aggregate-resource method-class bounds, conditioned
support/scale work, and terminal positive realization. Direction 14.2
supersedes that sequencing. Closure, affine identity, and lossy descent now
remain active only when paired in the same theory round with an exact
intractability attack on the shared carrier. Aggregate-resource and all other
numerical bounding work are removed from the program; support, height, scale,
span, rank, and component arithmetic may only point toward a qualitative
structural question.
