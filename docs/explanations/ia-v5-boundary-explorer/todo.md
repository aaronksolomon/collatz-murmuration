# Manuscript V5 Boundary Explorer — Local Todo

Opened: 2026-08-31

Status: v5-only walking skeleton implemented; initial evaluation pending

This is the local implementation plan requested for the v5 exploration
companion. It is not a research queue and does not authorize a computational
probe.

## 0. Freeze The Mathematical Contract

- [x] Extract the exact v5 definitions and hypotheses for canonical rooting,
  bridge reconstruction, residue order, $H_r$, $M$, $d_r$, $V_L$, $Q_L$,
  temporal pullback, $Y_L$, and $C_L$.
- [x] Freeze a v5 notation sheet for all notebook code, prose, tables, and
  plots. Do not use current IA symbols as inline aliases.
- [x] Prepare a compact endnote-only crosswalk containing just the v5 symbols
  used by the notebook, their current canonical IA counterparts, and a terse
  type or orientation note.
- [x] Choose one threaded $(8,5,3)$ word and verify every intermediate vector
  by hand against the manuscript example.
- [x] Inventory reusable functions in `collatz/` and existing notebooks before
  moving or rewriting code; accept a function only if its orientation and
  definitions agree exactly with v5.
- [ ] Mark each planned display field as one of: definition, exact identity,
  proved necessary condition, conditional arithmetic interpretation, or
  exploratory diagnostic.

Gate: no notebook construction until the same root, orientation, exponent
order, and omitted closing edge are used consistently across every transform.

## 1. Build The Pure Transform Layer

- [x] Add or reuse a typed immutable record for one selected word carrying
  $(n,u,z)$, the input necklace, canonical root certificate, odd positions,
  zero gaps, mechanical increments, bridge, and legality status.
- [x] Implement exact word rotation and canonical-root certification.
- [x] Implement lossless conversions among rooted word, odd positions,
  zero-gap word, and bridge.
- [x] Implement the temporal-to-residue permutation $r_t=[tz]_u$ and its
  inverse with explicit coprimality validation.
- [x] Implement $H_r$, $d_r$, $V_L(X)$, and the v5
  boundary coefficients using integer coefficient vectors as the primary
  representation.
- [ ] Implement both pullbacks separately:
  - $q_t=[X^{e_t}]Q_L$ and, when defined, $c_t=[X^{e_t}]C_L$ in v5 temporal
    source order;
  - the rational and integral v5 quotients $Y_L^{\mathbb Q}$,
    $C_L^{\mathbb Q}$, $Y_L$, and $C_L$ under their exact hypotheses.
- [x] Add focused tests covering round trips, coefficient orientation,
  plateau/support identities, temporal pullback, and the closing-edge
  convention.

Gate: all transform tests pass through a targeted test file before plots are
built. Do not run the full suite without explicit user authorization.

## 2. Create The Reproducible Notebook Skeleton

- [x] Create `notebooks/nb explainers/ia-v5-boundary-explorer.ipynb` using the
  repository Python 3.12 kernel metadata.
- [x] Follow the cell sequence in `README.md`: definitions, computations,
  exact tables, plots, then bounded conclusions.
- [x] Start with an editable parameter cell and deterministic manuscript
  example; do not require a Bokeh server or hidden callback state for the
  first version.
- [x] Add an always-visible scope/status line containing row, coprimality,
  root, legality, and which conditional panels are active.
- [x] State once near the top that v5 is the notebook's sole mathematical
  context and that noncoprime and larger-IA constructions are excluded.
- [x] Keep symbolic polynomial formatting in display utilities rather than in
  the mathematical transform layer.

Gate: restart-and-run-all succeeds before interactivity is expanded.

## 3. Build The Linked Coordinate Stack

- [x] Plot the physical word with bit index, odd-step labels, and canonical
  cut.
- [ ] Plot the zero-gap word and temporal bridge on the shared odd-step clock.
- [x] Show the residue permutation as a compact mapping table or chord view;
  prefer the table if the chord view obscures labels beyond small $u$.
- [x] Plot the residue-ordered bridge $H$ and dyadic profile $d$ with common
  residue ranks.
- [x] Plot dense-profile and sparse-boundary coefficients with exact exponent
  labels.
- [ ] Plot the temporal source pullback $q_t$, occupied sources, complementary
  boundary gaps, and the v5 recurrence coupling $q_t$ to $c_t$.
- [x] Link selections across plots with one shared source-index crosswalk.
- [x] Match the established dark cycle style and use colorblind-safe markers,
  dashes, direct labels, and external legends.

Gate: selecting a coordinate identifies its physical, temporal, residue, and
polynomial representatives without an ambiguous index conversion.

## 4. Add The Geometric Restriction Layer

- [ ] Display bridge legality inequalities and exact failure sites.
- [x] Display $M$, $K(L)$, boundary support, $\lVert Q_L\rVert_1$, and the
  exact v5 identities relating them.
- [x] Display the proved height and boundary-mass bounds with hypotheses.
- [x] Display the finite plateau inequality as a necessary-condition test,
  including its constituent terms rather than a bare Boolean.
- [ ] Add the inverse-step increment and gap-block views only if their exact
  statements are approved as part of the v5 manuscript companion scope.
- [ ] Add the $K(L)=3$ interval normal form only after its proof statement and
  indexing conventions are accepted for v5.
- [x] Separate proved v5 restrictions from approved but not-yet-promoted v5
  structural additions visually and textually; do not introduce external IA
  claims as comparison material.

Gate: no panel describes a legal bridge as a cycle candidate without also
stating the additional integral-realizability condition.

## 5. Add Perturbation Comparisons

- [ ] Provide mechanical, legal singleton, height-one interval, and one
  higher-height preset on a common row.
- [ ] Show word edits, zero transfers, bridge differences, reordered profile
  changes, and boundary coefficient changes in aligned views.
- [ ] Permit comparison with the mechanical baseline while keeping canonical
  rerooting explicit.
- [ ] Add a compact exact table for the full height-one interval family on a
  selected small row; this is a local illustration, not a row census.
- [ ] Make clear which singleton exclusions are proved in v5 and which
  interval exclusions remain open.

Gate: comparisons remain coordinate-covariant when the perturbed word has a
different canonical cut.

## 6. Verification And Handoff

- [x] Run the walking-skeleton notebook from a clean kernel on its manuscript
  example.
- [x] Run only the focused tests for new or modified transform/plot modules.
- [ ] Check all Bokeh hover fields, linked selections, labels, and narrow
  notebook layouts.
- [x] Verify representative coefficient vectors independently from the
  displayed polynomial strings.
- [x] Verify that every visible mathematical symbol follows v5 notation.
- [x] Add the endnote-only notation table and verify that no current IA symbol
  appears earlier as an alternative label.
- [x] Add concise navigation links from this folder to the notebook and back.
- [ ] If fixed research figures are exported, add the required standalone
  `tools/generate_*.py` companion and print every saved path.
- [ ] Record remaining mathematical ambiguities here rather than embedding
  unresolved claims in notebook conclusions.

## Explicitly Out Of Scope

- noncoprime rows and every multi-sheet construction;
- exhaustive word enumeration or high-row sampling;
- carrier fibers, endpoint-image structures, carry/lift programs, and other
  concepts imported from the larger IA stack;
- canonical IA notation except for the final compact difference table;
- statistical plateau atlases and cross-workspace compute returns;
- a theorem comparing residue-order plateaux with ordinary temporal run count
  unless it is first adopted into v5;
- uniform exclusion of all height-one interval bridges;
- manuscript edits or release-version changes.
