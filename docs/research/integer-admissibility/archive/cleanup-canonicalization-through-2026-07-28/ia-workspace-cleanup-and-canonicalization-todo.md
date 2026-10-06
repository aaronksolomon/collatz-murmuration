# IA Workspace Cleanup And Canonicalization Completion TODO

Added 2026-07-27.

Status: completed and archived; Phases A--G closed 2026-07-28

Archive note: moved from the IA root during Phase G. The checks below record
the final frozen verification boundary.

## 1. Purpose

Complete the interrupted IA canonicalization and then reduce the active
workspace to a small, truthful navigation surface. The completed
canonicalization must retain not only presently used positive theorems, but
also exact negative results, counterexamples, and closed mechanisms that
materially constrain current research.

The governing current state is:

- [`IA Directions 05`](../../directions/ia-directions-05.md);
- [`State Packet 06`](../../state-packets/ia-state-packet-06.md) and its
  [`provenance companion`](../../state-packets/ia-state-provenance-06.md);
- the [`results-file standard`](../../../results-file-standard.md); and
- the existing canonical
  [`results`](../../ia-canonical-results.md),
  [`provenance`](../../ia-canonical-results-provenance.md),
  [`symbol glossary`](../../ia-canonical-symbol-glossary.md).

This is a documentation, classification, and canonical-integration project.
It is not a new strategy reconciliation, a proof claim, or authority to
rewrite append-only ledgers. Direction 05 remains fixed unless a later
user-requested reconciliation changes it.

No file move or deletion is authorized by this TODO. Archive and deletion
actions require the inventory, link, provenance, and approval gates below.

## 2. Survey Findings

### 2.1 Phase A finding: canonicalization stopped between family drafting and integration

At the Phase A baseline, the canonical surfaces disagreed:

| Surface | Current state | Consequence |
|---|---|---|
| [`ia-canonical-results.md`](../../ia-canonical-results.md) | Contains only `IA-R1`--`IA-R6`, while presenting itself as a proved canonical results file. | It is not the complete numbered spine now assumed by current IA documents. |
| [`family-drafts/`](../../canonical-results-consolidation/family-drafts/) | Contains comparison-audited `IA-R1`--`IA-R9` family drafts. | `IA-R7`--`IA-R9` remain outside the theorem-facing canonical file. |
| [`IA Directions 05`](../../directions/ia-directions-05.md) and [`State Packet 06`](../../state-packets/ia-state-packet-06.md) | Treat `IA-R1`--`IA-R9` as the canonical consolidation. | Current handoff and strategy documents are ahead of the canonical theorem file and theory index. |
| [`ia-canonical-symbol-glossary.md`](../../ia-canonical-symbol-glossary.md) | Covers the 62 results classified as live and explicitly excludes all 47 `IAH` results. | Direction-shaping historical and negative families have no canonical symbol treatment. |
| [`iah-family-register.md`](../../canonical-results-consolidation/iah-family-register.md) | Routes seven complete families out of canonical symbols, numbering, and the live dependency graph. | “Historical” was used as a binary exclusion category rather than as provenance metadata independent of mathematical value. |
| [`ia-canonical-results-consolidation-todo.md`](../../archive/phase-e/completed-process/ia-canonical-results-consolidation-todo.md) | Still has 55 unchecked items, including integration and final-status work, and contains IA-04-era gates. | It is both unfinished and stale as an active execution plan. |

Phase B resolved this mismatch by deterministically integrating all nine
comparison-audited families, synchronizing the theorem index, provenance and
glossary, and retiring the IA-04-era gates. The table is retained as the
Phase A diagnosis rather than a statement of current repository state.

### 2.2 Negative and closed results have become current mathematical context

Packet 06 found that older results materially affect route selection. It
retains full statements of:

- `CBR-R1`, the explicit counterfamily to two universal all-legal loss
  bounds;
- `CBR-C2`, the finite counterexample certificate to the proposed universal
  strict span--pin inequality;
- `CRF-R23`, the exact linear precision cost of the direct backward
  recurrence;
- `CRF-R30`, the no-coverage theorem for the standard-pair favorable-node
  route; and
- `SP-R13`, the exact one-residue selector-alignment interface.

It also retains the roles of all seven `IAH` families and an exact negative
disposition for floor-only closure, the first uniform two-Knight Mahler-size
continuation, coarse motif selection, low-radius interval hulls, cap nesting
without the full-zero premise, and freely mixed adjacent-minimum
monotonicity.

These are not merely chronological curiosities. They prevent invalid theorem
targets, delimit the hypotheses of surviving routes, or preserve exact
interfaces that Direction 05 may reuse. The results-file standard explicitly
allows and requires status-explicit `Falsified` results when they materially
clarify the surviving problem.

### 2.3 The old live/historical split is too coarse

Canonical admission should no longer use one binary live/historical flag.
The completion pass needs at least these independent axes:

| Axis | Values |
|---|---|
| Mathematical status | Proved, imported proved, computer-assisted proved, proved conditional, falsified, empirical, conjectural |
| Current role | Core dependency, reusable interface, negative boundary, closed mechanism, diagnostic only, provenance only |
| Canonical treatment | Full canonical statement, canonical companion, source-linked summary, empirical companion, archive only |
| Formalism relation | Exact RT/RE realization, corollary, retained source-form companion, or no lossless RT/RE translation |

A result can be historical in origin and still require a canonical statement,
canonical symbols, and a stable importable label.

### 2.4 The workspace has several different kinds of clutter

The survey found four distinct cleanup classes. They must not be handled by
one broad move.

| Class | Examples | Proposed treatment |
|---|---|---|
| Current governing surfaces | Direction 05 and its pointer, Packet 06 and provenance, canonical results/provenance/glossary, theory result index | Keep at stable paths and make mutually consistent. Retire the separate canonical-conjectures registry after migrating its exact content into Direction 05. |
| Permanent source theorem library | CRF, CBR, RE, RT, RBN, WU, SP, ABC, WFE, PLC, and CTF results/proof files used by the crosswalk | Keep addressable; label each workspace as active, retained source, or frozen source. Do not move until canonical provenance and inbound links are stable. |
| Completed process provenance | 29 disposition-wave pairs, ten attachment audits, pilot artifacts, completed symbol reviews, completed Packet 06 audits, superseded plans and TODOs | Archive after extracting all authoritative maps and repairing links. |
| Disposable generated or duplicate material | ignored `.DS_Store`, `__pycache__`, reproducible ignored PDFs, and any exact duplicate draft proven to have no unique content or inbound reference | Remove only after explicit approval and a reproducibility or uniqueness check. |

### 2.5 Several files advertise stale active status

The following require explicit disposition:

- [`terminology-cleanup.md`](../../archive/phase-e/completed-process/terminology-cleanup.md) still calls itself the
  active symbol baseline, predates the canonical glossary, and includes
  symbol decisions that conflict with the later canonical consolidation.
- [`result-namespace-normalization-todo.md`](../../archive/phase-f/completed-process/result-namespace-normalization-todo.md)
  has two deferred decisions but remains on the main IA navigation surface.
- [`wall-unification-todo.md`](../../wall-unification/archive/wall-unification-todo.md)
  has 24 unchecked items from an older program stage.
- [`resonant-transfer-compute-todo.md`](../../resonant-transfer/archive/resonant-transfer-compute-todo.md)
  has 32 unchecked items and still describes itself against IA-04.
- completed audit TODOs remain beside live results, including the CTF audit,
  Packet 06 repair/context audits, and most of the canonical symbol review.
- both manuscript workspaces remain visible. V2 explicitly depends on the V1
  proof-development sources, so V1 is a frozen source snapshot rather than a
  deletion candidate.
- several module READMEs say “active” even when Direction 05 treats the
  module as retained, frozen, diagnostic, or a source library rather than an
  active research front.

### 2.6 Some old-looking material must remain easy to find

The following are not cleanup mistakes:

- sequential direction epochs `ia-directions-01.md` through
  `ia-directions-04.md` remain frozen under `directions/` by repository
  policy;
- append-only work ledgers preserve discovery and theory-agent provenance;
- source result and proof files remain the foundation beneath the
  consolidation layer;
- the V1 manuscript remains a proof-development source for V2; and
- exact empirical-result files remain separate from theorem results.

Cleanup may improve their status labels and navigation, but must not rewrite
their historical content or silently break canonical provenance.

## 3. Target Workspace Shape

The cleaned IA workspace should expose five roles clearly:

1. **Current state:** Direction 05, its debt table, Packet 06, and the active
   CTF/RT work ledgers.
2. **Canonical mathematics:** complete canonical results, negative/closed
   results, provenance, symbols, and repository theorem index. Active open
   claims belong to the current directions epoch rather than a separate
   canonical-conjectures registry.
3. **Source theorem library:** stable result/proof files grouped by module,
   with each README labeled active, retained, or frozen.
4. **Empirical evidence:** reviewed empirical-results files and their
   indexes, separated from theorem dependencies.
5. **Archive:** superseded plans, completed audit machinery, abandoned
   packet drafts, closed work generations, and process provenance that a
   future audit might still need.

The main IA README should not require a new reader to distinguish dozens of
historical process files before finding those five roles.

## 4. Canonical Family Reassessment

Every result in the seven current `IAH` families must be reconsidered without
presuming that its earlier historical disposition is final.

Phase C completed this reassessment in
[`canonical-historical-classification.md`](../../canonical-results-consolidation/canonical-historical-classification.md).
The table below is retained as the audit rationale and as the input boundary
for the completed Phase D
[`symbol and RT/RE translation audit`](../../canonical-results-consolidation/canonical-historical-symbol-translation.md).

| Family | Why it now merits review | Required RT/RE and symbol question |
|---|---|---|
| Mixed-radix rho cylinders and Christoffel residuals | Contains exact transport, precision-cost, no-coverage, carry, and forced-completion boundaries used to understand why earlier closure routes fail. | Determine which statements are exact transfer/lifted-cylinder realizations and which depend irreducibly on ordered Christoffel grammar. |
| Sturmian determinant geometry | Preserves exact local comparison and determinant structure that may constrain legal first-return arcs. | Test expression through canonical boundary/transfer determinants without erasing mechanical-word or intercept hypotheses. |
| Centered damage and reset geometry | Gives exact local response identities and contact-triggered reset behavior. | Test translation to Green response or transfer perturbation language while retaining the forced-contact premise. |
| Run-skeleton and endpoint-clearance geometry | Preserves reduced comparison states and endpoint tests relevant to local circuit rankings. | Test relation to RT interval hulls and positive-circuit potentials; record any lost global routing information. |
| Selector and terminal arithmetic | Contains the exact `SP-R13` interval/residue interface and finite terminal certificates. | Define canonical interval, modulus, residue, and carry symbols only where an exact current connector exists. |
| Universal-loss counterfamily | Directly rules out two tempting all-legal coercive inequalities. | Canonicalize as a negative result in current bridge/loss symbols; no forced RT/RE restatement is needed if it adds no clarity. |
| Span--pin counterexample certificate | Directly rules out a proposed universal strict span--pin target on an exact deterministic population. | Canonicalize its finite population, arithmetic method, and boundary; distinguish it from admissible-only statements. |

The thirteen source-level entries are now included directly in the readable
and machine-readable
[`canonical historical classification`](../../canonical-results-consolidation/canonical-historical-classification.md).
Generalized-map results, workflow handoffs, strictly subsumed lemmas, and
finite regression panels retain their explicit result-by-result dispositions.

## 5. Execution Plan

### Phase A — Freeze the cleanup inventory

- [x] Added 2026-07-27 — Record the starting commit, dirty-worktree paths,
  and which changes predate this cleanup so no user work is overwritten.
- [x] Added 2026-07-27 — Create one machine-readable IA artifact inventory
  with path, document type, current status, owner module, source/canonical
  role, inbound-link count, unique-content flag, proposed disposition,
  approval requirement, and rationale.
- [x] Added 2026-07-27 — Create a result-level delta inventory joining the
  311-result crosswalk, the 62-result numbered live set, the 47-result `IAH`
  set, the thirteen source-level historical entries, `IA-R7`--`IA-R9`, and
  post-baseline CTF results.
- [x] Added 2026-07-27 — Verify that every canonical or historical result
  has exactly one current source statement and one disposition before any
  archive move.
- [x] Added 2026-07-27 — Establish disposition definitions for `keep-live`,
  `keep-source`, `archive`, and `remove`; forbid `remove` when a file has
  unique mathematics, provenance, an unresolved inbound link, or generated-
  artifact ambiguity.
- [x] Added 2026-07-27 — Produce a proposed move/delete manifest for user
  review. Do not execute it in the inventory phase.

### Phase B — Finish the already-numbered canonical spine

- [x] Added 2026-07-27 — Recompare the nine family drafts against their
  unchanged source results and the canonical glossary at the current
  worktree state.
- [x] Added 2026-07-27 — Integrate `IA-R7`, `IA-R8`, and `IA-R9` into
  [`ia-canonical-results.md`](../../ia-canonical-results.md), preserving exact
  statuses, hypotheses, proof pointers, finite domains, and boundaries.
- [x] Added 2026-07-27 — Reconcile the integrated `IA-R1`--`IA-R6` prose
  against the comparison-audited family drafts rather than assuming the
  older monolith is current.
- [x] Added 2026-07-27 — Replace the canonical results header with an exact
  completeness statement only after all nine families and every proof
  pointer validate.
- [x] Added 2026-07-27 — Synchronize canonical provenance, conjectures,
  glossary coverage, the generated crosswalk, and the theory result index
  with the integrated nine-family spine.
- [x] Added 2026-07-27 — Resolve the current contradiction in which
  Direction 05 and Packet 06 cite `IA-R1`--`IA-R9` while the theorem-facing
  file and theorem index expose only `IA-R1`--`IA-R6`.
- [x] Added 2026-07-27 — Retire the obsolete IA-04-era execution gates in
  the old consolidation TODO after every still-valid unchecked item is moved
  here or explicitly closed.

### Phase C — Canonicalize negative, closed, and reusable historical results

- [x] Added 2026-07-27 — Replace the binary live/historical admission rule
  with the multi-axis status/role/treatment/formalism classification in
  Section 2.3.
- [x] Added 2026-07-27 — Reaudit all 47 `IAH` results and thirteen
  source-level historical entries under the current Direction 05 admission
  test, without treating lack of a current theorem dependency as automatic
  exclusion.
- [x] Added 2026-07-27 — First canonicalize the full statements and exact
  boundaries of `CBR-R1`, `CBR-C2`, `CRF-R23`, `CRF-R30`, and `SP-R13`,
  unless the audit proves a complete canonical equivalent already exists.
- [x] Added 2026-07-27 — Classify each remaining historical family as a
  canonical theorem family, canonical negative/closed family, canonical
  companion register, source-linked role summary, or archive-only
  provenance.
- [x] Added 2026-07-27 — Give every admitted negative or closed result an
  importable stable code and repository-standard status. Decide the
  namespace only after checking compatibility with existing `IA-R*`,
  source-family, and legacy aliases.
- [x] Added 2026-07-27 — Keep empirical failures in empirical-results files
  unless they are exact finite certificates satisfying the
  computer-assisted-result standard.
- [x] Added 2026-07-27 — State the weakest implication actually refuted by
  every negative result; preserve admissible-only, same-bridge, row-domain,
  coprime, positivity, and finite-population boundaries.
- [x] Added 2026-07-27 — Update the
  [`canonical historical classification`](../../canonical-results-consolidation/canonical-historical-classification.md)
  so “historical” records provenance rather than automatically excluding a
  result from canonical symbols or theorem-facing use.
- [x] Added 2026-07-27 — Ensure canonical negative/closed results contain no
  strategy recommendation. Their present strategic significance belongs in
  Direction 05 or a later reconciliation, not in the results statement.

### Phase D — Extend the symbol map and test RT/RE absorption

- [x] Added 2026-07-27 — Build a lexical and typed symbol inventory for
  every historical family admitted in Phase C, including roots, cyclic
  orders, interval orientation, coefficient rings, positivity, legality,
  endpoint conventions, and finite-population fields.
- [x] Added 2026-07-27 — For each admitted statement, record one RT/RE
  outcome: exact equivalent realization, proved corollary, retained
  source-form companion, or no lossless translation.
- [x] Added 2026-07-27 — Require an explicit translation proof for every
  claimed RT/RE equivalence. Shared vocabulary or similar formulas are not
  enough.
- [x] Added 2026-07-27 — Record what RT/RE projection forgets when a source
  result depends on mechanical intercept, canonical root, ordered grammar,
  positivity, local contact, endpoint order, or bridge realizability.
- [x] Added 2026-07-27 — Extend the canonical glossary to every newly
  admitted persistent object, while leaving theorem-local and genuinely
  source-local symbols local.
- [x] Added 2026-07-27 — Reconcile
  [`terminology-cleanup.md`](../../archive/phase-e/completed-process/terminology-cleanup.md) against the completed
  glossary; close it as a Phase E archive candidate after migrating still-valid
  unresolved items and documenting superseded decisions. No Phase D move is
  authorized by this TODO's no-move gate.
- [x] Added 2026-07-27 — Do not force the two counterexample families into
  RT/RE notation when current canonical bridge/loss or pin/circuit notation
  is more exact and readable.

### Phase E — Classify and clean workspace artifacts

- [x] Added 2026-07-28 — Retire
  `ia-canonical-conjectures.md` as a current
  authority. Move the exact statements and dispositions of `IA-CJ1`--`IA-CJ7`
  into a dedicated Direction 05 section: map live claims to their governing
  `IA-05/D*` debts and retain discarded, demoted, or superseded claims with
  the exact rationale that prevents their reuse.
- [x] Added 2026-07-28 — In that Direction 05 migration, explicitly reconcile
  `IA-CJ4` with `IA-05/D4`, `IA-CJ5` with `IA-05/D5`, `IA-CJ6` with
  `IA-05/D2`, and `IA-CJ7` with `IA-05/D1`. Classify `IA-CJ1`--`IA-CJ3`
  individually as live, demoted, or discarded under the current cap-tower,
  interval-transfer, peel-debt, and candidate-universe program, preserving
  their hypotheses and failure rationale.
- [x] Added 2026-07-28 — Replace current README, provenance, family guidance,
  generated-crosswalk, and navigation references to `IA-CJ*` with Direction
  05 debt/disposition anchors. Historical disposition CSVs and append-only
  ledgers may retain legacy `IA-CJ*` tokens as provenance, but must not point
  to a missing current registry.
- [x] Added 2026-07-28 — After the Direction 05 migration and link audit,
  remove `ia-canonical-conjectures.md` rather than create a separate archive
  copy. Git history, the Direction 05 disposition section, and frozen process
  provenance together preserve the legacy statements. Do not remove the file
  before every unique statement and inbound link has a verified successor.
- [x] Added 2026-07-27 — Preserve stable paths for governing documents and
  every source result/proof file still used by canonical provenance.
- [x] Added 2026-07-27 — In `state-packets/`, keep Packet 06 and provenance
  06 primary; propose an archive location for Packets 02--04 and their
  provenance, the abandoned Packet 05 pair, the predecessor result packet,
  and the completed Packet 06 repair/context/compactness/survey records.
- [x] Added 2026-07-27 — In
  `canonical-results-consolidation/`, separate durable authorities
  (crosswalk, final topology, numbering, symbol coverage, and final family
  proofs) from process provenance (pilot, waves, bands, review TODOs, and
  append-only construction ledgers); archive process provenance only after
  the final canonical bundle validates.
- [x] Added 2026-07-27 — Keep canonical family drafts until the integrated
  theorem file has a proof-equivalent comparison checksum or other explicit
  verification; then decide whether to archive or remove each draft.
- [x] Added 2026-07-27 — Mark SP, ABC, WU, RBN, PLC, WFE, CBR, CRF, and RE
  workspaces accurately as active, retained source, or frozen source.
  Preserve their result files even when their old work plans are archived.
- [x] Added 2026-07-27 — For the AB obstruction workspace, keep the canonical
  narrow proof and source results; archive or remove V1/formal-draft
  duplicates only after a line-level unique-content and inbound-reference
  audit.
- [x] Added 2026-07-27 — Keep the V1 manuscript as a frozen proof-
  development source for V2. Reduce primary navigation clutter by labeling
  its status, not by moving it while V2 links to it.
- [x] Added 2026-07-27 — Move completed or superseded local TODOs and compute
  plans to module-local archives after transferring every current item to
  Direction 05, this TODO, or the correct active work ledger.
- [x] Added 2026-07-27 — Review ignored `.DS_Store`, `__pycache__`, and
  reproducible PDFs separately from tracked research artifacts. Request
  explicit approval before removing any generated-looking file.
- [x] Added 2026-07-27 — Prefer removal to archival duplication only for a
  file proven to have no unique content, no live inbound reference, no
  required provenance role, and an adequate history or reproducible source.

### Phase F — Rebuild navigation and status surfaces

- [x] Added 2026-07-27 — Rewrite the main IA README around the five roles in
  Section 3, with one clear path to current state and one to canonical
  mathematics.
- [x] Added 2026-07-27 — Keep the stable direction and debt-pointer paths,
  but remove stale descriptions of superseded priorities from current
  navigation.
- [x] Added 2026-07-27 — Give every non-archived workspace README one
  explicit role and one governing current link.
- [x] Added 2026-07-27 — Close and archive
  [`result-namespace-normalization-todo.md`](../../archive/phase-f/completed-process/result-namespace-normalization-todo.md)
  after deciding whether its two deferred namespace questions remain useful
  under the completed canonical family map.
- [x] Added 2026-07-27 — Add concise archive READMEs describing immutable
  contents, successor paths, and whether old links are intentionally
  preserved.
- [x] Added 2026-07-27 — Do not add a root `TODO.md` pointer: the local
  initiative is complete enough to archive after Phase G, so a new active
  root-level maintenance item would be misleading.

### Phase G — Verification and completion gates

- [x] Added 2026-07-27 — Run a Markdown link audit before and after every
  move; distinguish broken current links from intentionally external,
  archived, ignored, or `working_data/` references.
- [x] Added 2026-07-27 — Validate canonical result labels, equation tags,
  forward/reverse provenance, source statuses, and theory-index coverage.
- [x] Added 2026-07-27 — Validate that every canonical persistent symbol has
  one definition and that coordinate order, rooting, sign, and type agree
  across the canonical results, glossary, and Packet 06.
- [x] Added 2026-07-27 — Run only the focused canonical numbering,
  provenance, topology, symbol-glossary, and cleanliness tests affected by
  the changes; do not run the full suite without explicit user instruction.
- [x] Added 2026-07-27 — Run `git diff --check` and review the final move
  manifest for accidental edits to append-only ledgers, frozen direction
  epochs, snapshots, or unrelated dirty-worktree files.
- [x] Added 2026-07-27 — Confirm that the active IA surface has one direction
  epoch, one current packet, one complete canonical bundle, one current
  symbol map, and no obsolete file still labeled active.
- [x] Added 2026-07-27 — Confirm that every direction-shaping negative or
  closed result is discoverable from the canonical bundle without requiring
  reconstruction from Packet 06.
- [x] Added 2026-07-27 — Present the final archive and deletion manifest for
  user approval before any destructive cleanup.

## 6. Completion Definition

This initiative is complete only when:

1. `IA-R1`--`IA-R9` and every later admitted canonical family are present in
   the theorem-facing canonical results surface with exact proofs and
   provenance;
2. important negative, falsified, computer-assisted counterexample, and
   closed-mechanism results are canonicalized at their weakest exact scope;
3. every admitted historical family has a checked canonical-symbol and RT/RE
   disposition;
4. every source result has one discoverable current disposition;
5. current READMEs and status lines distinguish active work from retained
   theorem sources and frozen provenance;
6. archived files have successor links and no required current link is
   broken;
7. no unique mathematical or provenance content has been removed; and
8. all deletion decisions have received explicit user approval.

## 7. Final Outcome

The active IA root now contains only the README, stable direction and debt
pointers, and the four-file canonical mathematics bundle. The historical
source-level register is generated inside the consolidation workspace, the
namespace TODO is archived with explicit closure decisions, and the
cross-program integer-supply survey is frozen in the research-level
integer-supply archive.

The cleanup inventory workspace and its one-shot generator/test were removed
after their final tracked state was preserved in Git history. The Phase E
disposition and this completed execution record remain in the dated cleanup
archive.

The affected-document link audit found no broken links. A broader current IA
audit identified only pre-existing equation-text false positives, unavailable
historical `working_data` links, and legacy AB proof-sequence links outside
this cleanup. The focused Phase G canonicalization suite passed 46 tests.
