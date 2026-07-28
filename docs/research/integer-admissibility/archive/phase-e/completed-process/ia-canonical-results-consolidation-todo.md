# IA Canonical Results Consolidation TODO

Current-successor note, 2026-07-28: this completed construction tracker uses
`ia-canonical-conjectures.md` as a historical path. The exact `IA-CJ1`--`IA-CJ7`
statements and current dispositions now live in
[`directions/ia-directions-05.md`](./directions/ia-directions-05.md#8-active-and-discarded-conjecture-dispositions).
The historical references below are not current routing instructions.

Date: 2026-07-27
Status: completed live-spine consolidation process; nine-family integration
validated; remaining historical canonicalization and workspace cleanup moved
to `ia-workspace-cleanup-and-canonicalization-todo.md`

Completion note added 2026-07-27: Sections 10.3--10.5 are retained as
historical IA-04-era proposals, not current execution gates. Their still-useful
exception-class, translation-loss, and falsification-boundary concerns are
carried by Phases C--D and G of
[`ia-workspace-cleanup-and-canonicalization-todo.md`](./ia-workspace-cleanup-and-canonicalization-todo.md).
Current Direction 05 research may proceed in parallel with that cleanup.

## 1. Decision And Intended Artifact

Create a new theorem-facing file at
`docs/research/integer-admissibility/ia-canonical-results.md`.  Its purpose is
to express the current valuable Integer Admissibility results in the
resonant-transfer formalism, compress equivalent realizations into general
theorems with named corollaries, and expose the smallest exact open boundary.

Maintain conjectures and other unproved positive claims separately in
`docs/research/integer-admissibility/ia-canonical-conjectures.md`. The
canonical results file may contain only theoretically proved, imported
proved, or exact computer-assisted proved claims. A proved conditional
implication may appear with its premise displayed, but the unproved premise
may not be asserted there. Results may state the exact negative boundary of
what they do not prove and may link to a conjecture as an external debt; the
conjectural claim itself belongs only in the conjectures registry and is
never available as a theorem dependency.

The new file is a **consolidation layer on top of the existing canonical
results files**.  Those files remain in place as the complete theorem
foundation, retain their current labels and authority for their original
statements, and continue to provide detailed derivations and workspace-local
context.  Consolidation changes neither their contents nor their status.

This is a good consolidation point because RE-R1--RE-R6 and RT-R1--RT-R15 now
supply a common integral transfer language for obstruction, carry, Green,
boundary, repayment, noncoprime sheets, pin descent, interval transfer,
lifted-cylinder seams, legal carry quantization, finite seam dynamics, and
top-layer peel. The completed disposition survey shows that several older
results use coprimality, legality, positivity, least period, or low-height
hypotheses that are not properties of the abstract transfer circuit. Those
hypotheses must survive final clustering and translation visibly. Mechanical
assembly may now proceed from the reconciled theoretical map.

The proposed file is not:

- a replacement for the append-only work ledgers;
- a chronological state packet or strategy document;
- a duplicate of the repository-wide theory-result index;
- a manuscript selection, although the existing manuscript result nucleus
  should become a dependency-closed subset of it; or
- authority to modify IA-04 or adopt a new research direction.

The source result files remain canonical provenance and continue to govern
their original labels after the consolidation is promoted.  A new `IA-R*`
statement governs only the consolidated statement it actually proves.

## 2. Governing Standard And Compression Rule

The target must follow
[`results-file-standard.md`](../results-file-standard.md): every retained
claim needs a stable label, exact status, complete hypotheses, a checkable
derivation, and a precise scope boundary.

Every verified result retained for live mathematical use must receive a
stable `IA-R*` code unless its complete statement is proved equivalent to or
a corollary of another canonical IA result. A partial absorption does not
remove the need for an IA code for the surviving independent statement.
Results deliberately classified as historical or diagnostic only retain
their source codes in `ia-historical-result-reference.md` and do not appear
as live canonical theorem dependencies.

Final canonical numbering is assigned only after the complete theoretical
disposition map exists. The map first records semantic family affinity and
theorem dependencies without reserving numbers. At finalization:

- bare `IA-Rk` names one cohesive theorem family namespace;
- `IA-Rk.0` names that family's core, foundational first, or standalone
  result;
- `IA-Rk.x` for $x>0$ names another independently citable verified result
  within that family; and
- the top-level families and their children are ordered from foundations and
  basic translations toward dependent geometry, arithmetic, and exclusions.

Number proximity alone never supplies a dependency or an absorption claim.
Existing IA-R1--IA-R6 remain stable while the survey tests their final family
boundaries. No IA-R7 or later code was reserved before the flat map was
completed and topologically clustered.

The current `IA-Rk.x` display tags are citable result components, not a
separate equation-only namespace. They label equalities, inequalities,
recurrences, congruences, and other displayed parts of the proved master
results. Preserve those labels and append newly promoted decimal results
after each family's highest occupied integer suffix. Before admitting the new
codes, mechanically verify every existing tag and reference and freeze the
occupied ranges.

Promotion history, source-to-canonical relations, and disposition rationale
belong in the generated
`canonical-results-consolidation/canonical-provenance-crosswalk.md`, not in
the canonical results file. The canonical file may retain exact theorem
dependencies needed for a standalone proof, but not companion registers,
promotion narratives, or source-map tables.

The consolidation runs in two passes. Pass 1 completes the verified
theoretical canonical set, including exact computer-assisted proofs on their
fully declared finite domains. Pass 2 begins only after the theoretical file
and provenance crosswalk are complete; it reviews empirical-results files
into a separate canonical empirical artifact. Finite observations, sampled
patterns, and exploratory panels never enter the theoretical canonical file
or a theorem dependency chain.

Canonical admission is restricted to statuses `Proved`, `Imported proved`,
and `Computer-assisted proved`, including proved implications whose
conditions are explicit. If a source heading combines a proved identity with
a conjectural consequence, split the disposition: admit only the proved
identity and register the conjectural consequence under a non-result
`IA-CJ*` label. No `IA-CJ*` label may appear in the theory-result index or in
a proof dependency chain.

For every existing result label, record exactly one disposition:

1. **Imported unchanged:** useful in the canonical dependency graph but not
   naturally generalized by the new formalism.
2. **Equivalent realization:** proved equivalent to a new master statement
   by an explicit coordinate or gauge map.
3. **Corollary:** follows from a new master theorem with all original
   hypotheses displayed.
4. **Retained separate:** mathematically valuable, but compression would hide
   a distinct hypothesis, representative property, or proof mechanism.
5. **Historical or diagnostic only:** valid but absent from the live theorem
   spine; preserved in its source file and index.
6. **Negative boundary:** retained compactly because it prevents reuse of a
   falsified implication or search architecture.
7. **Conjectural only:** contains no independently retained proved statement;
   route its exact open claim to `ia-canonical-conjectures.md` and exclude it
   from theorem dependencies and the historical verified-result register.

No source result may be called *subsumed* merely because its formulas can be
written in sheet or transfer notation.  Subsumption requires a proof that the
new result implies the complete old statement.  A strengthening or changed
semantic claim receives a new `IA-R*` label rather than an alias.  Original
workspace labels remain in the source map and as theorem-level provenance.

The reciprocal minimality check is also required. Before assigning a new
`IA-R*` label, test whether the proposed statement is already a complete
corollary of the admitted canonical spine, possibly after proving one natural
connecting lemma in the owning source series. A new canonical label is
justified only by a distinct verified semantic statement or by genuine
compression of several results; notation changes, reordered proof steps, and
consolidation-only glue do not justify another result.

When a full source result needs an additional reusable lemma for recovery,
add that lemma at the mathematically appropriate point in the owning result
series, normally as a decimal subresult such as `RT-R7.x`. The crosswalk must
then cite the source result directly; do not create consolidation-only bridge
theorems merely to connect two established result series.

Canonical retention does not require a direct RT corollary. A valuable source
result whose hypotheses, representative semantics, or proof mechanism are not
carried by RT remains in the canonical list as an explicit retained companion
result. The consolidation must make that status visible rather than either
omitting the result or weakening it to fit the RT formalism.

The consolidation must carry a bidirectional cross-link table.  A reader
starting from an old workspace result must be able to find its canonical IA
disposition, while a reader starting from an `IA-R*` theorem must be able to
recover every source result and proof surface used to establish it.

Use at least these fields in the audit and final source map:

| Field | Required content |
|---|---|
| Source result | Globally namespaced original label. |
| Source path | Direct link to the governing results or proof file. |
| Exact source status | Repository-standard theorem status copied from the source. |
| Source scope | Row domain and all coprime, legal, admissible, least-period, height, or finite-domain hypotheses. |
| Canonical disposition | Imported unchanged, equivalent realization, corollary, retained separate, historical/diagnostic, or negative boundary. |
| Semantic family | Unnumbered cohesive family, standalone-result candidate, or historical-reference route. |
| Dependencies | Stable source or admitted canonical results needed by the complete statement. |
| Canonical target | Accepted `IA-R*` theorem/subresult only after final numbering, otherwise an unnumbered semantic-family token or an explicit reason no target exists. |
| Relation proof | Section, equation, or audit note proving equivalence or implication; never merely “same formalism.” |
| Dependency role | Foundation, translation, representative refinement, exclusion corollary, negative boundary, or unused in the pilot. |
| Notes | Normalization, unit, reversal, root, order, or status caveats. |

The final canonical file may present a compact version, but the complete
crosswalk must remain available as a durable handoff artifact.

## 3. Scope Criterion: What Counts As Currently Valuable

Retain a result when at least one of the following holds:

- it lies in the dependency graph of a live exclusion theorem or current IA
  debt;
- it defines a canonical coordinate or an exact equivalence needed to move
  among transfer, Green, Knight, carry, boundary, and sheet views;
- it supplies a reusable legality, positivity, least-period, or finite-state
  restriction not present in the abstract algebra;
- it excludes an infinite or exactly declared finite candidate family; or
- it is a negative theorem or counterexample that materially constrains the
  surviving proof architecture.

Routine empirical observations, superseded intermediate lemmas, proof-search
recommendations, and finite panels without theorem status stay outside.  An
exact computer-assisted theorem may enter only with its complete finite
domain, checker, artifacts, and reproducibility boundary.

## 4. Proposed Canonical Theorem Spine

The following is a candidate partition, not a claim that the listed sources
are already mutually absorbed.

| Canonical family | Candidate source results | Intended compression |
|---|---|---|
| Fixed-row obstruction and transfer | RE-R1--RE-R6; RT-R1--RT-R2 and RT-R5; selected WU-R3--WU-R7 | One master cyclic-transfer theorem, followed by explicit obstruction, carry, Knight, and weighted-Green realizations. |
| Legal bridge, boundary, and Green geometry | CRF-R6, CRF-R8, CRF-R35, CRF-R47--CRF-R50; CBR-R2--CBR-R3; RT-R3 and RT-R8 | One legal-source/boundary theorem with coprime and sheeted block-derivative corollaries; keep representative positivity and order hypotheses visible. |
| Integral repayment and orbit representative | RBN-R7 and relevant parts of RBN-R12; CBR-R4--CBR-R6; RT-R4 and RT-R6 | One repayment-complex theorem separating scalar divisibility, integral quotient, two-boundary reconstruction, augmentation, cofactor, positivity, and full support. |
| Noncoprime sheet structure | CRF-R46, CRF-R48--CRF-R49, CRF-R53; RBN-R12d; RT-R2--RT-R6 and RT-R8 | One all-row sheet theorem with tame/wild and legal/unrestricted boundaries stated separately.  Do not promote unrestricted lift surjectivity into legal realizability. |
| Legal closure, seam dynamics, and multiscale repayment | RT-R9--RT-R15; CRF-R48; CBR-R3--CBR-R4 and CBR-R9--CBR-R19; retained interval, chord, and prime-depth inputs | One dependency-ordered closure family separating cofactor closure, zero-seam integer closure, quantized legal carries, interval endpoint cost, finite lifted-cylinder dynamics, and the proved top-layer peel identity. Record conjectural debt absorption only in the separate conjectures registry. |
| Low-height contraction and pin descent | CBR-R7, CBR-R9, CBR-R13--CBR-R19; RT-R7 | One dependency-ordered low-height theorem family: positive repayment, contracted circuit, CRT pins, finite descent, closest-row localization, and local grammar.  Pin-perfect exclusion remains open. |
| Quantitative complexity and exact exclusion corollaries | CRF-F7, CRF-R40, CRF-R42, CRF-R44--CRF-R45, CRF-R52; RBN-R8--RBN-R10; CBR-R5 and CBR-R8; any indispensable WFE inputs | Preserve exact domains and external imports.  Combine only exclusions that become literal corollaries of the same canonical theorem. |
| Architectural boundaries | CBR-R1, CBR-C2, the signed-sheet caveats of RT-R4, and other proved countermechanisms selected by audit | A short negative-results section stating exactly which tempting uniform implications are false or unavailable. |

The canonical file should aim for roughly eight to twelve major named theorem
families with subordinate lemmas and corollaries, rather than reproduce the
hundreds of source labels as independent top-level statements.

## 5. Phase A — Exact Result Inventory

- [ ] Enumerate every current IA theorem code from the theory-result index and
  canonical result files.
- [ ] Record source path, status, exact domain, hypotheses, conclusion,
  dependencies, and whether the claim is used by IA-04, the resonant-transfer
  program, or a live exclusion theorem.
- [ ] Give every label one disposition from Section 2.
- [ ] Distinguish theorem dependencies from explanatory cross-references and
  empirical motivation.
- [ ] Flag duplicate formulas whose normalizations, roots, cyclic orders, or
  unit factors differ.
- [ ] Produce a machine-checkable reference audit showing that every source
  label named by the proposed canonical file resolves uniquely.

Deliverable: a tracked audit workspace under
[`canonical-results-consolidation/`](./canonical-results-consolidation/), not
an artifact under `working_data/`.  The authoritative Phase A disposition
dataset belongs at
`canonical-results-consolidation/pilot-dispositions.csv`; the reviewable
forward and reverse views belong in
`canonical-results-consolidation/pilot-crosswalk.md` and must be generated
from that one dataset.  The append-only audit history belongs in
`canonical-results-consolidation/canonical-results-consolidation-work.md`.

Use one disposition record per stable source label.  In particular,
CBR-R16.1--CBR-R16.4 and CBR-R17.1--CBR-R17.6 receive individual records;
the CBR-R16 and CBR-R17 family headings are grouping containers rather than
additional theorem records.

## 6. Phase B — Formalism And Hypothesis Translation

- [ ] Fix the canonical row variables and the hierarchy
  `arbitrary positive-D row` → `legal bridge` → `integer admissible` →
  `least period`, with coprime, noncoprime, low-height, and closest-row
  branches represented as explicit refinements.
- [ ] Define the transfer circuit, obstruction class, sheet ring, temporal
  basis, Green factors, scalar character, boundary maps, and carry extension
  once.
- [ ] Build a symbol map from physical phase, odd phase, temporal order,
  Knight order, reduced-block order, and sheet order.  No implicit
  reindexing is allowed in a proof.
- [ ] Prove compact translation lemmas for each old-to-new coordinate map,
  including all units, reversals, background subtractions, and wrap terms.
- [ ] State which properties live on the abstract class and which require a
  distinguished representative: legality, sign, positivity, support,
  valuation, locality, and norm information must not be pushed through a
  quotient without proof.
- [ ] Treat RT-R8 as the normalization bridge from CRF block defects to the
  sheet boundary, not as a proof of legal sheet rigidity.

Gate B: no theorem-family compression begins until each of its source results
has a checked translation lemma or is explicitly retained in its original
notation.

## 7. Phase C — Dependency And Generalization Audit

- [ ] Draw the proposed theorem dependency DAG and reject any circular
  compression.
- [ ] For each proposed master theorem, rederive the statement independently
  from declared imports rather than concatenating source prose.
- [ ] Prove every claimed source corollary, line by line where hypotheses
  change.
- [ ] For every proposed new `IA-R*` label, prove a minimality note showing
  that the complete statement is not already subsumed by an admitted
  canonical theorem plus an appropriately placed source-series lemma.
- [ ] Separate class-level equivalence from representative-level transfer.
- [ ] Separate unrestricted algebraic sheet statements from legal-source
  statements.
- [ ] Separate coprime unit-character arguments from noncoprime
  augmentation--cofactor arguments.
- [ ] Separate admissibility from least-period consequences, especially
  positivity, full support, and primitive-cycle exclusions.
- [ ] Preserve finite-front and imported external theorems with their exact
  stated numerical and logical scope.
- [ ] Mark any failed compression as `retained separate`; do not weaken a
  source theorem merely to make the file shorter.

Gate C: every old label described as equivalent or subsumed must have an
explicit derivation from a proposed `IA-R*` statement, and every proposed new
canonical label must pass the reciprocal non-duplication check.

## 8. Phase D — Draft The Canonical Results File

- [x] Create `ia-canonical-results.md` with the required results-file-standard
  declaration. Restrict it to definitions, exact scope, proved statements,
  and their derivations.
- [x] Move construction history, source/status registers, retained-companion
  registers, and audit boundaries to
  `ia-canonical-results-provenance.md`; keep the generated crosswalk as the
  authoritative row-level forward and reverse map.
- [ ] Use new `IA-R*` labels only for genuinely reviewed semantic statements;
  preserve source labels in provenance and the crosswalk, not in the
  theorem-facing file.
- [ ] Order the file from general transfer algebra to legal representative
  geometry, repayment, noncoprime sheets, low-height pins, and exclusion
  corollaries.
- [ ] Include compact proofs sufficient for independent checking.  Link to a
  formal proof file for audit detail, never as a substitute for derivation.
- [ ] State exact mathematical scope boundaries locally where they constrain a
  result. Keep program-level negative boundaries in the provenance companion
  and put positive conjectural formulations only in
  `ia-canonical-conjectures.md`.
- [x] Maintain a complete generated source map and reverse disposition table
  from every reviewed workspace result to the canonical family that imports,
  implies, retains, or omits it.
- [ ] Link each reviewed source result forward through the crosswalk to its
  canonical disposition. Keep proof-source links in the provenance companion
  or a formal proof file so the theorem-facing file remains source-neutral.

The existing
[`manuscript/result-nucleus.md`](./manuscript/result-nucleus.md) should remain
the narrower circulation selection.  After consolidation it may cite a
dependency-closed subset of the canonical IA results, but it should not
govern what is mathematically canonical for the full program.

## 9. Phase E — Verification And Promotion

- [ ] Check every internal result reference and equation reference.
- [ ] Run the repository math-notation checker on the new file.
- [ ] Independently verify the smallest exact examples for every coordinate
  translation; keep these as focused regression tests, not empirical claims.
- [ ] Audit theorem status words against the source files and imported
  hypotheses.
- [ ] Confirm that no empirical result appears in a proof dependency chain.
- [ ] Update the theory-result index and IA README only after the canonical
  file passes review.
- [ ] Keep original result files and historical ledgers intact; add status
  pointers rather than rewriting provenance.
- [ ] Do not update IA-04, its debt matrix, state packets, manuscript claims,
  or other strategy documents unless the user separately requests a strategy
  reconciliation.

Promotion is complete only when every reviewed source label has a disposition,
every claimed compression has a proof, the canonical file is independently
readable, and the provenance companion records an open boundary consistent
with the surviving IA debts.

## 9.1 Deferred Pass 2 — Canonical Empirical Review

- [ ] Begin only after theoretical disposition coverage, canonical theorem
  coding, provenance extraction, and proof validation are complete.
- [ ] Review the 22 tracked empirical labels separately from theorem
  dispositions.
- [ ] Promote only durable program-shaping empirical findings with exact
  finite or sampled domain, arithmetic model, raw artifacts, reproducibility
  command, and scope boundary.
- [ ] Write promoted findings to a separate canonical empirical-results file;
  do not place them in `ia-canonical-results.md`.
- [ ] Confirm mechanically that no empirical label is cited in a theoretical
  proof dependency.

## 10. Completed IA-04-Era Sequence After Wave 2

This sequence records how the live-spine consolidation was completed. Its
former block on theory pushes and structural computation is retired. Direction
05 and Packet 06 now govern research, while the cleanup TODO governs the
remaining historical canonicalization and artifact work.

### 10.1 Complete the dependency-ordered source survey

- [x] Freeze the survey baseline at committed state `29a30c5` and record
  that commit in the inventory. Results added after that baseline belong to a
  named delta wave rather than silently moving the completion target.
- [x] Generate the unresolved stable-label inventory from the theorem index
  and every current IA source results file, excluding this consolidation
  layer; subtract the pilot and wave-1--2 disposition populations
  mechanically.
- [x] Audit RT-R9--RT-R15 as the next wave, including the exact dependencies
  of sheet work, interval transfer, lifted-cylinder seams, carry
  quantization, the finite lifted-cylinder map, and top-layer peel.
- [x] Absorb the verified Wave 3 statements into IA-R3 and IA-R4 and retain
  RT-R11 and the proved RT-R15 core as named companions. The reciprocal
  minimality audit rejects a separate IA-R7 family.
- [x] Survey the remaining noncoprime CRF inputs and their exact dependencies:
  CRF-R42, CRF-R46, CRF-R49, and CRF-R53 form Wave 4, with CRF-R48 already
  admitted as their shared dependency.
- [x] Absorb Wave 4 into IA-R3 without promoting the universal cofactor or
  cyclotomic necessary gates into general exclusions.
- [x] Survey the sparse-cap quantitative-complexity and higher-rank
  finite-exclusion chain CRF-R51, CRF-R52, CRF-R54, and RBN-R8--RBN-R10
  without weakening numerical, coefficient-unit, coprime, or imported-basin
  scope.
- [x] Survey the Green-floor quantitative chain CRF-R36 and WFE-W1--WFE-W10;
  compress strengthened and specialized results while retaining the distinct
  Green-measure, block-count, weighted-localization, and block-to-dyadic
  statements.
- [x] Route the exact finite diagnostics CRF-C1, CRF-C2, and CBR-C1 to the
  historical-reference register with their verified scopes and original
  codes.
- [x] Survey CC-R1--CC-R10, ML-R1--ML-R8, and CRF-F1--CRF-F3 as the
  affine-cycle, denominator, and cyclic-lattice foundation; compress duplicate
  gap-root and Smith-normal-form realizations into the smallest live scalar
  foundation.
- [x] Survey AB-R1--AB-R4, CRF-F4, CRF-R1--CRF-R5, CRF-R7, and
  CRF-R9--CRF-R13 as the mechanical-root, rooted-loss, early bridge, and
  singleton-representative layer against the already admitted IA-R2 geometry.
- [x] Survey CB-R1--CB-R7 and CB-R9--CB-R11 as the direct AB row-bound
  certificate and the independent external cycle-length imports, preserving
  unconditional, computer-assisted, negative-boundary, and verified-basin
  scopes.
- [x] Survey the remaining reciprocal-band algebra/norm foundations and
  external imports without weakening scope.
- [x] Audit the dependency-closed rank-zero and singleton-exclusion Wave 5:
  AB-R5--AB-R8, CC-R11, CB-R8, CRF-F5--CRF-F7, CRF-R34,
  CRF-R37--CRF-R41, and CRF-R43--CRF-R45.
- [ ] Draft the unnumbered rank-zero and singleton-exclusion family only
  after retaining the necessary-filter status of the Knight/resultant chain
  and the imported-basin condition on CRF-R44--CRF-R45; assign its final
  result number only after the full theoretical map is clustered.
- [x] Survey the remaining selector, prime-local, wall-unification,
  word-floor, historical, diagnostic, and negative results.
- [x] Give every stable theorem label exactly one disposition, including a
  reason for every historical/diagnostic or negative-boundary placement.
- [x] Record an unnumbered semantic-family affinity and explicit dependency
  set for every live independent result while its source proof is open.
- [x] Confirm mechanically that the union of all disposition waves equals the
  current stable-label inventory.
- [x] Audit the known post-baseline delta labels CC-R7a, CC-R7b, and CRF-R6a
  in the named 2026-07-24 delta without silently moving the frozen baseline;
  the explicit theoretical population at that checkpoint is 308.
- [x] **Pre-restructuring blocker — dispatch the manuscript low-rank
  sequence.** CRF-F7.1 now carries the all-row zero-bridge theorem; CRF-R12
  and CRF-R42 carry singleton primitivity and the noncoprime exclusion;
  RBN-R8.6 and RBN-R9.5 carry the reusable repayment and large-row
  specializations; CRF-R45 retains the complete exclusion with the repayment
  route as an alternative proof. The named source delta, stable inventory,
  theorem index, canonical coverage, and focused equality test are
  synchronized at 311 of 311.

Each wave must have one authoritative disposition dataset and one
dependency report. Wave boundaries are organizational only: the completed
survey, not the number of waves, is the gate.

The inventory must classify every extracted label as one of:

1. **Disposition-bearing verified result:** a stable proved, imported proved,
   computer-assisted proved, proved conditional implication, or proved
   negative result requiring one disposition record. A mixed source heading
   such as RT-R15 is disposition-bearing only for its proved portion; its
   conjectural tail is split into the conjectures registry.
2. **Decimal subresult:** a stable theorem-level child requiring its own
   disposition when the parent is only a grouping container.
3. **Family container:** a heading grouping separately labeled children; it
   is resolved by those children and must not be double-counted as another
   theorem disposition.
4. **Empirical result:** governed by an empirical-results file and excluded
   from the theorem-disposition equality unless separately promoted as an
   exact computer-assisted theorem.
5. **Conjecture or open positive claim:** excluded from theorem-disposition
   equality, recorded in `ia-canonical-conjectures.md`, and forbidden as a
   proof dependency.
6. **Local or legacy alias:** normalized to one globally stable source label
   before coverage is computed.

The coverage checker must report containers, empirical labels, aliases, and
unparsed candidates separately. It may declare theorem coverage complete
only when the disposition-bearing set is exact and the other classes have no
unresolved members.

### 10.2 Finish the canonical theorem spine

- [x] Cluster all 117 retained independent results by semantic cohesion,
  without assigning numbers or drafting around the provisional IA-R1--IA-R6
  partition.
- [x] Construct the family dependency DAG and topologically order the
  unnumbered families and independently citable children from foundations to
  dependent exclusions.
- [x] Complete the same attachment and reciprocal-minimality audit across ten
  ordered work passes: Bands 1--6, Band 7A (RT/carry/closure), Band 7B
  (profile/run/endpoint), Band 8, and Band 9. In every pass classify each
  result as an existing IA/RT-family attachment, a source-series decimal
  lemma need, or a genuinely independent canonical family/standalone result.
  - [x] Band 1 — affine-cycle foundation: CC-R1, CC-R3, and CC-R5 are wholly
    subsumed by an expanded IA-R1 and need no independent canonical codes.
  - [x] Band 2 — RE-R2 and RE-R6 are wholly subsumed by IA-R1; RE-R1 and
    RE-R4 remain addressable IA-R1 family results, and RT-R5 remains an
    addressable IA-R2 family result.
  - [x] Band 3 — twelve results remain addressable IA-R2/IA-R3 decimal
    members; RBN-R12c remains addressable and routes to Band 5 exclusion
    placement; no new top-level family is required.
  - [x] Band 4 — CRF-F4 moves into IA-R2 definitional scope; twelve
    mechanical-root, reciprocal-cut, rooted-loss, and Green results remain
    addressable IA-R2 decimal members.
  - [x] Band 5 — low-height results attach to IA-R5; prime-local norms
    attach to IA-R6; singleton and rooted-loss refinements attach to IA-R2;
    boundary complexity/exclusion, mixed-radix cylinder/Christoffel, and
    Sturmian determinant geometry form three distinct new families.
  - [x] Band 6 — parity-cylinder shadow results attach to the mixed-radix
    cylinder family; seven results form selector/terminal arithmetic; three
    local shifted-margin and reset results form a separate centered-damage
    family with no global selector lift asserted.
  - [x] Band 7A — final cross-band placement complete: CRF-F8 joins
    mixed-radix cylinders; four WU consequences attach to IA-R2; RT-R11 and
    RT-R15 attach to IA-R3; no intermediary carry/overflow family is needed.
  - [x] Band 7B — five profile-response results attach to IA-R2; L2-R26
    contributes only its proved count-and-density core to Sturmian geometry;
    eight results form a run-skeleton/endpoint-clearance family with all
    conditional interfaces preserved.
  - [x] Band 8 — three WU results attach to mixed-radix cylinders; five CB
    results form a direct row-floor family; CB-R11 remains standalone;
    CB-R6 and CB-R10 are strictly subsumed by stronger same-domain results.
  - [x] Band 9 — CBR-R1 and CBR-C2 remain two independent standalone
    negative results; no artificial common family is introduced.
- [x] Minimize the canonical list in every pass: if a master theorem recovers
  the complete source statement and hypotheses, map provenance directly to
  that master and assign no independent decimal code. Use `IA-Rk.x` only for
  verified semantic content that survives full-statement subsumption.
- [x] Do not enlarge a master theorem merely to reduce the number of result
  codes. Related but logically unreduced representative, support, locality,
  norm, or finite-lattice statements remain clean addressable family results.
- [x] Use three explicit audit outcomes: no decimal code for a fully subsumed
  theorem; a later `IA-Rk.x` code for logically unreduced content that fits
  the `IA-Rk` family; and a new top-level family only for a genuinely distinct
  canonical object or theorem architecture.
- [x] Reconsider the provisional IA-R1--IA-R6 partition against that complete
  ordered map; add or refactor an `IA-R*` family only when it gives genuine
  semantic compression.
- [x] Freeze IA-R1--IA-R6 as closed live families for this pass; do not
  reconsider older results already attached to them.
- [x] Apply the binary family-role split to the complete topology: nine live
  nodes with 62 addressable results and seven historical nodes with 47
  addressable results.
- [x] Route the seven historical nodes to the semantic `IAH` family register,
  preserve their source labels and artifact-local notation, and exclude them
  from canonical symbol restructuring. Numeric `IAH-R*` labels remain
  deferred until historical ordering is fixed.
- [x] Reconcile the generated provenance crosswalk against the completed
  attachment decisions and binary family-role overlay: the original
  117-result independent queue is now 62 live results, 47 semantic `IAH`
  results, and 8 results requiring no independent code.
- [x] Create the live-only draft `ia-canonical-symbol-glossary.md` from the
  unnumbered live theorem spine and the project-wide `symbol-glossary.md`;
  keep historical-family symbols, aliases, and provenance outside it.
- [x] Assemble `proposed-live-canonical-symbols.md` as the review-facing
  object-definition-first proposal derived from accepted symbol-work Entries
  1--20.
- [x] Apply the first proposal review corrections: use
  $\Delta_{\mathrm{mech}}^{\mathrm{root}}$, define
  $r_t=[tz]_u$ before temporal coefficient extraction, eliminate
  $\operatorname{nsrc}(Q)$, and repair the cyclic-interval definition.
- [x] Evaluate the second external symbol review and record its dispositions,
  mathematical checks, coverage audit, and promotion gates in
  `canonical-results-consolidation/canonical-symbol-review-todo.md`.
- [x] Complete the dedicated symbol-review TODO before promoting the proposal
  into the canonical glossary or beginning theorem migration.
- [x] Classify the residual live-core items exposed by the proposal coverage
  audit as family-local rather than global canonical objects: monodromy in
  IA-R1; lifted height and the Laurent section in IA-R2; sheet potential,
  carries, and block code in IA-R3; and the contracted matrix/numerator pair
  in IA-R6.
- [x] Resolve the IA-R3-local sheet conventions: assign no base glyph to the
  affine potential class; use anchored and minimum-normalized
  $\operatorname{Pot}^{\mathrm{sh}}$ representatives; make
  $\mathbf c^{\mathrm{sh}}$ the gauge-invariant carry; and define
  $L_t^{[s]}=L_{su_0+t}$ with inherited root, forward sheet orientation, and
  no independent block rerooting or reversal.
- [x] Promote the reviewed proposal into a finished
  `ia-canonical-symbol-glossary.md`, including canonical meanings, scope,
  coordinate order, and first defining live family.
- [x] Audit every symbol used by the planned live canonical spine for exactly
  one canonical definition or an explicitly local role; resolve live
  collisions before theorem numbering. Do not normalize symbols used only by
  `IAH` families.
  - [x] Open the append-only `canonical-symbol-work.md` strategy and decision
    ledger; notation decisions do not authorize theorem-file migration.
  - [x] Reserve $\mathbf g=(g_t)_t$ for the temporal zero-gap word, retain
    $\upsilon_j$ as the physical lift coordinate, and demote the historical
    closure gap to the provenance identity
    $g_j^{\mathrm{old}}=-2\upsilon_j$.
  - [x] Reserve $f_d=2S^cY^{z_0}-3$ for the transfer-factor element and
    $\mathfrak f_d=(f_d)$ for its principal ideal. During later canonical
    migration move $f=Y^u-2$ to $P_2(Y)$, the local defect polynomial $f(Y)$
    to $\delta(Y)$, and translation numerators $F(L),F_i(\mathbf g)$ into the
    $\rho$-family.
  - [x] Reconcile the forward transfer family under $\mathsf A$ and reserve
    $\mathsf G$ for genuine inverse or response operators.
  - [x] Represent the Knight subgroup directly as
    $\langle\overline\gamma_p\rangle$, without colliding with Knight rings or
    Green notation.
- [x] Use one contained results file per live canonical family under
  `canonical-results-consolidation/family-drafts/`; keep the six stable
  `IA-R1`--`IA-R6` labels, leave the three new live nodes semantically named
  until numbering, and defer any merge into `ia-canonical-results.md` to an
  explicit integration pass.
- [x] Review and adopt the nine-family layout and the `IA-R7`
  direct-row-floor, `IA-R8` boundary-complexity, and one-result `IA-R9`
  external-bound family numbering in
  `canonical-results-consolidation/canonical-live-numbering-proposal.md`
  before the exact symbol replacement map.
- [x] Reserve bare `IA-Rk` for the family namespace and use `IA-Rk.0` for
  every family's core, foundational first, or standalone result, so every
  addressed live result has the uniform `IA-Rk.q` form.
- [x] Superseded 2026-07-26 — Do not build a separate historical-to-canonical
  replacement table. Convert one contained family at a time by direct lookup
  in the promoted glossary, compare against unchanged source text, and audit
  each completed family before integration.
- [x] Freeze the existing `IA-Rk.x` result-component labels, verify every tag
  and reference, and append promoted results only after each family's highest
  occupied integer suffix.
- [x] Assign final `IA-Rk` family and `IA-Rk.x` child numbers only after the
  semantic order, symbol audit, and occupied-range verification are complete.
- [x] Apply `IA-R1.0`--`IA-R6.0` to the six existing master statements when
  opening their family drafts; preserve bare `IA-Rk` as the family namespace
  and do not rewrite the monolithic theorem file ahead of the controlled
  migration.
- [x] Open and comparison-audit the contained IA-R1 family draft directly
  against RT-R1--RT-R2, RE-R1--RE-R4, the subsumed affine-cycle statements,
  and the canonical symbol glossary; preserve the source and monolithic files
  unchanged.
- [x] Convert and audit IA-R2 in its own family file using the same direct
  glossary lookup and source-comparison process.
- [x] Convert and comparison-audit IA-R3--IA-R6 in their own contained family
  files, preserving the source and monolithic files unchanged.
- [x] Open and comparison-audit the contained IA-R7 direct-row-floor family
  against CB-R1--CB-R7, CB-R9, the AB minimax import, the exact rational
  certificate implementation, and the canonical symbol glossary; preserve
  the source and monolithic files unchanged.
- [x] Open and comparison-audit the contained IA-R8 boundary-complexity family
  and the standalone IA-R9 external positive-cycle length result.
- [x] Expand and validate the canonical results file against the final
  numbered spine.
- [x] Prefer absorbing earlier work as direct corollaries of the smallest
  adequate canonical family. Add a new canonical family only when the
  reciprocal minimality audit rules out an existing result plus a natural
  source-series connector.
- [x] Fold RT-R9 and RT-R12--RT-R14 into IA-R3, fold RT-R10 into IA-R4, and
  retain RT-R11 and the proved RT-R15 core as named companions rather than
  leaving a detached RT appendix or creating a duplicate IA-R7 family.
- [x] Complete the forward and reverse source maps for the full disposition
  population.
- [x] Replace the partial-status header only after every stable label has a
  checked disposition and every admitted implication has a proof pointer in
  provenance.
- [x] Rewrite the exact open boundary in the provenance companion from the
  completed canonical spine, without importing strategy recommendations or
  positive conjectural claims into the results file.
- [x] Confirm that every live conjecture and unproved positive claim has been
  removed from the canonical results file and placed in
  `ia-canonical-conjectures.md`.
- [x] Synchronize the finalized theorem file, canonical symbol glossary,
  provenance companion, generated crosswalk, and conjecture registry before
  beginning the exceptional-class compatibility audit.

IA-R1--IA-R6 are stable proved labels. Refactoring means reorganizing or
extending their content without silent renumbering or scope change. Any
genuine replacement requires an explicit supersession and source-migration
map.

### 10.3 Audit compatibility of the surviving exceptional classes

Retired as a blocking IA-04 gate on 2026-07-27. The material below is
historical planning provenance; Phase C preserves negative and closed
exception classes, Phase D audits translation loss, and Phase G validates the
resulting canonical bundle.

Create
`canonical-results-consolidation/closure-compatibility-audit.md` after the
theorem spine is complete. For every closure-relevant canonical result,
record:

| Field | Required content |
|---|---|
| Canonical object | The legal representative, boundary, seam, repayment, pin, chord, or interval object being constrained. |
| Measured quantity | Work, oscillation, lift, valuation, interval demand, span area, depth, or other exact quantity. |
| Generic exclusion | The class removed by the theorem. |
| Equality/exception class | Every configuration surviving the sharp or limiting case. |
| Locality scale | Point, edge, interval, laminar family, prime-local, or global. |
| Lost information | Positivity, legality, order, support, locality, or representative data forgotten by the projection. |
| Compatibility debt | Whether the exception is known to coexist with the exceptions of the other canonical results. |

- [ ] Compare the exception classes, not only theorem conclusions.
- [ ] Test whether several canonical projections can be simultaneously sharp
  on one nonconstant legal representative.
- [ ] Separate an actual compatibility theorem from a suggestive overlap.
- [ ] Distill the smallest exact residual geometric problem after all proved
  incompatibilities are removed.

This is a theorem audit, not an empirical census. It may identify precise
falsification computations, but it does not authorize running them.

To avoid rereading the full corpus, each remaining disposition wave should
record candidate compatibility metadata while its source proofs are open:
generic exclusion, equality or exception class, locality scale, and lost
information. These fields remain provisional audit inputs until the completed
canonical spine fixes the final objects and theorem boundaries.

### 10.4 Prepare the unified-theory handoff

Retired as a blocking IA-04 gate on 2026-07-27. Direction 05 and Packet 06
govern current theory handoffs.

Only after Sections 10.1--10.3 are complete, prepare a self-contained theory
packet containing:

1. the canonical objects and coordinate map;
2. the compact proved theorem spine with exact hypotheses;
3. the compatibility table of generic exclusions and surviving exceptions;
4. the smallest exact open geometric boundary;
5. known false implications and information-losing projections; and
6. the strict boundary between finite evidence and proved mathematics.

The request to the theory agent should be open-ended: seek a unified
compression or linkage of the obstructive forces and determine whether their
exceptional configurations are jointly realizable. Do not prescribe
multiscale peel, interval transfer, a particular functional, or a desired
output architecture. Complex computation is forbidden; the agent may propose
small discriminating computations and state what each would falsify.

### 10.5 Gate all new structural computation

Retired as a blocking IA-04 gate on 2026-07-27. Current probe authorization
and research coordination follow Direction 05 and the repository workflow
rules.

- [ ] Do not start RT-C21 or another theorem-discovery census before the
  theory return is audited.
- [ ] After the theory return, compute only against a stated residual
  hypothesis, exact domain, and falsification target.
- [ ] If the synthesis leaves several inequivalent geometric mechanisms,
  design the smallest probe that distinguishes them rather than enlarging the
  existing fiber languages.
- [ ] Preserve the existing RT empirical results as valid bounded findings;
  canonical theorem compression does not promote them into proof inputs.

## 11. Completed Narrow Pilot Protocol

The protocol below is retained as the historical specification of the
completed narrow pilot. It is not the current execution order; the IA
workspace cleanup and canonicalization TODO governs remaining consolidation
work.

Begin with a narrow pilot covering only:

1. RE-R1--RE-R6;
2. RT-R1--RT-R8;
3. CRF-R35, CRF-R47--CRF-R50;
4. RBN-R7 and RBN-R12d; and
5. CBR-R2--CBR-R4 and CBR-R16--CBR-R17.

This pilot contains the common formal language and the principal
representative interfaces without yet absorbing the full exclusion catalog.
Its output should be the inventory/disposition table and a proposed first
four-theorem spine.  Only after that audit should the low-height,
complexity-bound, historical WU/SP/WFE, and exact family-exclusion results be
admitted or intentionally left as referenced modules.

### Pilot Inputs

Read the governing results-file standard and the complete statements and
proofs of every listed pilot result.  Use the theory-result index for
discovery and reference validation, not as a substitute for the source
statements.  The resonant-transfer work ledger and theory snapshots are
provenance aids; they are not theorem imports.

### Pilot Deliverables

1. The complete bidirectional pilot crosswalk with every listed source label
   assigned a disposition.
2. A canonical symbol/order map covering physical phase, odd phase, temporal
   order, Knight order, reduced-block order, and sheet order.
3. A dependency DAG for the proposed consolidated statements.
4. Exact translation lemmas sufficient to justify every proposed equivalence
   or corollary.
5. A proposed four-theorem `IA-R*` spine, with statuses, hypotheses, source
   maps, and compact proofs or clearly identified remaining proof debts.
6. A short pilot audit report listing accepted compressions, rejected
   compressions, normalization repairs, and results retained separately.

### Pilot Artifact Layout

All pilot work is tracked in
[`canonical-results-consolidation/`](./canonical-results-consolidation/):

- `README.md` — workspace boundary and navigation;
- `canonical-results-consolidation-work.md` — append-only work ledger;
- `pilot-dispositions.csv` — authoritative one-row-per-source disposition
  dataset;
- `pilot-crosswalk.md` — generated source-to-canonical and
  canonical-to-source views;
- `pilot-translation-audit.md` — symbol/order map, translation lemmas, and
  explicit non-compression decisions;
- `pilot-dependency-dag.md` — acyclic dependency proposal;
- `pilot-theorem-spine.md` — Gate C statement draft with direct RT results and
  retained canonical companions kept visibly distinct;
- `pilot-audit-report.md` — stopping-point review and completion check.

The generator and its focused tests belong under `tools/` and `tests/` so
reference coverage and deterministic rendering can be rerun.  The proposed
theorem prose may be drafted inside the translation audit during the pilot;
`ia-canonical-results.md` is created only when Phase D begins after Gates B
and C pass review.

### Pilot Stopping Point

The pilot stops after the crosswalk, translation audit, and proposed
four-theorem spine are reviewable.  It does not automatically:

- promote `ia-canonical-results.md` as complete;
- dispose of results outside the named pilot;
- rewrite, archive, demote, or replace any existing results file;
- renumber or alias existing workspace theorem codes;
- update IA-04, the debt matrix, state packets, manuscript claims, or program
  strategy; or
- infer legal noncoprime realizability, pin-perfect exclusion, high-rank
  closure, or global cycle exclusion from the transfer formalism.

### Handoff Completion Check

Before returning the pilot, confirm:

- every pilot source label appears exactly once in the source-to-canonical
  crosswalk;
- every proposed `IA-R*` result has a canonical-to-source dependency list;
- every implication has a proof pointer and every unproved identification is
  labeled as a debt rather than a compression;
- original hypotheses and statuses agree with the source files;
- all file and result-code references resolve;
- the new mathematics passes notation checks and focused exact regression
  tests where coordinate translations are executable; and
- the handoff states plainly that all pre-existing result files remain the
  permanent foundation beneath the new consolidation layer.
