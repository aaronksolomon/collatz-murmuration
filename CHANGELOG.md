# Changelog

## [Unreleased]

### Added

- `docs/research/integer-admissibility/descent-completion/green-envelope-shadowing/`: new GES workspace with
  results GES-R1–R6 (common-clock normal form, comparison/pulse forcing, legal upper
  envelope, global crossing flux, strict uncrossing energy, carry overshoot pseudo-orbit).
- `docs/research/integer-admissibility/descent-completion/order-apery-carry/directions/order-apery-carry-directions-03.md`:
  active OAC directions epoch; closes binary-seam / higher-skip reconciliation.
- `docs/research/integer-admissibility/descent-completion/order-apery-carry/order-apery-binary-seam-proof-audit-2026-08-04.md`,
  `order-apery-exposed-carry-proof-audit-2026-08-04.md`: dated proof-audit records.
- `docs/research/integer-admissibility/descent-completion/order-apery-carry/snapshots/`: four 2026-08-04
  theory-return snapshots (exposed-carry, second-minimum, higher-skip, transverse-repair).
- `docs/research/integer-admissibility/state-packets/ia-state-packet-10.md`,
  `ia-state-provenance-10.md`: state packet current through 2026-08-04 (OAC-R1–R16, GES-R1–R6).
- `docs/research/integer-admissibility/manuscript-v5/`: scaffold for v5 manuscript
  reorganization (README, TODO, approval log, relocation map, editorial snapshots).
- `tools/probe_ges_dynamic.py`: streaming Green-envelope / integer-shadowing probe.
- `tools/probe_oac_first_crossing_cores.py`: streaming OAC first-crossing cores probe.
- `tests/test_probe_ges_dynamic.py`, `tests/test_probe_oac_first_crossing_cores.py`: smoke tests.
- Three GES notation entries added to `docs/research/symbol-glossary.md` and
  `docs/research/integer-admissibility/ia-canonical-symbol-glossary.md`.

### Changed

- `AGENTS.md`: added reserved-terminology section (probe outcome / supporting evidence /
  empirical result / theoretical result); sharpened results-file and empirical-file definitions.
- `docs/research/results-file-standard.md`: added §0 reserved terminology, formula-first
  requirement, `**Bound Result.**` and `**Compute Support.**` block labels.
- `docs/research/empirical-result-index.md`: added selectivity note; date updated to 2026-08-04.
- `docs/research/integer-admissibility/descent-completion/order-apery-carry/order-apery-carry-results.md`:
  OAC-R7b through OAC-R16 promoted (exact second stratum, integral state envelope,
  principal exact-carry exclusion, parity pin, comparable-carry rank growth,
  noncoprime transverse residue, binary-seam unit-carry obstruction, four-state seam
  compression, first-crossing budget trap, higher-carry defect walk).
- `docs/research/integer-admissibility/descent-completion/order-apery-carry/order-apery-carry-work.md`:
  four 2026-08-04 theory-return entries appended.
- `docs/research/theory-result-index.md`: OAC-R7b–R16 entries added; new §1.2i
  with GES-R1–R6 entries; GES-C1 and GES-C2 flagged as open conjectures.
- `docs/research/README.md`, `docs/research/integer-admissibility/README.md`:
  GES workspace registered in navigation and workspace table.
- `docs/research/integer-admissibility/descent-completion/order-apery-carry/directions/order-apery-carry-directions-02.md`:
  marked superseded; pointer to directions-03 added.
- `docs/research/integer-admissibility/descent-completion/order-apery-carry/order-apery-carry-directions.md`:
  stable pointer updated to directions-03.

- `docs/research/integer-admissibility/direct-exclusion/abc-layer2-work-03.md`: blackboard ledger for
  L2-R28 critical-window session work.
- `tools/probe_abc_layer2_l2r28_critical_window_census.py`: compact L2-R28 critical-window census.
- `tools/probe_abc_layer2_l2r28_cut_diagnostic.py`: reflected-root global-minimum cut diagnostic.
- `tools/probe_abc_layer2_l2r28_lemma_a_check.py`: active lower-approximant selection rule (Lemma A) check.
- `tools/probe_abc_layer2_l2r28_theorem_checklist.py`: theorem-facing finite critical-window checklist.
- `docs/research/integer-admissibility/direct-exclusion/abc-layer2-results.md`: L2-R16 — Reflected
  Minimizer Law promoted from numerical-evidence section to a named theorem target,
  distinguished from the algebraic content of L2-R10.
- `docs/research/integer-admissibility/archive/`: four superseded session-specific
  planning files moved here (`ab-sturmian-layer-design.md`,
  `ab-sturmian-n1024-baseline-2026-06-29.md`, `abc-layer15-probe-plan-20260701.md`,
  `d1-d5-data-push-plan-20260701.md`).

### Changed

- `abc-layer1-main-results.md` → `abc-layer1-results.md`;
  `abc-layer2-main-results.md` → `abc-layer2-results.md` (dropped `-main-` infix).
- `abc-layer2-results.md`: L2-R10, L2-R13, L2-R14, L2-R15 status labels sharpened
  to separate proved algebraic identities from numerical evidence / theorem targets.
- `abc-program-directions.md`: updated to 2026-07-04; added current-status snapshot
  and links to layer result files.
- `integer-admissability-program-directions.md`: status addendum noting the file is
  now read alongside the ABC layer-result stack.
- `docs/research/priorities.md`: active queue rewritten — Layer 2 theorem upgrade
  at top; Lemma F demoted to contingent backstop; current working interpretation
  framing Layer 2 closure as the main open front.
- `docs/research/thread-map.md`, `docs/research/README.md`,
  `docs/research/integer-admissibility/README.md`, root `README.md`: updated to
  reflect ABC layer-result stack and corrected subfolder paths throughout.
- All stale cross-references to renamed/moved files updated in `abc-layer2-work.md`,
  `theory-result-index.md`, `cylinder-program-session-summary.md`,
  `floor-phase-selector-work-2.md`, `lemma-f-automaton-summary.md`,
  `surveys/README.md`, `archive/theoretical-overview-map.md`.

### Added (prior)

- `tools/run_survivor_funnel_sweep.py` — B/L policy sweep runner.
  Implements `v_log2_centered` B policy (B_center = max(8, min(B_max, ⌊log₂v⌋+12))
  with per-row B_max cap: ≤28 for n≤10K, ≤22 for n≤100K, ≤14 otherwise).
  L policy `B_plus_offset` with L_offsets=[4,8,12] capped at v=n-u.
  Produces 17-18 runs per small row, 9 runs for stress row.
  Emits per-run CSV/JSON/MD and an aggregate sweep CSV.
  Designed for screen-detached long runs; includes runtime cost warning.

- `tools/probe_survivor_funnel.py` — Survivor funnel ledger probe for the IAP.
  Enumerates low-entry singleton records for a given row (n, u) and tracks
  candidate survival through all ten funnel stages.
  - Stages 1-4 (low-entry, floor, stability, HSE): fully implemented, exact
    Fraction arithmetic for n ≤ PROFILE_N_LIMIT=5000; NaN+warning for larger n.
  - Stages 5-8 (terminal-deficit-1, absorber, ridge, shield+no-ridge): fully
    implemented using `_find_partition`, `_block_forcing`, `_ridge_phases` from
    `probe_l1b_hse_block_certificates`. Fires only when HSE > 0.
  - Stages 9-10 (selector cells, harmful-middle hits): fully implemented.
    `classify_selector_stages` mirrors the active-cell pipeline of
    `probe_l5_adversarial_cap_residue.score_word`: computes transports to
    entrance B, finds active-cell intervals for up to 4 root candidates,
    sorts by `interval_rank` danger, and checks `prefix_base_q` (canonical
    singleton fiber at entrance) against `harmful_middle_audit`. Returns
    `(selector_active_cells, harmful_hit)` per HSE survivor.
  Output path pattern: `survivor_funnel_{n}_{u}_B{B}_L{L}.{csv,json,md}`.
  FunnelCounts dataclass includes B/L policy fields (b_policy, b_center,
  b_offset, l_policy, l_offset) for sweep indexing.
  All outputs labeled `implementation_mode=explicit`, `proof_status=diagnostic_only`.

- `tests/test_probe_survivor_funnel.py` — 33 unit and regression tests covering:
  Row dataclass validation, row metadata helpers (epsilon, log₂D, CF label,
  cold/hot status), `first_window_for_row` correctness and terminal replay,
  `compute_observables` floor ratio = 1 for AB word, branch-count conservation
  invariant, hse=0 for known rows (89,56) and (233,147) at small B,
  stress-row (1569221,989944) at B=4 returns 0 records, CSV/JSON/MD output
  writers, and floor-pass record list length matches count field.

- `data/convergents_log2_3.csv` — canonical table of CF convergents and
  semiconvergents of log₂3. 153 rows (52 with D>0), computed via mpmath at 200 dps.
  Key finding: no valid (D>0) near-convergent row exists in the range n=302K–17M;
  the gap is caused by CF coefficient a₁₄=55 making all intervening semiconvergents
  negative-D. Row (1569221,989944) used as stress row in working docs is NOT a CF
  convergent (ε≈197); it is a generic cold row.
  Generated by `tools/generate_convergents_table.py`.

- Profile computation: replaced Fraction-based `cyclic_cocycle_profile` with exact
  two-pass integer rho recurrence using GMP-backed Python bignum (`cyclic_numerator`
  + streaming recurrence). Removes `PROFILE_N_LIMIT`; works for any n. `gmpy2` added
  as dependency (was already in pyproject.toml, now installed). Verified against
  Fraction path on real records: diff < 6×10⁻¹⁴.

- 12h large-n stress sweep (2026-06-27): session `funnel_large_n`, rows
  (24727,15601), (125743,79335), (301994,190537), (1569221,989944).
  Expected: 0 records (B_min >> max feasible B for all rows), but AB profile
  metadata (m_A, cold/hot classification) is computed and recorded for each.
  Log: `working_data/funnel_large_n_sweep.stderr.log`

- Two 12h stress screen sessions launched (2026-06-26):
  - `funnel_233_B28`: (233,147) sweep at B=28, 3 L values, standard gates.
    Est. 10.5h. Tests high-density near-convergent sweep.
    Log: `working_data/funnel_stress_233_147_B28.stderr.log`
  - `funnel_89_relax`: (89,56) B=25 with --centered-gate 100.
    Min nG_A^- = 76.85 for this row → hse > 0 expected → exercises ALL 10 stages.
    Est. 4.5h.
    Log: `working_data/funnel_89_56_B25_cgate100.stderr.log`

- `AGENTS.md` note: do not run `uv run pytest` (full suite) unless user
  explicitly requests it; run only the relevant test file per new tool.

- `docs/research/integer-admissability-program-directions.md` — IAP directions
  document (new phase planning for publishable structure, certificate
  infrastructure, and survivor funnel ledger).
