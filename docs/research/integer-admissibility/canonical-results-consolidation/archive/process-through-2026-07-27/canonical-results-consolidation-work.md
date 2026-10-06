# IA Canonical Results Consolidation Work

Date opened: 2026-07-22

Status: active append-only work ledger

## Seed Context

This ledger governs the narrow non-destructive pilot accepted in
[`ia-canonical-results-consolidation-todo.md`](../ia-canonical-results-consolidation-todo.md).
The target is a reviewable consolidation layer above the permanent source
results, not a rewrite of those results and not a strategy reconciliation.

Every proposed compression must preserve the source theorem's exact status,
row domain, coprimality, legality, admissibility, least-period, positivity,
height, and finite-domain hypotheses. A common formula or shared determinant
does not establish equivalence. Until a translation lemma proves the complete
implication, the source remains separate in the crosswalk.

The governing documentation standard is
[`results-file-standard.md`](../../results-file-standard.md). The authorized
pilot sources are:

1. RE-R1--RE-R6;
2. RT-R1--RT-R8;
3. CRF-R35 and CRF-R47--CRF-R50;
4. RBN-R7 and RBN-R12d; and
5. CBR-R2--CBR-R4 and CBR-R16--CBR-R17.

## Entry 1: Pilot Source Read And Initial Compression Boundary

**Status: completed source read 2026-07-22; Phase A inventory opened.**

The results-file standard and the complete statements and proofs of every
pilot source were read from their governing results files. The theory-result
index was not used as a substitute for those proofs.

The first audit establishes these safe starting points:

1. **Class versus representative is a hard boundary.** RE-R1--RE-R2 and the
   scalar quotient of RT-R2 identify a cyclic order-$D$ obstruction, but
   legality, sign, positivity, support, bounded carry, and locality live on
   distinguished representatives and do not descend automatically.
2. **Coprime and sheeted boundary maps differ.** CBR-R2 uses the unimodular
   coprime boundary `\partial_u`; RT-R4 uses the split pair
   `((Y-1)V,(S-1)V)`. RT-R4 reconstructs the source but explicitly does not
   identify legal positivity with separate positive boundary cones.
3. **The Green formulas have an explicit proven overlap.** RE-R5 proves the
   weighted bridge gauge and recovers CRF-R35's mechanical Green equation.
   This is a translation proof candidate, not permission to absorb CRF-R35's
   legal level-set geometry into an abstract cokernel statement.
4. **The lifted-height formula has an explicit proven overlap.** RE-R3
   identifies CRF-R47's Laurent section with the lifted determinant-height
   character, including the indispensable unit factor `3^{u-1}`.
5. **Repayment has distinct layers.** RBN-R7 proves the coprime integral
   quotient and Green inverse; CBR-R4 adds the positive primitive
   representative, odd-orbit recovery, and least-period full support. RT-R3
   gives all-row inner/outer factorization, while RT-R4 warns that its signed
   boundaries do not separately inherit positivity.
6. **The old noncoprime block operator is not the full sheet theorem.**
   RBN-R12d sees `d` copies of the reduced modulus `D_0`; RT-R2--RT-R6 retain
   the full determinant `D=D_0S_d` and isolate the augmentation/cofactor
   extension. The two statements must remain separately visible.
7. **Finite pin descent is not no-acceptance.** RT-R7 proves termination of
   bounded nonnegative CRT descent. CBR-R16--CBR-R17 add the positive
   contracted-system budget, defect blocks, pin-perfect equivalence, and
   window determination. Neither proves pin-perfect exclusion or a uniform
   bounded pin radius.
8. **The CRF sheet derivative is exact but restricted.** RT-R8 proves that
   the sheet boundary is the cyclic derivative of CRF-R48 block loss in the
   concatenated reduced-block domain. It does not prove legal sheet rigidity.

The initial crosswalk therefore uses conservative dispositions. A source is
not marked equivalent or a corollary merely because it is assigned to a
proposed `IA-R*` family. Gate B translation lemmas must discharge every
listed relation debt before the disposition can be strengthened.

## Entry 2: Machine Crosswalk And First Translation Audit

**Status: Phase A infrastructure complete and Gate B opened 2026-07-22.**

The pilot crosswalk now derives both directions from the authoritative
one-row-per-label dataset `pilot-dispositions.csv`. A focused validator checks
the exact 34-label pilot population, unique labels, allowed dispositions and
targets, source-path existence, and source-label resolution before rendering
`pilot-crosswalk.md`.

The first Gate B pass fixed the physical, odd-phase, temporal, Knight,
reduced-block, and sheet orders and proved five source-backed translations:

1. physical-to-odd integral elimination (RE-R5);
2. legal bridge gauge to CRF-R35 Green form (RE-R5);
3. lifted determinant height to CRF-R47 Laurent character (RE-R3);
4. the exact $d=1$ RT basis and CBR boundary normalization (RT-R2 plus
   CBR-R2.14); and
5. sheet boundary to CRF-R48 block-loss derivative (RT-R8).

The pin comparison exposed a material unresolved normalization: RT-R7 uses
least nonnegative CRT representatives, whereas CBR-R16 uses least positive
representatives. Zero residue classes therefore require either an
impossibility proof or an explicit affine digit shift before CBR-R16--CBR-R17
can be compressed under RT-R7. Gate B remains open.

## Entry 3: RT Pin Lemmas And Direct CBR Corollaries

**Status: normalization debt closed 2026-07-22; Gate B remains open on the
unrelated transfer and boundary comparisons.**

The reusable mathematics needed to recover the complete CBR-R16--CBR-R17 pin
package was added at its natural generality to the RT-R7 result sequence:

1. RT-R7.7 proves positive CRT normalization and the affine conjugacy between
   least-nonnegative and least-positive digit systems, including the exact
   defect and budget shifts.
2. RT-R7.8 proves signed defect demands, primitive zero-defect block profiles,
   positive-cost exclusion, and generic one-lift gap quantization.
3. RT-R7.9 proves exact multi-edge composition, two-sided CRT refinement, and
   cap-based coordinate uniqueness.

The authoritative crosswalk now records CBR-R16.1--CBR-R16.4 and
CBR-R17.1--CBR-R17.6 as direct corollaries. Their CBR-specific span identity,
weight lower bound, and amplitude cap remain explicit imports rather than
being hidden inside an intermediary consolidation lemma. This keeps both
crosswalk directions source-to-source and eliminates the former normalization
debt.

## Entry 4: Gate B Closure And Four-Family Spine Draft

**Status: Gate B closed 2026-07-22; Gate C opened.**

The remaining comparison list was resolved into exact translations and
intentional non-compressions:

1. At $d=1$, the RT quotient by $h=2Y^z-3$ is exactly RE-R4's quotient by
   $(Y^u-2,Y^n-3)$ because $Y^n-3\equiv h\pmod{Y^u-2}$.
2. RT-R4 reconstructs every source from its compatible two-boundary pair;
   the $d=1$ specialization is the CBR boundary class after its explicit wrap
   normalization. The signed boundary components do not transfer positivity
   or legality separately.
3. CRF-R50 is the direct endpoint derivative of RE-R3's lifted-height
   character, including the cyclic closing term and the unit criterion.
4. RBN-R12d is not the RT sheet quotient: its determinant and cokernel retain
   only $d$ reduced $D_0$ blocks, whereas RT-R2--RT-R6 retain the cyclic
   order-$D_0S_d$ sheet extension.

RE-R1, RE-R2, RE-R4, RE-R6, CBR-R2--CBR-R4, CRF-R48, and RBN-R12d remain
canonical companion results where their full rooted-word scope, filtered
splitting, finite relation lattices, legality, positive representative,
legal-block, or reduced-operator semantics are not direct RT corollaries.
Canonical retention is therefore broader than RT absorption.

The first four-family statement draft is recorded in
`pilot-theorem-spine.md`. It is a Gate C audit surface, not a promoted
`IA-R*` theorem file.

## Entry 5: Gate C Pilot Review And Phase D Handoff

**Status: Gate C passed for the narrow pilot 2026-07-22; Phase D authorized
for an explicitly partial canonical file.**

The four-family spine was checked against the exact source scopes and the
completed translation audit. The accepted architecture is a short proved
RT-centered core in each family followed by an explicit canonical companion
register. Retained companion results remain theorem-level members of the
canonical list; they are not demoted to commentary and are not described as
RT corollaries.

The pilot audit found no circular dependency. Every `Equivalent realization`
or `Corollary` disposition has a proved translation pointer. Imported results
are used under their exact source hypotheses, and every failed compression is
marked `Retained separate` or `Negative boundary`. CBR-R13.5 and WU-R4 remain
visible imports outside the 37-label disposition population where the pilot
uses them.

Phase D may now create `ia-canonical-results.md` with the four reviewed
families. The file must state that its canonical survey is incomplete and
must not imply that results outside the pilot have been omitted from the final
canonical list. Full promotion remains gated on the dependency-ordered survey
of the remaining IA result files.

## Entry 6: Partial Canonical Results Draft Opened

**Status: first Phase D checkpoint drafted 2026-07-22; repository-wide survey
incomplete.**

The theorem-facing file `ia-canonical-results.md` now states and proves the
four reviewed pilot families IA-R1--IA-R4. Each family contains an exact
domain, compact proof, misuse boundary, direct source map, and canonical
companion register. The file also includes a pilot source map and explicitly
defers CRF-R49 until its CRF-R46 dependency wave.

The document is labeled as a partial canonical draft. No source result outside
the pilot has been demoted or omitted from the eventual canonical list. The
next expansion begins with live exclusion dependencies and current IA debts,
then admits quantitative/external-import results, and finally reviews
historical, diagnostic, and negative results.

## Entry 7: Live-Dependency Wave 1 And IA-R5

**Status: dependency-closed wave admitted 2026-07-22; repository-wide survey
remains incomplete.**

The first post-pilot survey records nineteen stable source labels in
`wave-1-dispositions.csv` and traces their exact imports in
`wave-1-dependency-report.md`. The wave covers CRF-R6, CRF-R8, CBR-R5--CBR-R9,
CBR-R13, CBR-R14, CBR-R18.1--CBR-R18.5, CBR-R19.1--CBR-R19.4, and CBR-C2.
CBR-R10--CBR-R12 and CBR-R15 remain intentionally deferred to the
arithmetic-obstruction wave because they are not dependencies of the
closest-row or live pin-perfect surface.

CRF-R6 and CRF-R8 now appear directly in IA-R2 as the exact legal bridge
language and laminar interval-token loss. IA-R5 consolidates the
dependency-closed low-height chain: repayment recurrence, positivity, span
contraction, CRT pins, positive span-area budget, closest-row localization,
and span locality.

CBR-R5, CBR-R6, CBR-R8, CBR-R13, and CBR-R14 remain named canonical
companions where their complete packing, Fourier-energy, quantitative,
rearrangement, or neutral-segment conclusions are not reproduced by IA-R5.
CBR-C2 remains a canonical negative theorem on its exact finite domain. This
wave records the current inputs to the signed/high-rank and pin-perfect debts
but closes neither debt.

## Entry 8: Arithmetic-Obstruction Wave 2 And IA-R6

**Status: dependency-closed wave admitted 2026-07-22; repository-wide survey
remains incomplete.**

The second post-pilot survey records CBR-R10--CBR-R12 and CBR-R15 in
`wave-2-dispositions.csv` and traces their dependencies in
`wave-2-dependency-report.md`. No new RBN disposition was required: CBR-R11
uses RBN-R7.4 and CBR-R12 uses RBN-R7.6b, both inside the RBN-R7 family
already admitted by the pilot.

IA-R6 preserves four distinct branches under one determinant-$D$ arithmetic
family: coprime-row chord determinants and prime-power resonance; positive
rational chord geometry; contracted rank-one prime-depth rigidity and scalar
integrality; and finite-field one-chord/two-chord coset criteria. The branches
share the Knight unit but do not exchange hypotheses. In particular, row
arithmetic does not imply rational positivity, and contracted integrality
does not imply bridge legality.

All four complete source results are direct canonical corollaries. No RT
decimal recovery lemma is needed because the results are native arithmetic
refinements rather than missing transfer consequences.

## Entry 9: Full-Survey And Unified-Theory Handoff Order

**Status: workflow revised 2026-07-23; no new theorem or computation
promoted.**

The remaining canonicalization will now finish the full dependency-ordered
stable-result survey before requesting another broad theory synthesis.
RT-R9--RT-R15 form the next required wave but will be folded into the common
IA coordinates rather than retained as a detached closure appendix. The later
waves will complete the remaining noncoprime, quantitative, selector,
prime-local, wall, word-floor, historical, diagnostic, and negative
dispositions. Mechanical coverage of the complete stable-label inventory is
the survey gate.

After the canonical theorem spine is complete, a separate
`closure-compatibility-audit.md` will compare the generic exclusions,
equality cases, exceptional configurations, locality scales, and
information-losing projections of every closure-relevant theorem. The audit
will ask whether the surviving exceptions can coexist on one nonconstant
legal representative. It will not use empirical observations as proof
dependencies.

Only then will a self-contained theory packet ask for an open-ended unified
compression or linkage of the obstructive forces. The prompt will not
prescribe interval peel, a preferred functional, or an output architecture.
Complex computation will be forbidden, though the theory agent may propose
small discriminating computations with explicit falsification targets.
RT-C21 and other new structural probes remain gated until that return is
audited.

## Entry 10: Frozen Stable-Label Inventory Baseline

**Status: inventory baseline established 2026-07-23; theorem coverage
incomplete.**

The blocking survey is frozen at commit `29a30c5`. The generated
`stable-result-inventory.csv` classifies every coded heading in the IA theorem
and empirical results files plus the AB minimax and cycle-bounds foundations
imported by IA. At this baseline it contains 305 disposition-bearing theorem
labels, seven family containers, and 22 empirical-result labels. The pilot
and waves 1--2 dispose 60 theorem labels, leaving 245. There are no unparsed
coded candidates or duplicate normalized theorem labels.

The inventory distinguishes theorem dispositions from containers and
empirical findings, and normalizes locally scoped CRF, closure-gap, ABC Layer
1, and WFE empirical labels without changing their source headings. Later
theorem additions require a named delta wave rather than silently moving the
baseline.

Parallel manuscript drafting is explicitly allowed during the blocking
survey only when every change remains under
`docs/research/integer-admissibility/manuscript/`. Manuscript work does not
alter the frozen inventory and may not update theorem sources, the result
index, consolidation artifacts, strategy/state files, tools, tests, or data.

## Entry 11: RT Closure Wave 3 Audit

**Status: thirteen-label disposition audit complete 2026-07-23; canonical
IA-R7 statement pending.**

Wave 3 audits RT-R9.1--RT-R9.4, RT-R10--RT-R12, RT-R13.1--RT-R13.4, RT-R14,
and RT-R15. RT-R9 and RT-R13 remain non-disposition family containers. The
wave is dependency closed against already reviewed RT-R6, RT-R8, CRF-R6,
CBR-R4, and IA-R4 foundations, apart from RT-R11's exact finite certificate
and RT-R13.4's explicitly imported basin corollary.

The proposed IA-R7 architecture separates sheet work and decoding,
multiscale interval cost, legal seam quantization and finite dynamics, the
finite RT-R11 boundary, and the proved RT-R15.1--RT-R15.5 peel identity. Its
open positive-integral absorption claim is excluded from the results spine
and recorded only as IA-CJ1 in the separate canonical conjectures registry.
Every row also records provisional compatibility metadata so the later audit
can compare sharp binary cuts, proper powers, nonzero seam classes,
finite-graph cycles, and the proved bounded peel-debt alphabet without
rereading the source proofs.

## Entry 12: Wave 3 Reciprocal Minimality Audit

**Status: complete 2026-07-23; no IA-R7 label admitted.**

The reciprocal audit compared every RT-R9--RT-R15 theorem-level statement
against IA-R1--IA-R6 and rejected the provisional IA-R7 grouping as
organizational rather than semantic. The noncoprime potential, seam,
quantization, envelope, lift, and finite-map chain extends IA-R3. RT-R10's
radius-one dyadic/ternary specialization is already present, while its
arbitrary-positive-coefficient all-radius theorem is a direct verified
extension of IA-R4 rather than a new family. The exact finite RT-R11 theorem
and proved RT-R15 peel identity remain named companions; IA-CJ1 remains
outside the results spine.

No additional decimal RT connector is needed: the apparent cross-family
steps are already proved in IA-R2.9, RT-R9.1, RT-R12, RT-R13, and RT-R10.
Canonical drafting must stop and add a source-series connector if recovery of
any complete source statement later exposes an unstated implication.

## Entry 13: Wave 3 Canonical Absorption

**Status: complete 2026-07-23.**

The verified Wave 3 chain is now absorbed without creating IA-R7. IA-R3
contains the integral sheet potential, quantized work, boundary chord,
short decoder, lifted seam, legal four-quantum alternative, exact envelope,
positive lift ceiling, early divergence, and deterministic finite-map
statements. IA-R4 contains RT-R10's arbitrary-positive-coefficient all-radius
interval hull. RT-R11 and the proved RT-R15.1--RT-R15.5 core remain named
companions with their exact finite and positivity boundaries.

The canonical source map now runs through Wave 3. No conjectural absorption
claim was admitted, and IA-R7 remains unused.

## Entry 14: Noncoprime CRF Wave 4 Audit

**Status: three new dispositions and a four-result minimality audit complete
2026-07-23; canonical absorption pending.**

The remaining explicit noncoprime CRF slice is CRF-R42, CRF-R46, CRF-R49,
and CRF-R53, with already admitted CRF-R48 as the shared structured-block
dependency. CRF-R49 already had a pilot disposition deferred on CRF-R46, so
Wave 4 adds only the other three records and closes that existing dependency.
All four belong in IA-R3; no new canonical family or decimal source connector
is justified. The audit preserves the distinction between the exact
singleton and repeated-background exclusions and the merely necessary
universal cofactor and cyclotomic component gates.

## Entry 15: Wave 4 Canonical Absorption

**Status: complete 2026-07-23.**

IA-R3 now contains the CRF-R46 universal cofactor gate, the CRF-R42 exact
noncoprime singleton exclusion, the CRF-R49 proper-subset repeated-background
exclusion, and the CRF-R53 cyclotomic component and two-defect scalar gates.
The CRF-R49 pilot row is dependency closed and now points to IA-R3.31.
CRF-R46 and CRF-R53 remain explicitly necessary conditions rather than
general exclusions.

## Entry 16: Rank-Zero And Singleton Wave 5 Audit

**Status: eighteen-label dependency and minimality audit complete 2026-07-23;
IA-R7 drafting pending.**

Wave 5 closes AB-R5--AB-R8, CC-R11, CB-R8, CRF-F5--CRF-F7, CRF-R34,
CRF-R37--CRF-R41, and CRF-R43--CRF-R45 against the already admitted
noncoprime singleton exclusion IA-R3.30. The reciprocal audit finds a genuine
new canonical family: rank-zero and all-row singleton exclusion are not
implied by IA-R1--IA-R6 plus a natural connector. Proposed IA-R7 must retain
the necessary-filter status of the Knight polynomial and resultant steps and
the imported-basin condition on the complete coprime and all-row exclusions.

## Entry 17: Canonical Presentation Boundary And Independent-Code Audit

**Status: policy and IA-code allocation complete 2026-07-24; theorem drafting
and provenance removal pending.**

The canonical file currently duplicates provenance through companion
registers and its source-map table. The new governing boundary moves those
relations to one generated crosswalk. Every live verified statement that is
not wholly absorbed or a proved corollary now requires its own IA code;
historical-only results retain their source codes in a separate reference
file.

The unified audit covers 94 disposed theorem labels and finds 21 live
independent results. IA-R8--IA-R28 are allocated to those statements in
dependency order, while IA-R7 remains allocated to Wave 5 rank-zero and
singleton exclusion. No reviewed result through Wave 5 is historical-only.
The empirical population remains deferred to a separate second pass after
the theoretical canonical set is complete.

## Entry 18: Grouped Dependency-Ordered Numbering Policy

**Status: accepted 2026-07-24; Entry 17's provisional IA-R7--IA-R28
allocations withdrawn before theorem admission.**

Canonical numbering now follows the completed semantic and dependency map
rather than the order in which sources were reviewed. A top-level `IA-Rk`
will name one cohesive theorem family or one genuinely standalone theorem;
independently citable members of a family will use `IA-Rk.x`. Families and
children will be topologically ordered from foundations and basic
translations toward dependent geometry, arithmetic, and exclusions.

The 21 reviewed live independent statements remain in an unnumbered flat
promotion map with provisional family affinity, dependency tier, and
prerequisites. Wave 5's rank-zero and singleton-exclusion family likewise
uses the semantic token `family:rank-zero-singleton-exclusion`. No IA-R7 or
later number is reserved while 211 theoretical labels remain unresolved.

The existing `IA-Rk.x` display-equation tags conflict with the decimal result
namespace. Before decimal theorem codes are admitted, equation tags will move
mechanically to `IA-EQk.x` and all references will be checked. This policy
change does not alter any proved statement, existing IA-R1--IA-R6 label, or
source disposition.

## Entry 19: Sparse-Cap Complexity And Exclusion Wave 6

**Status: six-label dependency and minimality audit complete 2026-07-24;
canonical family unnumbered.**

Wave 6 disposes CRF-R51, CRF-R52, CRF-R54, and RBN-R8--RBN-R10 as one
cohesive `family:sparse-cap-complexity-exclusion` population. It preserves
the exact legal height-one cap construction, general resultant and Mahler
gates, sparse repayment-span inequality, explicit two-logarithm complexity
comparison, and the one- and two-Knight-interval exclusions.

RBN-R8 and RBN-R9 enter the flat independent promotion queue because their
complete unit-coefficient circuit statements apply beyond the cap
specializations. The remaining four source results are direct members of the
same future family. The audit separates RBN-R10's unconditional
$u\ge15{,}430$ row threshold from its Hercher--Barina hypothetical-cycle
specialization and retains the Barina dependence of CRF-R52.

Coverage is now 100 of 305 theoretical labels. No empirical result is used as
a theorem dependency, and no new result number is reserved.

## Entry 20: Green-Floor And Finite-Diagnostic Wave 7

**Status: fourteen-label dependency, minimality, and historical-routing audit
complete 2026-07-24; canonical family unnumbered.**

Wave 7 disposes CRF-R36 and WFE-W1--WFE-W10 as the cohesive
`family:green-floor-geometry`. Reciprocal minimality retains five
independently citable statements: the Green probability partition, arbitrary
block-count theorem, exact canonical Green measure, weighted low-height
localization, and block-to-dyadic compression. WFE-W1--WFE-W4, WFE-W6, and
WFE-W7 are complete strengthened or specialized corollaries within that
family and require no independent canonical code.

The exact finite results CRF-C1, CRF-C2, and CBR-C1 are the first reviewed
historical-only routes. They remain verified and reproducible under their
original codes, but their source statements identify them as implementation
or finite-template diagnostics, later symbolic theorems have overtaken their
live role, and no canonical proof depends on them. They now appear in
`ia-historical-result-reference.md`.

Coverage is 114 of 305 theoretical labels. The flat live independent queue
contains 28 statements, empirical Pass 2 remains deferred, and no new result
number is reserved.

## Entry 21: Affine-Cycle And Cyclic-Lattice Wave 8

**Status: twenty-one-label dependency, overlap, and historical-routing audit
complete 2026-07-24; canonical foundation family unnumbered.**

Wave 8 disposes CC-R1--CC-R10, ML-R1--ML-R8, and CRF-F1--CRF-F3. The live
`family:affine-cycle-foundations` retains three independently citable
statements: exact affine composition, unique rational-cycle realization, and
the complete one-root integer-cycle criterion. Adjacent recurrence, reduced
denominator, sign, primitivity, cyclic-system, and subordinate lattice
statements are direct consequences.

ML-R4, ML-R6, and CRF-F3 are absorbed physical-basis realizations of IA-R1's
single cyclic obstruction quotient and character. CRF-F1--CRF-F2 duplicate
the rational-cycle and integer-criterion foundation in odd-step gap
coordinates. No additional source-series connector is needed.

CC-R9, CC-R10, and ML-R7--ML-R8 join the historical register. The first is a
rational-necklace count, the second is superseded on the live positive-$D$
domain by CC-R11, and the last two concern generalized maps outside Collatz
IA. Coverage is now 135 of 305 theoretical labels, with 31 live independent
statements and seven historical routes. No new result number is reserved.

## Entry 22: Mechanical-Root And Early Bridge Wave 9

**Status: sixteen-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 9 disposes AB-R1--AB-R4, CRF-F4, CRF-R1--CRF-R5, CRF-R7, and
CRF-R9--CRF-R13 against the admitted affine foundation and IA-R2
legal/coarea geometry. The exact loss formula, convexity, support bounds,
loss congruence, isolation wall, and unrestricted rank-one minimum are direct
canonical corollaries. AB-R1--AB-R4 remain subordinate affine/AB-minimax
proof results and require no separate IA code.

Six distinct statements enter the flat promotion map. CRF-F4, CRF-R5,
CRF-R10, and CRF-R11 form the
`family:mechanical-root-bridge-geometry` representative, injectivity,
scaling, and low-token core. CRF-R12 and CRF-R13 attach to
`family:rank-zero-singleton-exclusion` as the exact singleton primitivity and
canonical-rerooting refinements.

Coverage is now 151 of 305 theoretical labels. The live independent queue
contains 37 statements, the historical register remains at seven entries,
and no empirical result or new canonical number is admitted.

Focused validation exposed that the inventory generator still read live
source contents despite carrying a frozen baseline label. Concurrent
post-baseline headings CC-R7a, CC-R7b, and CRF-R6a therefore inflated the
population to 308. The generator now reads both source files and the theorem
index from commit `29a30c5`; coverage is again exactly 151 of the frozen 305.
The three later results remain untouched and are reserved for a named delta
wave after baseline closure.

## Entry 23: Row-Arithmetic And External Length-Bound Wave 10

**Status: ten-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 10 disposes CB-R1--CB-R7 and CB-R9--CB-R11 around the already audited
CB-R8 finite cycle exclusion. The direct
`family:row-arithmetic-finite-bounds` retains strict one-count monotonicity,
the AB analytic envelope, exact continued-fraction certificate, certified
$2^{71}$ threshold, unconditional finite row-floor theorem, and the exact
negative endpoint of the present certificate. CB-R2 and CB-R4 are subordinate
domain and classical-approximation reductions.

CB-R10 and CB-R11 form the distinct
`family:external-cycle-length-bounds`. The former is unconditional and
independent of verified basins; the latter is stronger numerically but
retains the Hercher--Barina imported verification interface. Neither is
absorbed into the direct AB certificate.

Coverage is now 161 of 305 theoretical labels. The live independent queue
contains 45 statements, the historical register remains at seven entries,
and no empirical result or new canonical number is admitted.

## Entry 24: Reciprocal-Band And Local-Norm Wave 11

**Status: ten-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 11 disposes RBN-R1--RBN-R6, RBN-R11, and RBN-R12a--RBN-R12c. The
all-root reciprocal cut and positive sliding closure measure form
`family:reciprocal-cut-closure-geometry`. The tame distinguished-root norm
decomposition, all-prime diagonal/off-diagonal split, and forced-linear-factor
negative boundary form `family:prime-local-norm-arithmetic`.

RBN-R4 receives no independent code: its clean-killer statement is RBN-R5.4
specialized to the $X^u-2$ resultant, and its factor-degree criterion follows
immediately. RBN-R11 joins `family:sparse-cap-complexity-exclusion`, while
RBN-R12a joins `family:integral-repayment`.

RBN-R12b and RBN-R12c form
`family:reciprocal-repayment-representatives`. RBN-R12c remains independent
rather than being called a corollary because the exact cyclotomic resultant
evaluation and uniform legal-domain exclusion are additional verified
content. This preserves the user's rule that every live statement not wholly
subsumed receives canonical coverage.

Coverage is now 171 of 305 theoretical labels. The live independent queue
contains 54 statements, the historical register remains at seven entries,
and no empirical result or new canonical number is admitted.

## Entry 25: Selector Core And Canonical-Root Low-Entry Wave 12

**Status: thirteen-label dependency and minimality audit complete
2026-07-24; canonical families unnumbered.**

Wave 12 disposes SP-R1--SP-R12 and CRF-F8. The
`family:parity-cylinder-shadow` compression retains SP-R1's exact triangular
address recurrence and SP-R5's global shadow/integral-lift decomposition.
SP-R2--SP-R4 are complete representative and affine corollaries.

CRF-F8 forms `family:canonical-root-low-entry`: it imports the explicit Rhin
bound directly, strengthens SP-R9 from minimum-root supply to the canonical
maximum-walk root, and adds the pinned long-suffix entrance. SP-R9 therefore
needs no second independent code.

SP-R6--SP-R8 are exact but subordinate centered-damage corollaries. SP-R12
retains independent local shifted-margin content with its transition-table
and scale hypotheses visible. SP-R11 is a local affine-composition
corollary. SP-R10 is routed to historical reference because it is only an
exhaustive partition of the frozen L1B proof search and proves no restriction
on any branch.

Coverage is now 184 of 305 theoretical labels. The live independent queue
contains 58 statements, the historical register contains eight entries, and
no empirical result or new canonical number is admitted.

## Entry 26: Selector Alignment And Dyadic-Deficit Wave 13

**Status: twelve-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 13 disposes SP-R13--SP-R23 and SP-N1.
`family:selector-alignment-arithmetic` retains SP-R13's exact one-residue
emptiness equivalence and SP-R17's corrected Beatty expansion. SP-R14--SP-R16
are successive floor-phase specializations; SP-R18 and SP-N1 are direct
SP-R17 corollaries; and SP-R19 is an elementary denominator/phase
equivalence.

`family:dyadic-deficit-arithmetic` retains SP-R20's one-candidate Hensel
reduction and SP-R22's dyadic subgroup/discrete-log classification. SP-R21
is the exact no-wrap propagation corollary.

SP-R23 is routed to historical reference. Its sufficient inequality is
valid, but the source records that it closed no tested theorem-scope row, is
not a primary route, and has no live theorem dependency.

Coverage is now 196 of 305 theoretical labels. The live independent queue
contains 62 statements, the historical register contains nine entries, and
no empirical result or new canonical number is admitted.

## Entry 27: Manuscript-Discovered Source Delta

**Status: three-label named delta and two prior-disposition corrections
complete 2026-07-24; strengthened manuscript-local LRX.1 deferred.**

Source commit `f8e2309` adds CC-R7a, CC-R7b, and CRF-R6a. The two CC results
are complete affine-cycle corollaries: the strict $u<n<2u$ cycle strip and
the odd-coordinate least-period criterion. CRF-R6a remains independently
citable because it proves unique maximum-walk rooting on coprime rows, while
CRF-R6 supplies only the legal bridge language.

The same source commit repairs CBR-R5.6 to quantify over sequences with
$u_j\to\infty$ and adds the Laurent-dependent hypothetical-cycle corollary
CBR-R5.7. CBR-R5 remains an independent canonical companion with the external
dependency visible. CBR-R7 retains its corollary disposition under the
correct terminology “positive quotient and strict factor-two ordering.”

The strengthened all-row LRX.1 result remains uncommitted in the manuscript
derivation, so its matching theory-index hunk is deliberately not published
or admitted in this delta.

The named delta raises the theoretical population from 305 to 308. Coverage
is now 199 of 308 labels, with 109 unresolved. The live independent queue
contains 63 statements, the historical register remains at nine entries,
and no empirical result or new canonical number is admitted.

## Entry 28: Terminal-Carry And Finite-Certificate Wave 14

**Status: six-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 14 disposes SP-R24--SP-R29. SP-R24 is the signed-coordinate corollary of
the already audited defect-residue event. In
`family:terminal-carry-dynamics`, SP-R25 is the direct terminal Beatty split,
while SP-R26 and SP-R27 independently retain the exact carry recurrence and
the two-boundary localization with forced extreme suffixes.

SP-R28--SP-R29 form `family:finite-terminal-certificate`. The exact symbolic
graph certificate is retained as the proof mechanism for SP-R29 rather than
as a second independent theorem. SP-R29 retains the exact exclusion of the
19 certified positive-$D$ canonical convergent rows. No conclusion is
extrapolated beyond the declared language, row envelope, state bits, or
certificate bound.

Coverage is now 205 of 308 theoretical labels. The live independent queue
contains 66 statements, the historical register remains at nine entries,
and no empirical result or new canonical number is admitted.

## Entry 29: Selector Endpoint And Reset Wave 15

**Status: eight-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 15 disposes SP-R30--SP-R37. SP-R30--SP-R35 compress into
`family:selector-contact-algebra` as exact affine, interval, and elimination
corollaries. SP-R36 and SP-R37 form `family:selector-reset-geometry` and
retain independent negative-reset and positive-reset bounds with their
floor-loss, transport, and contact hypotheses explicit.

Coverage is now 213 of 308 theoretical labels. The live independent queue
contains 68 statements, the historical register remains at nine entries,
and no empirical result or new canonical number is admitted.

## Entry 30: First-Loss And Contact-Cylinder Wave 16

**Status: six-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 16 disposes CRF-R14--CRF-R19. CRF-R14--CRF-R15 compress into
`family:root-competition-wall` as the exact total-loss decomposition and its
verified-basin corollary. CRF-R16--CRF-R17 form
`family:first-loss-cylinder` and retain the universal first-defect valuation
and exact arithmetic-band/dyadic-cylinder pin.

CRF-R18--CRF-R19 form `family:contact-cut-completion` and retain the unique
pinned-suffix prefix completion together with its localized valuation and
support-rank reduction. Their contact-cut and integer-cycle hypotheses remain
explicit; no global contact-supply conclusion is inferred.

Coverage is now 219 of 308 theoretical labels. The live independent queue
contains 72 statements, the historical register remains at nine entries,
and no empirical result or new canonical number is admitted.

## Entry 31: Dual And Mixed-Radix Rho-Cylinder Wave 17

**Status: seven-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 17 disposes CRF-R20--CRF-R26. CRF-R20--CRF-R23 form
`family:dual-rho-cylinder-address`: CRF-R20, CRF-R22, and CRF-R23 retain the
dual ternary address, exact cross-radix pin, and direct-recurrence precision
boundary, while CRF-R21 is the cap-valid zero-carry corollary.

CRF-R24--CRF-R26 form `family:mixed-radix-rho-cylinder-composition`.
CRF-R24 retains the general cylinder-pair composition law, CRF-R25 compresses
as its no-lift corollary, and CRF-R26 retains the forced cross-determinant
prefix completion with the contact-cut filters intact.

Coverage is now 226 of 308 theoretical labels. The live independent queue
contains 77 statements, the historical register remains at nine entries,
and no empirical result or new canonical number is admitted.

## Entry 32: Christoffel Residual And Support-Budget Wave 18

**Status: six-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 18 disposes CRF-R28--CRF-R33; CRF-R27 is absent from the frozen
population. CRF-R28--CRF-R31 and CRF-R33 form
`family:christoffel-rho-cylinder-residual`. They retain the ordered
cross-determinant recurrence, conditional favorable-node exclusion, the
proved incompatibility of that criterion with the standard-pair trace, and
the surviving residual-confinement and divisibility filters.

CRF-R32 forms `family:cycle-facing-support-budget` and retains the weighted
support inequality and strict rank thresholds under the imported verified
basin. The external premise and the absence of a global residual
divisibility contradiction remain explicit.

Coverage is now 232 of 308 theoretical labels. The live independent queue
contains 83 statements, the historical register remains at nine entries,
and no empirical result or new canonical number is admitted.

## Entry 33: Architectural Boundary And Closure-Gap Wave 19

**Status: five-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

The planned singleton-response pass was unnecessary: CRF-R34--CRF-R46 were
already disposed across the pilot and Waves 4, 5, and 7. Wave 19 instead
disposes the first genuinely unresolved boundary block, CBR-R1 and
CG-R1--CG-R4.

CBR-R1 joins `family:architectural-negative-boundaries` as an infinite legal
singleton counterfamily to two universal all-legal loss bounds. CG-R1
compresses into the stronger SP-R1 parity-cylinder theorem, while
CG-R2--CG-R4 compress into `family:canonical-carry-cocycle` as elementary
representative-level consequences of parity lifting and RE-R1's canonical
carry recurrence.

Coverage is now 237 of 308 theoretical labels. The live independent queue
contains 84 statements, the historical register remains at nine entries,
and no empirical result or new canonical number is admitted.

## Entry 34: Lift-Rigidity And Carry-Compression Wave 20

**Status: seven-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 20 disposes WU-R1--WU-R7. WU-R1 retains the universal integral-lift
gap, while WU-R2 compresses as its orbit-wide quality corollary. WU-R3,
WU-R4, and WU-R6 form `family:canonical-carry-compression`; only WU-R4
requires independent coverage because its exact local representative
alphabet is an explicit input to RT-R5.

WU-R5 forms `family:canonical-root-lift-zero` and retains the explicit
Rhin/AB envelope, lift-zero onsets, and weighted carry balance. WU-R7
compresses into `family:carry-knight-translation` as a linked-data syzygy
that transfers CRF-R47 without adding a modular gate.

Coverage is now 244 of 308 theoretical labels. The live independent queue
contains 87 statements, the historical register remains at nine entries,
and no empirical result or new canonical number is admitted.

## Entry 35: Minimum-Root And Terminal-Overflow Wave 21

**Status: five-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 21 disposes WU-R8--WU-R12. WU-R8 forms
`family:minimum-root-locking` and retains its exact and gcd-sensitive
thresholds. WU-R9 compresses into `family:green-carry-interface` as the exact
dyadically tilted Green measure, without inferring a sign/contact theorem.

WU-R10--WU-R12 form `family:terminal-overflow-geometry`. WU-R10 and WU-R11
retain the quantized lift skew product and the explicit bridge loss forced by
terminal overflow. WU-R12 compresses as their conditional high-return
contrapositive and preserves the prefix-excursion boundary.

Coverage is now 249 of 308 theoretical labels. The live independent queue
contains 90 statements, the historical register remains at nine entries,
and no empirical result or new canonical number is admitted.

## Entry 36: First-Loss And Reciprocal-Contact Wave 22

**Status: eight-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 22 disposes WU-R13--WU-R20 and completes Wall Unification. WU-R13,
WU-R14, and WU-R20 compress as complete CRF-R17/CRF-F8 cylinder
corollaries. WU-R16--WU-R17 remain independent in
`family:first-loss-cylinder-localization` because they add the exact Hensel
window and finite binary-to-ternary progression with the SP-R13
non-identification boundary explicit.

WU-R15 retains the ascent-weighted overflow wall, WU-R18 the exact partial
closure budget and suffix additivity, and WU-R19 the global phasewise
lift-zero/carry-free cycle reduction. None is promoted into a global
exclusion.

Coverage is now 257 of 308 theoretical labels. The live independent queue
contains 95 statements, the historical register remains at nine entries,
and no empirical result or new canonical number is admitted.

## Entry 37: ABC Layer 0 Wave 23

**Status: four-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 23 disposes L0.1--L0.4. L0.1 compresses into the stronger CB-R3 Direct
AB Envelope. L0.2--L0.3 compress into
`family:verified-basin-cycle-exclusion` as local restatements of the imported
Barina implication and its off-critical survivor-strip consequence.

L0.4 is an established workflow handoff rather than a proved mathematical
result. It moves to the historical/diagnostic register under its original
code and is not admitted as a theorem or conjecture.

Coverage is now 261 of 308 theoretical labels. The live independent queue
remains at 95 statements, the historical register contains ten entries, and
no empirical result or new canonical number is admitted.

## Entry 38: ABC Layer 1 Wall And Determinant-Ray Wave 24

**Status: eight-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 24 disposes L1-R0--L1-R7. L1-R0 compresses as the Layer 0 survivor
window corollary. L1-R1--L1-R4 form `family:sturmian-wall-geometry`; L1-R1,
L1-R3, and L1-R4 retain the rotation coding, intrinsic determinant cylinder,
and complete radius-three wall partition, while L1-R2 is their coordinate
translation.

L1-R5--L1-R7 form `family:determinant-ray-geometry`. The determinant-one and
chain-invariance statements compress into their inputs, while L1-R7 retains
the exact positive-defect same-cylinder threshold. The mechanical-word-only
scope and missing cycle-witness transport remain explicit.

Coverage is now 269 of 308 theoretical labels. The live independent queue
contains 99 statements, the historical register remains at ten entries, and
no empirical result or new canonical number is admitted.

## Entry 39: ABC Layer 1 Arrival And Parent-Anchor Wave 25

**Status: five-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 25 disposes L1-R8--L1-R12 and completes Layer 1. L1-R8 compresses as the
Layer 0 deficit/slack corollary. L1-R9 retains the exact determinant-ray
arrival regions, and L1-R10 retains the CF-small bounded-defect and
Diophantine-ray classification.

L1-R11--L1-R12 form `family:parent-anchor-endpoint-interface` and retain the
conditional integer-slack reduction and exact parent-anchor factorization.
Endpoint dominance, universal parent selection, and cycle-witness transport
remain explicit open interfaces rather than imported hypotheses.

Coverage is now 274 of 308 theoretical labels. The live independent queue
contains 103 statements, the historical register remains at ten entries, and
no empirical result or new canonical number is admitted.

## Entry 40: ABC Layer 2 Profile-Response Wave 26

**Status: twelve-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 26 disposes L2-R1--L2-R11, including L2-R4A. L2-R1--L2-R3 compress
into the parent-anchor and affine-cycle foundations. L2-R4 and L2-R4A form
`family:profile-green-response` and retain the cross-row mechanical and
arbitrary same-row exact response theorems.

L2-R6 retains the exact `family:profile-clearance-obstruction`
decomposition. Its tropical, regrouped, repointed, and arbitrary-witness
forms are complete corollaries; observed component signs are excluded.
L2-R9 compresses as affine transport composition. The superseded L2-R5
old-minimizer bound moves to the historical register because L2-R6 and
L2-R11 wholly strengthen it.

Coverage is now 286 of 308 theoretical labels. The live independent queue
contains 106 statements, the historical register contains eleven entries,
and no empirical result or new canonical number is admitted.

## Entry 41: ABC Layer 2 Two-Arc Wave 27

**Status: five-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 27 disposes L2-R12--L2-R16. L2-R12--L2-R15 form
`family:two-arc-green-factorization`; L2-R12 and L2-R13 retain the exact
kernel and conditional good-sign factorization, while L2-R14--L2-R15
compress as product/discrepancy translations. The unproved source-mass
alignment remains outside the canonical theorem graph.

L2-R16 moves to historical provenance because its operational offset makes
the displayed minimizer law circular; the noncircular open formulation is
handled separately at L2-R21.

Coverage is now 291 of 308 theoretical labels. The live independent queue
contains 108 statements, the historical register contains twelve entries,
and no empirical result or new canonical number is admitted.

## Entry 42: ABC Layer 2 Run-Skeleton Wave 28

**Status: nine-label dependency and minimality audit complete 2026-07-24;
canonical families unnumbered.**

Wave 28 disposes L2-R17--L2-R25. L2-R19, L2-R22, and L2-R24 retain the
valley band, positive affine run recurrence, and proved contraction-gap stack
in `family:run-skeleton-minimum`. The surrounding order, interval, and
weighted-walk formulas compress as corollaries. L2-R18's all-phase route is
superseded and moves to historical provenance.

L2-R21 is the first source heading routed with the explicit `Conjectural
only` disposition. Its noncircular reflected-boundary/minimizer target is
IA-CJ2; it enters neither the theorem queue nor the verified historical
register.

Coverage is now 300 of 308 theoretical labels. The live independent queue
contains 111 statements, the historical register contains thirteen entries,
and one source heading is routed exclusively to the conjecture registry.

## Entry 43: ABC Layer 2 Endpoint-Root Wave 29

**Status: final eight-label frozen-baseline dependency and minimality audit
complete 2026-07-24; canonical families unnumbered.**

Wave 29 disposes L2-R26--L2-R33 and completes the frozen theoretical
population. The proved count portion of L2-R26 remains independently
citable, while its rooted Christoffel-coding claim and the open L2-R27 formal
lemma route to IA-CJ3. L2-R28's existence target is superseded by L2-R29;
its surviving reflected-membership claim routes to IA-CJ2.

L2-R29--L2-R33 form `family:endpoint-root-clearance`. They retain the
negative-drift endpoint-root and suffix-clearance theorem, the conditional
finite-window maximin criterion, finite active-pair arithmetic, and the two
conditional Farey/top-cut lemmas. The modular upper-neighbor bound and
parent-anchor congruence remain explicit hypotheses; numerical support is
not promoted.

Coverage is exactly 308 of 308 theoretical labels with zero unresolved
headings. The live independent queue contains 117 statements, the historical
register contains thirteen entries, and three source headings in total route
exclusively to the conjecture registry. The frozen-baseline survey is
complete. LRX.1 remains the named post-baseline blocker before family
clustering, numbering, equation-label migration, or broader restructuring.

## Entry 44: LRX.1 Promotion And Named Delta Reconciliation

**Status: post-baseline theorem promotion complete 2026-07-24;
pre-restructuring blocker cleared.**

The manuscript's all-row zero-bridge exclusion LRX.1 is promoted to the
constrained-$\rho$ results series as CRF-F7.1. The stable theorem proves that
for every $1\le u<n$ with $D>0$, the zero bridge encodes no nontrivial
positive integer cycle, without assuming the displayed word has least
period. The proof reduces the mechanical word to its coprime primitive block,
uses equality of the affine fixed points of a word and its power, and applies
CRF-F7 at least period.

The exact overlap audit classifies CRF-F7.1 as a corollary in
`family:rank-zero-singleton-exclusion`, not as an independent canonical
result. It strengthens the family scope but adds no new proof architecture,
so the independent promotion queue remains at 117 statements. Manuscript
label LRX.1 remains alternative-proof provenance; the manuscript singleton
derivation remains an alternative proof of CRF-R45 and receives no new
result code.

The second named source delta raises the explicit theoretical population from
308 to 309. Coverage is exactly 309 of 309 with zero unresolved headings.
The LRX.1 blocker is cleared, so final semantic clustering,
dependency-ordered numbering, and equation-label migration may begin.

## Entry 45: Low-Rank Sequence Canonical Dispatch

**Status: remaining manuscript low-rank sequence promoted and reconciled
2026-07-24; canonical families unnumbered.**

The manuscript exclusion chains now use stable labels directly. Singleton
primitivity maps to CRF-R12, the noncoprime cofactor exclusion maps to
CRF-R42, and the complete singleton conclusion remains CRF-R45. The
repayment proof is recorded as an alternative derivation of CRF-R45 rather
than a duplicate theorem.

Two reusable intermediate results receive decimal canonical labels inside
the existing sparse-cap-complexity family. RBN-R8.6 is the exact three-term
singleton specialization of the sparse repayment-span obstruction.
RBN-R9.5 combines that specialization with Laurent's explicit bound and
exact threshold monotonicity to exclude coprime singleton rows for
$u>137{,}500{,}000{,}000$.

The named low-rank delta now covers CRF-F7.1, RBN-R8.6, and RBN-R9.5.
The explicit theoretical population rises from 309 to 311, with coverage
exactly 311 of 311 and zero unresolved headings. No new canonical family,
empirical result, or top-level `IA-R*` number is introduced.

## Entry 46: Theorem And Provenance Separation

**Status: canonical-document cleanup complete 2026-07-24; organization and
renumbering remain deferred.**

`ia-canonical-results.md` is now restricted to definitions, exact scope,
proved `IA-R*` statements, and their derivations. Construction history,
source/status material, retained-companion registers, source maps, and the
program-level open boundary move to the unified
`ia-canonical-results-provenance.md` companion. The generated
`canonical-provenance-crosswalk.md` remains the authoritative row-level
forward and reverse map.

The theorem file no longer carries source theorem codes or administrative
survey narrative. Its prose is unwrapped, and a focused cleanliness test
guards the allowed section structure, source-label exclusion, and line
format. The reusable Markdown unwrapping tool preserves fenced blocks,
tables, and list structure.

The low-rank delta is recorded under descriptive filenames rather than an
LRX theorem namespace. CRF-F7.1, RBN-R8.6, and RBN-R9.5 remain the stable
source labels, the inventory remains exactly 311 of 311, and CRF-R45 remains
the sole complete singleton exclusion theorem with the repayment/Laurent
route recorded only as an alternative proof.

## Entry 47: Independent Result Organization Pass

**Status: first complete unnumbered clustering pass recorded 2026-07-24;
family-boundary and reciprocal-minimality review next.**

The 117-result independent promotion queue is organized without assigning
`IA-R*` numbers. Its 58 audited provisional semantic families map exactly
once into thirteen dependency-ordered review clusters. The organization
separates affine foundations; obstruction and representative data; legal
boundary, repayment, and sheets; mechanical-root and Green geometry; four
parallel geometric/arithmetic refinement clusters; selector arithmetic;
closure and overflow; Layer 2 profile/run geometry; row/cycle bounds; and a
terminal architectural-boundary register.

The clusters are review units, not asserted theorem families. The next pass
must compare each cluster against IA-R1--IA-R6, split incohesive groups,
prove any genuine compression, and rerun reciprocal minimality before codes
are assigned. The canonical symbol glossary is intentionally deferred until
that complete unnumbered spine is fixed.

## Entry 48: Band 7A RT Attachment Audit

**Status: carry/lift/overflow/seam attachment audit complete 2026-07-24; the
same audit remains required for every other organization band.**

The original thirteen-result closure/carry/overflow bin splits under direct
comparison with RT-R5 and RT-R9--RT-R15. WU-R1, WU-R4, and WU-R10 attach to
the IA-R2 representative-transfer side as retained physical lift/carry
children. CRF-F8, WU-R5, WU-R11, WU-R15, and WU-R19 form a downstream
cycle-facing low-entry/overflow specialization. RT-R11 and the proved RT-R15
core remain named IA-R3 companions. WU-R16--WU-R18 route instead to
cycle-facing cylinder localization.

No new top-level family, result number, or consolidation-only bridge is
introduced. No source-series decimal connector is presently needed. The
organization workflow now makes ten attachment-audit passes explicit:
Bands 1--6, 7A, 7B, 8, and 9.

## Entry 49: Band 1 Affine Foundation Subsumption

**Status: Band 1 complete 2026-07-24; three independent candidates removed
by complete attachment to IA-R1.**

CC-R1, CC-R3, and CC-R5 are wholly recovered by expanding IA-R1 to state its
physical affine specialization before the general transfer and sheet
realizations. IA-R1 interval contraction with
$A_j=2$, $B_j=3^{w_j}$, and $q_j=w_j$ gives the exact translation numerator
$\rho(w)$. Full-period closure gives the unique rational profile, while the
physical obstruction criterion and divided branch recurrence give one-root
integer admissibility with the prescribed parities.

All three source labels therefore map directly to IA-R1 and require no
independent `IA-R1.x` codes. CC-R2 and CC-R4 remain direct proof steps. No
new top-level family or source-series connector is introduced. This pass
fixes the governing compactness rule: descriptive clauses do not become
decimal canonical results unless verified content survives complete
full-statement subsumption.

## Entry 50: Band 2 Obstruction And Representative Subsumption

**Status: Band 2 complete 2026-07-24; five independent candidates removed by
complete attachment to IA-R1 and IA-R2.**

RE-R1, RE-R2, RE-R4, and RE-R6 become complete clauses of expanded IA-R1.
They supply the physical obstruction and carry classes, integral triangular
monodromy splitting, the coprime Knight ideal and finite-support relation
lattices, and the exact class-realization diagram with its
class-versus-representative boundary. These are realizations and scope of the
same cyclic obstruction theorem, not separate canonical families.

RT-R5 becomes the carry-completed representative clause of expanded IA-R2.
Its exact boundary square and its sign, support, locality, and weighted-carry
scope remain explicit. No source-series connector or independent decimal
code is required. Bands 1 and 2 have now wholly subsumed eight of the 117
initial independent candidates.

## Entry 51: Band 2 Strict-Reduction Correction

**Status: Band 2 corrected 2026-07-24; clean addressability restored for
three logically unreduced results.**

The first Band 2 pass conflated common-family placement with logical
subsumption. Under the corrected standard, RE-R2 and RE-R6 are genuinely
subsumed by IA-R1's obstruction equivalence and class-level unification.
RE-R1 retains its bounded canonical carry representative, RE-R4 retains its
finite-support relation lattices and legality boundary, and RT-R5 retains
its carry-completed representative square with sign, support, locality, and
weighted-carry data. Those three results attach to IA-R1 or IA-R2 but remain
independently addressable family members.

No new top-level family is required. The governing rule is now explicit:
canonical compression requires an actual implication, equivalence, or
generalization recovering the full source statement. Merely collecting
related statements inside a larger theorem is not subsumption.

## Entry 52: Band 3 Repayment And Sheet Placement

**Status: Band 3 complete 2026-07-24; twelve addressable IA-R2/IA-R3 family
members retained and one exact exclusion routed to Band 5.**

WU-R1, WU-R4, WU-R10, CBR-R2, and CBR-R3 retain quantitative lift,
representative carry, boundary reconstruction, legality, valuation, nested
layer, and coarea content under IA-R2. CRF-R48, CBR-R4--CBR-R6, RBN-R12a,
RBN-R12b, and RBN-R12d retain legal block, positive repayment, complexity,
energy, reciprocal, and folded-operator content under IA-R3. Each becomes a
later decimal family member rather than another top-level family.

RBN-R12c remains addressable but routes to the Band 5 exclusion audit. No
Band 3 theorem is wholly subsumed, no new top-level family is introduced,
and no source-series connector is needed.

## Entry 53: Band 4 Mechanical-Root And Green Placement

**Status: Band 4 complete 2026-07-24; one definition absorbed and twelve
addressable IA-R2 family members retained.**

CRF-F4's maximum-walk root and deterministic plateau tie-break move into
IA-R2's canonical representative definitions and need no theorem code.
RBN-R1--RBN-R2, CRF-R5, CRF-R6a, CRF-R10--CRF-R11, CRF-R36, WU-R8, and
WFE-W5/W8--W10 retain exact reciprocal-cut, root-uniqueness, loss,
low-rank, locking, Green-measure, localization, and plateau content as later
IA-R2 decimal results.

The audit checks the apparent CRF-R36/WFE-W8 strengthening directly: WFE-W8
uses CRF-R36 but does not recover its probability partition or singleton
response formulas, while CRF-R36 does not give WFE-W8's general bridge and
gcd-sensitive atom bounds. No new top-level family or source-series
connector is required.

## Entry 54: Band 5 Refinement Family Split

**Status: Band 5 complete 2026-07-24; 37 scheduled results retained, one
deferred exclusion placed, and three genuinely new families admitted.**

The five low-height span and pin results remain addressable under IA-R5.
RBN-R3, RBN-R5, and RBN-R6 remain addressable under IA-R6, while CRF-R12,
CRF-R13, CRF-R16, CRF-R17, and CRF-R32 remain addressable under IA-R2.
Each contains verified content beyond its master; none is removed merely
because IA-R5 imports it in a proof or a downstream cylinder argument uses
it.

The general sparse-boundary scope of CBR-R8, RBN-R8, RBN-R9, and RBN-R11
requires a boundary-complexity/exclusion family distinct from the
height-two IA-R5 master. The deferred exact cyclotomic exclusion RBN-R12c
joins that family as a separately addressable exceptional result.
RBN-R8.6 and RBN-R9.5 remain direct corollaries of RBN-R8 and RBN-R9 and
therefore require no extra codes.

Twelve contact, dual-address, composition, and residual results form a
mixed-radix $\rho$-cylinder/Christoffel family. Eight Layer 1 results form a
separate Sturmian determinant family because their invariant is the slope
defect $Jn-Pu$, not the fixed-point cross determinant used in the
Christoffel chain. Band 5 therefore preserves twenty-four new queue members
in three new families and resolves RBN-R12c as a twenty-fifth placement.

## Entry 55: Band 6 Selector And Terminal Family Split

**Status: Band 6 complete 2026-07-24; twelve addressable results retained
and two new top-level families admitted.**

SP-R1 and SP-R5 attach to the mixed-radix $\rho$-cylinder/Christoffel
family. Their triangular bit recurrence, zero-tail criterion, global shadow,
and nonnegative integral lift are not implied by CRF-R24's cylinder-pair
composition, but they use the same entrance-address object and do not
justify another top-level family.

SP-R13, SP-R17, SP-R20, SP-R22, SP-R26, SP-R27, and SP-R29 form a new
selector/terminal arithmetic family. The fixed-depth Hensel candidate
reduction and the fixed-candidate discrete-log classification remain
separate addressable results. The terminal recurrence likewise does not
subsume the boundary-pair localization. SP-R29 preserves only its exact
nineteen-row computer-assisted certificate scope.

SP-R12, SP-R36, and SP-R37 form a separate centered-damage/reset family.
They use affine contact profiles and last-mismatch signed-kernel geometry
rather than dyadic selector residues. Their local transition,
floor-loss, and transport hypotheses remain explicit, and no missing global
selector lift is promoted.

## Entry 56: Band 7B Profile, Run, And Endpoint Placement

**Status: Band 7B complete 2026-07-24; fourteen addressable results retained
and one new top-level family admitted.**

L2-R4, L2-R4A, L2-R6, L2-R12, and L2-R13 attach to IA-R2 as distinct
Green/profile results. The same-row and cross-row response theorems have
different domains, the clearance decomposition adds minimizer switching and
drift, and the unconditional moving-kernel factorization is not subsumed by
the good-sign conditional two-mass theorem.

L2-R26 attaches to the Sturmian determinant family only through its exact
AB support-gap counts and density. The source's open balance, Christoffel,
and rooted-coding continuation remains outside the canonical result.

L2-R19, L2-R22, L2-R24, and L2-R29--L2-R33 form a cohesive
run-skeleton/endpoint-clearance family. The first three reduce positive
profile minima to an affine run recurrence and cyclic contraction gap. The
last five supply endpoint-root existence, maximin clearance, finite
lower-approximant arithmetic, conditional Farey saturation, and the exact
parent-anchor top-cut interface. Good-sign alignment, row-uniform
upper-neighbor bounds, and external reflected-cut premises are not promoted.

## Entry 57: Band 8 Cylinder And Bound Placement

**Status: Band 8 complete 2026-07-24; nine addressable results retained and
two narrower theorems genuinely subsumed.**

WU-R16--WU-R18 attach to the mixed-radix $\rho$-cylinder family. They retain
the Hensel continuation window, binary-to-ternary progression, exact partial
closure comparison, and reciprocal budget interface while leaving the six
selector-coordinate matches and suffix numerator-language problem open.

CB-R1, CB-R3, CB-R5, CB-R7, and CB-R9 form a direct AB row-floor family.
CB-R6 needs no code because CB-R7 proves its identical inequality on the
strictly larger domain including $n=2,3$. CB-R11 remains a standalone
external cycle-length theorem. Its proved $n>2.179\cdot10^{11}$ conclusion
has the same cycle hypotheses as CB-R10 and strictly implies CB-R10's weaker
$n>17{,}087{,}915$ conclusion, so CB-R10 remains provenance and an
alternative proof route rather than another canonical theorem.

## Entry 58: Band 7A Final Cross-Band Placement

**Status: Band 7A final placement complete 2026-07-24; seven addressable
results retained and no new top-level family admitted.**

After the Band 4 mechanical-root, Band 6 parity-cylinder, and Band 8
continuation-cylinder audits, CRF-F8 belongs to the mixed-radix
$\rho$-cylinder family through its canonical-root lift zero, triangular
zero tail, and exact suffix residue.

WU-R5, WU-R11, WU-R15, and WU-R19 attach to IA-R2. They retain respectively
the full-cap onset and weighted carry balance, terminal-overflow bridge loss,
the ascent-weighted sharpening, and the final phasewise carry-free
reduction. WU-R15 does not subsume WU-R11's more general overflow theorem,
and WU-R19 does not force the bridge to vanish.

RT-R11 and RT-R15 attach to IA-R3 as finite and symbolic repayment/closure
companions. RT-R11 retains only its exact certificate domain, while RT-R15
retains the positive peel identity and bounded debt but not conjectural
positivity-preserving absorption.

## Entry 59: Band 9 Architectural Boundaries

**Status: Band 9 and the ten-pass attachment audit complete 2026-07-25; two
standalone negative results retained.**

CBR-R1 remains a standalone infinite symbolic counterfamily. Its exact legal
singletons force the two proposed normalized loss-versus-complexity ratios
to zero, but the theorem makes no integer-admissibility or cycle claim.

CBR-C2 remains a separate standalone computer-assisted theorem. Its exact
5,874-residual certificate gives finite legal low-height counterexamples to
the universal span--pin target, including 22 negative actual-orientation
gaps. It is not an empirical trend and is not routed to the later empirical
pass, but its finite certificate and lack of an integer-admissibility claim
remain explicit.

The two results do not share hypotheses, conclusions, or a proof mechanism,
so no architectural-boundary family is manufactured. The complete ten-pass
map now gives final dispositions to all 117 initial candidates: 109 remain
addressable and eight require no independent canonical code.

## Entry 60: Final Family DAG And Topological Order

**Status: Complete 2026-07-25; sixteen unnumbered top-level nodes and an
exact child order cover all 109 addressable results.**

The completed disposition map yields six stable IA families, seven new
families, and three standalone theorems. The machine-readable topology
records exact child counts, proved interfamily edges, dependency depths, and
a stable-core-compatible topological order without reserving IA-R7 or later.
The generated child topology then orders every independently citable result
within its final family by the reviewed dependency tier and frozen source-map
position. The latter is only a deterministic tie-break and does not create
unsupported theorem edges.

The established core is IA-R1 to IA-R2 and IA-R3, with IA-R1 also feeding
the generic IA-R4 circuit family; IA-R3 and IA-R4 meet at IA-R5, and IA-R5
feeds the contracted prime-depth portion of IA-R6. The new families attach
only through proved interfaces.

Three missing connectors are preserved as deliberate non-edges: the open
Layer 1-to-Layer 2 rooted coding, the missing centered-damage global selector
lift, and WU-R17's unresolved first-loss-cylinder/selector-coordinate
identification. The direct row-floor family likewise has no edge to the
imported Hercher--Barina cycle-length theorem.

The IA-R1--IA-R6 boundaries survive reconsideration. In particular, general
sparse complexity remains outside low-height IA-R5, and the cylinder,
Sturmian, selector, centered-damage, run-skeleton, and direct row-floor
objects remain genuinely distinct. The next operation is the canonical
symbol glossary and symbol-collision audit.

## Entry 61: Canonical Symbol Glossary And Collision Audit

**Status: Reopened 2026-07-25; the first glossary draft exposed a larger
collision set requiring distinct-base evaluation.**

The new IA canonical glossary records shared row scope, coordinate order,
stable IA-R1--IA-R6 objects, and persistent objects owned by the seven new
families and three standalones. Historical aliases and source provenance stay
outside the glossary.

The audit found that the existing project glossary already resolved the
largest row-ratio, row-excess, height, determinant, and span-pin collisions,
but the planned spine still needed an explicit separation of mechanical wall
positions, run valleys, and triangular quotients. Canonical prose therefore
uses $q_j^{\mathrm{wall}}$, $q_i^{\mathrm{run}}$, and
$q_j^{\mathrm{tri}}$. It likewise separates scalar $\gamma$, bold
$\boldsymbol\gamma$, and run multipliers
$\Gamma_i^{\mathrm{run}}$.

Generic coefficient, index, interval, and proof-parameter letters remain
available only as locally defined roles. This avoids manufacturing decorated
global notation for variables that do not persist while preventing local
uses from silently acquiring canonical identity.

The first repair used semantic superscripts too freely for unrelated objects.
That is insufficient in dense canonical algebra. The exact 109 retained
source sections were therefore scanned, and a separate collision audit now
evaluates descriptive operators, fresh glyphs, established scripted forms,
and alternate terminology. Equation-label migration remains blocked until
that replacement set is complete.

## Entry 62: Dedicated Symbol-Strategy Ledger

**Status: Opened 2026-07-25; strategy recording separated from migration.**

Canonical notation design now has its own append-only ledger,
`canonical-symbol-work.md`. This keeps accepted semantic decisions stable
while preventing a notation discussion from silently editing theorem files,
source results, equation labels, or the project-wide glossary.

The first accepted decision reserves $\mathbf g=(g_t)_t$ for the foundational
temporal zero-gap word and retains $\upsilon_j$ as the physical lift
coordinate. The historical closure gap is redundant:
$g_j^{\mathrm{old}}=-2\upsilon_j$. It remains a provenance alias rather than
a third canonical state variable.

The next recorded decisions will address the transfer element, the
transfer/Green operator family, and the Knight subgroup. Canonical migration
remains deferred until that first-order collision set closes.

## Entry 63: Transfer-Factor Symbol Strategy

**Status: Accepted 2026-07-25; migration deferred.**

The dedicated symbol ledger now reserves $f_d$ for the distinguished
transfer-factor element and $\mathfrak f_d=(f_d)$ for its principal ideal.
The multiplication operator remains provisional until the transfer/Green
operator family is reconciled.

To make the base genuinely exclusive, later canonical migration will rename
the local modulus polynomial $f=Y^u-2$ as $P_2(Y)$, the local defect
polynomial $f(Y)$ as $\delta(Y)$, and the translation numerators $F(L)$ and
$F_i(\mathbf g)$ into the $\rho$-family. Source result files remain
unchanged.

## Entry 64: Binary Live And Historical Family Split

**Status: Accepted and initial organization complete 2026-07-26; 62 live
addressable results and 47 historical addressable results.**

IA-R1--IA-R6 are closed live families for this pass. Older results already
attached to those families are not reopened. Direct AB row-floor bounds,
boundary complexity and exclusion, and the external positive-cycle length
bound also remain live because they directly support meaningful row
conditioning or exclusion.

Seven terminal or currently noncontributing families move to the historical
side: mixed-radix rho cylinders and Christoffel residuals, Sturmian
determinant geometry, centered-damage/reset geometry,
run-skeleton/endpoint-clearance geometry, selector/terminal arithmetic, the
universal-loss counterfamily, and the span-pin counterexample certificate.
Their results remain true at their exact source scopes and may return to live
status if a later proved theorem imports them into an active exclusion or
conditioning chain.

The machine-readable family topology now carries a binary
`canonical_status`, and the generated 109-child topology inherits it without
exceptions. The exact count is nine live nodes with 62 children and seven
historical nodes with 47 children. The initial
`iah-family-register.md` preserves the seven semantic groups and all original
source labels while deferring numeric `IAH-R*` labels.

Canonical symbol restructuring is now limited to the nine live nodes. The
draft canonical symbol glossary has been narrowed accordingly; historical
families retain source-local notation. Entries 1--19 of the dedicated symbol
ledger remain on the live side of the cutoff, so no accepted symbol decision
is discarded.

## Entry 65: Provenance Crosswalk Reconciliation

**Status: Complete 2026-07-26; the generated crosswalk now enforces the
attachment and binary-role decisions.**

The crosswalk generator now joins the complete disposition population to the
accepted attachment-decision table and the generated child topology. It
requires all 117 originally independent results to have an attachment
decision and all 109 surviving addressable results to have exactly one child
topology row.

The reconciled promotion views distinguish 62 live `IA-R*` candidates, 47
proved results routed to the seven semantic `IAH` families, and 8 results
that require no independent code after full-statement subsumption. The
source-level historical-reference and conjecture routes remain separate;
they are not counted in the 47-result `IAH` register.

The generated document now owns the current role target for every surviving
independent result, an explicit post-attachment subsumption register, and an
explicit `IAH` family-routing register. Tests compare the rendered crosswalk
to the tracked artifact and require exact agreement with the child topology
and historical register, preventing the old 117-result queue from silently
reappearing.

## Entry 66: Live Symbol Proposal Prepared For Review

**Status: Complete 2026-07-26; symbol adoption review pending.**

The accepted live-only notation decisions are now collected in
`proposed-live-canonical-symbols.md` as an object-definition-first review
document. It covers the 62 live results and excludes the 47 `IAH` results.
The document separates proposed persistent notation, standard expressions
that intentionally receive no alias, historical migration aliases, and
review-needed items.

The coverage audit found a residual live-core review set: triangular
monodromy, lifted determinant height, the coprime Laurent section, sheet
potential and carries, reduced-block obstruction-code rooting, and the
contracted span matrix/numerator pair. They remain visible review debts
rather than being assigned by unreviewed inference.

Tracking documents now reflect that the transfer/Green and Knight-subgroup
collisions are closed. The old glossary is labeled a stale pre-adoption
draft, and the collision audit is labeled a retained problem inventory.
Theorem prose, source files, equation labels, and result numbers remain
unchanged until the proposal is reviewed.

## Entry 67: First Symbol-Proposal Review

**Status: Incorporated 2026-07-26; broader review remains open.**

The review proposal now uses
$\Delta_{\mathrm{mech}}^{\mathrm{root}}$ for the rooted mechanical loss,
defines the temporal-to-Knight residue $r_t=[tz]_u$ before coefficient
extraction, uses $\#\operatorname{Src}(Q)$ without an `nsrc` alias, and
repairs the longest cyclic-interval definition with delimiter-safe LaTeX.
The exact rationale and migration aliases are recorded in symbol-work Entry
22.

## Entry 68: Canonical Symbol Admission Threshold

**Status: Accepted 2026-07-26; residual names demoted to family-local scope.**

Global canonical notation is now limited to foundational shared objects and
objects referenced across multiple live canonical result families. The
remaining monodromy, lifted-height/Laurent, sheet-potential/code, and
contracted-circuit names each live within exactly one IA-R family and
therefore do not require global glossary reservations.

The superlevel $h$ remains a theorem-local threshold index. The derived
identity $nt-uj_t=r_t+uL_t$ is written directly in IA-R2 rather than receiving
a renamed lifted-height symbol. Symbol-work Entry 23 records the complete
family-local classification and the two remaining IA-R3 migration checks.

## Entry 69: IA-R3 Sheet Conventions Closed

**Status: Accepted 2026-07-26; theorem migration remains deferred.**

The sheet potential is now treated as an affine gauge class with anchored and
minimum-normalized `Pot` representatives rather than receiving another base
glyph. Its cyclic gradient $\mathbf c^{\mathrm{sh}}$ is the primary
gauge-invariant carry object.

Reduced blocks use the exact rooted extraction
$L_t^{[s]}=L_{su_0+t}$, inherit sheet zero and forward orientation from the
full bridge, and are never independently rerooted or reversed. The
sheet-code definition now uses the corresponding reduced rooted mechanical
loss modulo $D_{\mathrm{red}}$. Symbol-work Entry 24 and the review proposal
contain the exact definitions.

## Entry 70: Second Symbol Review Routed To Active TODO

**Status: Complete 2026-07-26; remediation work remains open.**

The second external review is preserved as an evaluated active checklist in
`canonical-symbol-review-todo.md`. The checklist separates accepted
definitional repairs from mathematical orientation/indexing audits,
readability decisions, live-object coverage, and the final glossary-promotion
gate.

The proposal is now explicitly labeled architecturally ready but not
migration-ready. No theorem, source result, equation label, result number, or
canonical glossary content was migrated during this evaluation.

## Entry 71: Canonical Symbol Review A1 Closed

**Status: Complete 2026-07-26; A2 is next.**

The live symbol proposal now defines the twisted sheet Knight ring and the exact temporal-to-sheet transform before any ring transfer or Green operator uses them. It distinguishes the coprime ambient ring $\mathscr K_1$ from the finite arithmetic quotient $\mathscr K_{n,u}\cong\mathscr K_1/(f_1)$.

The foundational IA-R1 obstruction and carry classes were also restored, with the canonical carry vector explicitly separated from its lift-independent cokernel class. No source theorem or canonical glossary was migrated.

## Entry 72: Canonical Symbol Review A2 Closed

**Status: Complete 2026-07-26; A3 is next.**

The polynomial-coordinate namespace is now fixed as $X$ for coprime repayment, $Y$ for reduced Knight coordinates, and $S$ for sheets. The sheet-defect polynomial uses inverse sheet powers because the CRF character is evaluated at $\mathsf U/\mathsf V$, the inverse of the root selected by the outer factor $\mathsf U S-\mathsf V$.

The sheet boundary was also repaired to use a neutral element $\xi$ and its full typed complex. No source theorem or canonical glossary was migrated.

## Entry 73: Canonical Symbol Review A3 Closed

**Status: Complete 2026-07-26; A4 is next.**

The proposal now treats every reduced sheet block $L^{[s]}$ as a rooted path with $u_0+1$ displayed values and repeated zero endpoints. Its first $u_0$ values form the cyclic vector consumed by operators, coefficient arrays, maxima, and sums; the terminal zero records closure and concatenation only.

The full bridge determines sheet zero, the local temporal root, and forward orientation. Independent block rerooting, reversal, and necklace identification remain prohibited. No source theorem or canonical glossary was migrated.

## Entry 74: Canonical Symbol Review A4 Closed

**Status: Complete 2026-07-26; A5 is next.**

The exact inner--outer cofactor factorization is now defined before use. Its three integral factors remain IA-R3-local because the audit found no cofactor use in IA-R1 or another live canonical family.

The proposal distinguishes these integral Green numerators from rational inverse operators. Unused global names for the ring and outer transported inverses were removed in favor of the explicit expressions $D^{-1}m_W$ and $D^{-1}m_{W_{\mathrm{out}}}$. No source theorem or canonical glossary was migrated.

## Entry 75: Canonical Symbol Review A5 Closed

**Status: Complete 2026-07-26; A6 is next.**

The proposal now separates the global Knight unit, its prime-power image, its finite-field reduction, and the two exact tame-prime Hensel lifts. Distinguished Knight depth is defined using an intrinsic capped valuation on $\mathbb Z/p^e\mathbb Z$, so it is meaningful at every prime power dividing $D$ and never evaluates a polynomial at a finite-field element.

The tame hypothesis $p\nmid un$ is confined to the off-distinguished-root resultant decomposition, where it guarantees the separate dyadic and ternary Hensel lifts. No source theorem or canonical glossary was migrated.

## Entry 76: Canonical Symbol Review A6 Closed

**Status: Complete 2026-07-26; A7 is next.**

The proposal now gives exact coefficient-extraction maps for the dyadic and ternary repayment representatives. Its contracted-span amplitude uses the Knight coordinate $r_i^\star=[zt_i^\star]_u$ selected by the occupied temporal source, matching CBR-R9.

The previously undefined temporal component notation was removed. Any temporal repayment array must now be introduced through an explicit reindexing of the Knight-coordinate coefficient vector. No source theorem or canonical glossary was migrated.

## Entry 77: Canonical Symbol Review A7 Closed

**Status: Complete 2026-07-26; A8 is next.**

The affine sheet-potential class remains unnamed and IA-R3-local. Its anchored and minimum-normalized representatives now define the common carry vector through an explicit equality of cyclic gradients, which states gauge independence directly.

The proposal no longer uses the undeclared generic sheet-potential operator. No source theorem or canonical glossary was migrated.

## Entry 78: Canonical Symbol Review A8 Closed

**Status: Complete 2026-07-26; migration-blocker group A is closed.**

The cap rerooting now includes a one-interval orientation checksum and explicit comparisons to every live CRF/RBN cap convention. The contracted pin substitution is also displayed, confirming that the edge defect uses $\ell_{i+1}$ while the shifted correction coefficient uses $\ell_{i+2}$.

This closes A1--A8 of the symbol-review TODO. No source theorem or canonical glossary was migrated.

## Entry 79: Canonical Symbol Review B1 Closed

**Status: Complete 2026-07-26; B2 is next.**

The principal transfer ideal has no independent live or cross-family role, so its persistent alias was removed. Standard principal-ideal notation $(f_d)$ will be used directly, and no replacement alias was introduced.

No source theorem or canonical glossary was migrated.

## Entry 80: Canonical Symbol Review B2 Closed

**Status: Complete 2026-07-26; B3 is next.**

The unused repayment-ring aliases were removed in favor of the direct quotient expressions $\mathbb Z[X]/(P_2)$ and $\mathbb Z[X]/(P_3)$. The proposal now states explicitly that the dyadic Green map inverts $f_1$, whereas the ternary Green map inverts $P_2$ and therefore carries a minus sign.

No source theorem or canonical glossary was migrated.

## Entry 81: Canonical Symbol Review B3 Closed

**Status: Complete 2026-07-26; B4 is next.**

The descriptive weighted-lattice notation $\operatorname{Lat}(L)$ is retained. The ordered zero sets also remain $\mathcal Z_3(Q)$ and $\mathcal Z_2(Q)$ because their subscripts identify the power-of-three and power-of-two repayment recurrences governing their zero-run bounds.

No source theorem or canonical glossary was migrated.

## Entry 82: Canonical Symbol Review B3 Partially Reopened

**Status: Open 2026-07-26; weighted lattice settled, zero-set names pending.**

User review agrees with the external assessment that $\mathcal Z_3,\mathcal Z_2$ remain opaque. The preferred revised names are $\mathcal Z_{\mathrm K}$ and $\mathcal Z_{\mathrm{dual}}$, with descriptive `Zero` operators retained as a more verbose alternative.

B4 does not begin until this B3 naming choice is closed. No proposal notation, source theorem, or canonical glossary was migrated during the reopening.

## Entry 83: Canonical Symbol Review B3 Reclosed

**Status: Complete 2026-07-26; B4 is next.**

The user accepted $\mathcal Z_{\mathrm K}(Q)$ and $\mathcal Z_{\mathrm{dual}}(Q)$ for the two ordered coefficient-zero sets. Their longest cyclic zero runs use the common derived functional $\ell_\circ$.

The recurrence bases remain explicit in theorem prose. No source theorem or canonical glossary was migrated.

## Entry 84: Canonical Symbol Review B4 Closed

**Status: Complete 2026-07-26; B5 is next.**

The reduced sheet loss now uses the same row-parametric functional $\Delta_{\mathrm{mech}}^{\mathrm{root}}$ as the full row. The reduced-row arguments are implicit when $(n_0,u_0)$ is the only declared row and explicit only when multiple rows are in scope.

The separate reduced-loss decoration was removed, and the sheet-code definition was updated. No source theorem or canonical glossary was migrated.

## Entry 85: Canonical Symbol Review B5 Closed

**Status: Complete 2026-07-26; definitional-simplification group B is closed.**

The proposal now distinguishes least-nonnegative scalar residues, centered scalar representatives, polynomial reductions, and coefficient extraction. The even-modulus centered tie uses the positive endpoint, matching the existing computational convention; the live sheet decoder itself has odd modulus.

This closes B1--B5. No source theorem or canonical glossary was migrated.

## Entry 86: Canonical Symbol Review C1 Closed

**Status: Complete 2026-07-26; C2 is next.**

The proposal now fixes the zero-gap off-by-one convention through the exact identity $j_{t+1}-j_t=g_t+1$. The temporal gap $g_t$ counts only the zero steps following an odd phase; the associated physical odd-to-odd segment has length $g_t+1$.

The explicit boundary case $g_t=0$ gives consecutive odd phases and physical segment length $1$. No source theorem or canonical glossary was migrated.

## Entry 87: Canonical Symbol Review C2 Object Checks And C3 Closed

**Status: Complete 2026-07-26; only the final 62-result coverage table remains in C2.**

The carry trace retains physical $\kappa_j$ and compressed $\widehat\kappa_t$ as global live objects and keeps both distinct from the carry class $\mathfrak c(w)$. The exact block cylinder pair survives only as an RBN-R1 family-local interface, with the historical $\mathcal C(W)=(R(W),H(W))$ form excluded from migration.

The theorem-local radii $b_-,b_+$ are retained provisionally because their current defining scope contains no competing ternary coefficient family $b_i$. The completed A1--A8 and B1--B5 prerequisite is also marked closed. No source theorem or canonical glossary was migrated.

## Entry 88: Canonical Symbol Coverage Gate Closed

**Status: Complete 2026-07-26; structural proposal reordering is next.**

The completed live coverage matrix reconciles exactly against all 62 live source rows and their role targets. It classifies persistent notation through closed global and family-local dictionaries and records theorem-local/explicit and historical-only dispositions without importing any of the 47 `IAH` results.

The audit found and repaired one stale family scope: $\mathcal C_{\mathrm{span}}$ crosses IA-R5 and IA-R6 and is therefore a global shared interface, while its adjugate numerator vector and scalar elimination numerator remain IA-R6-local.

The proposal is now definitionally migration-ready. No source theorem, canonical glossary, equation label, or result number was migrated.

## Entry 89: Canonical Symbol Proposal In Final Review Order

**Status: Complete 2026-07-26; awaiting final user review before glossary promotion.**

The review proposal now has exactly the accepted fifteen top-level sections. Mixed word/transfer material was separated, ambient rings and $\Psi_d$ precede transfer elements and operators, and the remaining blocks follow their mathematical dependencies through the migration checklist.

The reorder preserved the completed 62-result coverage dispositions and all accepted definitions. No source theorem, canonical glossary, equation label, or result number was migrated.

## Entry 90: Canonical Symbol Proposal Promotion Gate Passed

**Status: Complete 2026-07-26; glossary promotion is next.**

The final review cleanup is complete. The CRF-R48 orientation checksum confirms the inverse sheet polynomial in the accepted outer coordinate, reserved indices now match their declared coordinate roles, and the sheet boundary complex is explicitly split exact.

Minor typing and scope clarifications define $\mathbf v(L)$, root $\rho(L)$ explicitly, identify the sheet defect vector, and restate reduced-row scope. The proposal is promotion-ready. No source theorem, canonical glossary, equation label, or result number was migrated.

## Entry 91: Canonical Glossary Promoted And Family Draft Boundary Fixed

**Status: Complete 2026-07-26; exact symbol replacement mapping is next.**

The approved 62-result live notation system now replaces the stale pre-adoption draft in `ia-canonical-symbol-glossary.md`. The promoted registry preserves the reviewed dependency order, exact definitions, coordinate and residue conventions, global-versus-family-local admission rule, and explicit no-symbol decisions. Historical spellings remain only as migration notes; no source theorem text, equation label, or result number was changed.

New canonical theorem work will be drafted in one contained results file per live family under `canonical-results-consolidation/family-drafts/`. The six closed families retain `IA-R1`--`IA-R6` in their filenames; the direct row-floor, boundary-complexity, and external-length nodes remain semantically named until final numbering. Integration into `ia-canonical-results.md` is deferred to a separate explicit pass after the family files stabilize.

## Entry 92: Live Layout And Numbering Proposal Opened

**Status: Proposed 2026-07-26; awaiting user review before number reservation.**

The proposed modular layout preserves the six proved master families and assigns the three remaining live nodes in induced live order: `IA-R7` for direct row-floor bounds, `IA-R8` for boundary complexity and exclusion, and `IA-R9` for the standalone external positive-cycle length bound.

Every retained theorem in the two new cohesive families receives a decimal code, `IA-R7.1`--`IA-R7.5` and `IA-R8.1`--`IA-R8.5`; no artificial umbrella theorem is created. The external bound receives bare `IA-R9` because it is genuinely standalone. Existing-family decimals follow the frozen `family_child_order` without re-sorting.

The proposal also makes equation migration precede decimal theorem labels. No code is reserved and no theorem text is changed until review accepts the layout.

## Entry 93: Existing `R` Result-Component Labels Retained

**Status: Proposed 2026-07-26; supersedes Entry 92's `IA-EQ` migration step.**

User review rejected a separate `EQ` namespace as an unnecessary and semantically narrow relabeling. Repository audit confirms that the existing `IA-Rk.x` tags identify citable theorem components of many forms, including inequalities, recurrences, congruences, and structural statements, rather than equations in a narrow equality-only sense.

The revised proposal preserves every existing `IA-R1.1`--`IA-R6.19` tag, including alphabetic refinements, and appends the 51 promoted children of the six stable families after their highest occupied integer suffix. The resulting proposed ranges are `IA-R1.7`--`IA-R1.8`, `IA-R2.12`--`IA-R2.43`, `IA-R3.34`--`IA-R3.42`, no new `IA-R4` children, `IA-R5.13`--`IA-R5.17`, and `IA-R6.20`--`IA-R6.22`. The proposed `IA-R7.1`--`IA-R8.5` and standalone `IA-R9` allocation is unchanged.

Before reservation, a mechanical audit must freeze the existing occupied ranges and verify all references. No existing label, new code, or theorem text is changed by this proposal.

## Entry 94: Uniform `.0` Result Convention Accepted

**Status: Complete 2026-07-26; exact 62-row numbering map is next.**

User review accepted the nine-family layout with one final normalization: bare `IA-Rk` names only the family namespace, and every addressed result uses `IA-Rk.q`. The six existing masters become `IA-R1.0`--`IA-R6.0`; the first actual results of the two new cohesive families become `IA-R7.0` and `IA-R8.0`; and the standalone external theorem becomes `IA-R9.0`.

No artificial master is introduced for `IA-R7` or `IA-R8`. Their remaining results run through `.4`. Existing `.1` and later component labels in `IA-R1`--`IA-R6` remain unchanged, and the appended promotion ranges from Entry 93 remain unchanged.

This decision fixes the live layout and numbering policy. Assigning the `.0` labels in theorem text and generating the exact 62-row source map remain separate implementation steps.

## Entry 95: Exact Live Numbering Map Generated

**Status: Complete 2026-07-26; exact symbol replacement mapping is next.**

The generated `canonical-live-numbering.csv` assigns one unique canonical code to each of the 62 live promotion rows. It implements the accepted appended ranges for `IA-R1`--`IA-R6`, `IA-R7.0`--`IA-R7.4`, `IA-R8.0`--`IA-R8.4`, and standalone `IA-R9.0`.

The generator first audits `ia-canonical-results.md`. It verifies 106 unique existing result-component tags, complete integer ranges through the accepted family boundaries, the exact eight alphabetic refinements, and resolution of every in-file decimal `IA-Rk.x` reference. It refuses to render if those occupied ranges drift.

Focused tests verify deterministic generation, exact 62-result live coverage, unique codes and sources, family counts and ranges, and the accepted new-family endpoints. The monolithic theorem file remains unchanged; `.0` master labels will be applied only in the controlled family drafts.

## Entry 96: IA-R1 Family Draft Converted And Audited

**Status: Complete 2026-07-26; IA-R2 is next.**

The first contained family file, `family-drafts/ia-r1-cyclic-transfer-and-obstruction-results.md`, now uses the canonical glossary directly. No intermediate replacement table was created. Source result files and the monolithic canonical file remain unchanged for side-by-side comparison.

IA-R1.0 retains the cyclic interval, complementary-arc, Smith, twisted-sheet intertwining, quotient, and Bézout-pair-independence statements with canonical transfer notation. IA-R1.7 retains the all-root obstruction and bounded carry representative, the exact rational and integer-cycle criteria absorbed from the affine-cycle series, the explicit cokernel character, and the integral triangular-monodromy realization absorbed from RE-R2. IA-R1.8 retains the exact coprime quotient, Laurent ideal test, finite relation lattice, and legal-inverse boundary.

The audit checks the full IA-R1 source closure rather than only the two promoted children. It also removes the retired transfer, Green, Laurent-section, and relation-map spellings, preserves all six existing component tags, introduces the accepted IA-R1.0 master label, and records the representative-information boundary summarized by RE-R6.

## Entry 97: IA-R4 Family Draft Converted And Audited

**Status: Complete 2026-07-26; IA-R2 and IA-R3 remain independently in progress.**

The contained family file
`family-drafts/ia-r4-positive-circuits-and-pin-descent-results.md` now
converts the complete positive-circuit and finite pin-descent package to the
accepted canonical notation. Source result files and the monolithic canonical
file remain unchanged for side-by-side comparison.

IA-R4.0 retains the adjacent CRT descent, exact residual caps and determinant,
iterated positive-budget chain, positive affine digit conjugacy, signed
zero-defect-block costs, two-sided window pins, and the arbitrary-radius
interval-transfer hull from RT-R7, RT-R7.7--RT-R7.9, and RT-R10. All nineteen
existing IA-R4 component tags remain unchanged, with the accepted IA-R4.0
master label added.

The canonical contracted-span specialization preserves
CBR-R16.1--CBR-R17.6 under their source hypotheses. It uses
$t_i^\star,r_i^\star,\ell_i,n_i^{\mathrm{sp}}$,
$\mu_i^{\mathrm{pin}}$, $\tau_i^{\mathrm{pin}}$,
$\delta_i^{\mathrm{pin}}$, the canonical span and lift costs, the pin-base
budget gap, and the certified first-lift lower estimate. The comparison audit
checks the contracted-edge orientation, the $q_{t_{i+1}^\star}$ source
index, the adjacent modulus
$2^{n_{i-1}^{\mathrm{sp}}}3^{\ell_{i+1}}$, and the shifted correction
coefficient $3^{\ell_{i+2}}$. It also preserves the exact algorithmic
boundary: finite descent and sufficient cost exclusions do not prove
universal pin-perfectness, a row-uniform determining radius, or global
cycle exclusion.

## Entry 98: IA-R7 Family Draft Converted And Audited

**Status: Complete 2026-07-26; IA-R2--IA-R3 and IA-R5--IA-R6 remain
independently in progress.**

The contained family file
`family-drafts/ia-r7-direct-row-floor-bounds-results.md` now converts the
complete five-result direct row-floor family to the accepted canonical
notation. Source result files and the monolithic canonical file remain
unchanged for side-by-side comparison.

IA-R7.0 retains CB-R1's strict one-count monotonicity and top-row reduction.
IA-R7.1 retains CB-R3's direct AB envelope with the canonical mechanical
floor and normalized row excess. IA-R7.2 retains CB-R5's exact rational
continued-fraction certificate, including its reproducibility paths.
IA-R7.3 retains CB-R7's finite top-row theorem and makes the subsumed CB-R2,
CB-R4, and CB-R6 steps explicit in its proof. IA-R7.4 retains CB-R9's exact
next-semiconvergent boundary without turning certificate failure into a
lower bound for the true mechanical floor.

The comparison audit checks all five numbered source dispositions, the AB-R8
minimax import, the top-row AB-strip hypotheses, the exceptional initial
rows, the strict rational threshold margin, and the exact limitation at the
next semiconvergent. Family-local symbols are used only for top-row and
certificate data; the persistent row floor, slope, and normalized excess use
the promoted glossary. The focused exact-certificate tests pass. The family
boundary keeps the unconditional finite row-floor theorem separate from any
verified-basin cycle exclusion and from the independent IA-R9 external
length bound.

## Entry 99: IA-R3 Family Draft Converted And Audited

**Status: Complete 2026-07-26; IA-R5--IA-R6 remain independently in progress,
and IA-R9 remains unopened.**

The contained family file
`family-drafts/ia-r3-integral-repayment-and-sheets-results.md` now converts
the full integral-repayment and noncoprime-sheet family to the accepted
canonical notation. Source result files, the monolithic canonical file, and
the independently edited IA-R2 draft remain unchanged.

IA-R3.0 preserves the occupied IA-R3.1--IA-R3.33 component range: exact
inner--outer cofactor repayment, compatible sheet boundaries, the
augmentation/cofactor extension, coprime integral repayment, sheet
potentials and decoding, lifted-cylinder seams, legal carry quantization,
the finite lifted-cylinder map, and the universal cofactor and cyclotomic
gates. The nine accepted companions appear in live order as IA-R3.34--
IA-R3.42, retaining CRF-R48, CBR-R4--CBR-R6, RBN-R12a, RBN-R12b,
RBN-R12d, RT-R11, and the proved RT-R15 peel identity.

The comparison audit preserves every hypothesis ladder: positivity and
least-period support are not inferred from abstract repayment; the
plateau-rank statement retains its sequence quantifiers and Laurent import;
the two-wall sign restrictions remain cap-specific; the ordinary
noncoprime folded operator is kept distinct from the full sheet quotient;
and RT-R11 remains computer-assisted only on its exact 187-row height-two
domain with its durable certificate. The RT-R15 absorption claim remains an
explicit conjectural non-result. All inherited component tags occur exactly
once, the canonical math-format check passes, local links resolve, and the
family boundary does not claim general legal realizability or cycle
exclusion.

## Entry 100: IA-R2 Family Draft Converted And Audited

**Status: Complete 2026-07-26; IA-R5--IA-R6 remain independently in progress and IA-R9 remains unopened.**

The contained family file `family-drafts/ia-r2-legal-transfer-boundary-and-green-results.md` now converts the complete legal-transfer, boundary, and Green-geometry family to the accepted canonical notation. Source result files and the monolithic canonical file remain unchanged for side-by-side comparison.

IA-R2.0 retains the exact bridge language, integral physical-to-odd gap elimination, weighted lattice $\operatorname{Lat}(L)$, mechanical gauge and Green layer cake, coprime Laurent section, split sheet boundary, coprime Knight boundary, noncoprime sheet derivative, and rooted-loss coarea package. IA-R2.12--IA-R2.43 retain the 32 accepted representatives in live dependency order: first-defect valuation; lift-gap, profile-response, carry-transfer, reciprocal-cut, and sliding-closure geometry; canonical rooting, injective rooted loss, arithmetic-band and carry dynamics; full boundary/coarea refinements; mechanical scaling, interval syndromes, block count, Green measure, localization, and plateau compression; singleton structure; lift-zero and overflow walls; Layer-2 clearance and two-arc response; the conditional weighted-support budget; and global phasewise carry elimination.

The comparison audit found one genuine scope defect in the historical CRF-R16 presentation: its displayed floor-minus-one valuation uses binary mechanical increments, although its heading reads as all-row. The canonical theorem repairs this without weakening the result. For every nonzero legal bridge it proves

```math
v_2
\left(
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
\right)
=
j_{t_*},
```

and only in the binary-increment strip specializes this to $\lfloor t_*n/u\rfloor-1$. The dependent arithmetic-band and rank-two syndrome statements retain the strip hypothesis. A later explicit source-migration pass should reconcile the historical CRF-R16 wording; this contained conversion does not edit the source theorem.

The symbol audit removes the retired zero-gap, transfer, Green, rooted-loss, boundary, profile, cylinder, and geometric-sum spellings. It also enforces typed physical, temporal, Knight, and sheet indices; reserves $Q$ for source and boundary polynomials; uses descriptive family-local operators where no global glyph is warranted; and keeps conditional basin and cycle-facing hypotheses visible. All 33 addressed IA-R2 headings are unique and ordered as IA-R2.0 and IA-R2.12--IA-R2.43.

## Entry 101: IA-R8 Family Draft Converted And Audited

**Status: Complete 2026-07-26; IA-R5--IA-R6 remain independently in progress,
and IA-R9 remains unopened.**

The contained family file
`family-drafts/ia-r8-boundary-complexity-and-exclusion-results.md` now
converts the complete five-result boundary-complexity and exclusion family
to the accepted canonical notation. Source result files and the monolithic
canonical file remain unchanged for side-by-side comparison.

IA-R8.0 retains CBR-R8's unit-free row-uniform support-height complexity
theorem and imports the canonical all-gap packing interface from IA-R3.36.
IA-R8.1 retains RBN-R8's coefficientwise-unit sparse repayment obstruction,
its dual odd-coefficient form, and the legal-singleton specialization.
IA-R8.2 retains the Laurent and Gouillon row bounds, height-one support
consequence, and explicit coprime singleton exclusion above
$u=137{,}500{,}000{,}000$. IA-R8.3 retains RBN-R11's unconditional endpoint
compression and exact jump valuations while keeping its cost alternative
conditional on coefficientwise $3$-adic units. IA-R8.4 retains RBN-R12c's
exact $\Phi_{10}$ resultant table and all-row exclusion of the legal
$J=\{1,3\}$ cap.

The comparison audit checks the coprime positive-$D$ IA strip, least-period
scope, the distinction between unit-free and coefficientwise-unit
conclusions, both ordered coefficient-zero sets, all Laurent/Gouillon
constants, the singleton threshold monotonicity proof, the wrapped endpoint
jump, and the congruence elimination of the cyclotomic resultant cases.
Historical repayment, boundary, support-count, coefficient-height, and
zero-run aliases are removed in favor of the promoted glossary. The
canonical math-format check passes, and the family boundary does not infer a
general sparse reduction, noncoprime exclusion, bounded-height exclusion, or
global cycle exclusion.

## Entry 102: IA-R6 Family Draft Converted And Audited

**Status: Complete 2026-07-26; IA-R5 remains independently in progress and
IA-R9 remains unopened.**

The contained family file
`family-drafts/ia-r6-chord-resonance-and-prime-depth-results.md` now
converts the complete chord-resonance and prime-depth arithmetic family to
the accepted canonical notation. Source result files and the monolithic
canonical file remain unchanged for side-by-side comparison.

IA-R6.0 preserves the occupied IA-R6.1--IA-R6.19 component range: coprime
row chord determinants and full prime-power resonance, positive rational
inverse-boundary chord geometry, low-height contracted rank-one kernels and
scalar integrality, and exact finite-field one-chord and two-chord coset
criteria. The three accepted companions appear as IA-R6.20--IA-R6.22,
retaining RBN-R3's tame distinguished-root norm decomposition, RBN-R5's
all-prime diagonal/off-diagonal factorization and tame degree budget, and
RBN-R6's negative boundary for an unmodified least-factor row gate.

The comparison audit repairs two scope defects in the monolithic
presentation without changing the governing source results. The contracted
depth statement is now explicitly restricted to the source-linked CBR-R9
span circuit rather than an arbitrary cyclic system, with the exact
contracted-to-Green numerator reconstruction displayed. The small-chord
specializations now mention $D_k^{\mathrm{ch}}$ only when $1\le k<u$, so
the positive-$D$ row with $u=3$ no longer invokes undefined
$D_3^{\mathrm{ch}}$ or $D_4^{\mathrm{ch}}$.

The symbol audit distinguishes global, prime-power, and finite-field Knight
units; uses the canonical boundary, repayment, chord, span, depth, and
resultant families; and keeps the adjugate numerator, scalar elimination
numerator, gcd factors, and degree counters local to IA-R6. Every inherited
component tag occurs exactly once, the canonical math-format check passes,
the accepted IA-R6.20--IA-R6.22 numbering test passes, and the family
boundary preserves the rational-positivity, repayment-integrality,
contracted-legality, wild-prime, low-cardinality-coset, and row-gate
limitations.

## Entry 103: IA-R5 Family Draft Converted And Audited

**Status: Complete 2026-07-27; IA-R9 remains unopened.**

The contained family file
`family-drafts/ia-r5-low-height-span-and-localization-results.md` converts the
complete low-height span-circuit and closest-row family to the accepted
canonical notation. Source result files and the monolithic canonical file
remain unchanged for side-by-side comparison.

IA-R5.0 preserves the occupied IA-R5.1--IA-R5.12 component range: exact
low-height recurrence, positivity, span contraction, Smith form, mixed-radix
pins, the positive span-area budget, closest-row localization, local grammar,
and locality bounds. IA-R5.13--IA-R5.17 retain the five accepted companions:
low-height normal forms and exact reverse reconstruction, span-area
rearrangement, CRT amplitude floors and neutral-segment restrictions, the
baseline span/divisibility cost, and the three-level area--pin incidence
bound.

The comparison audit keeps the coprime positive-$D$, least-period,
integer-admissible, height-at-most-two hypotheses visible; does not infer
positivity from the contracted circuit alone; and exports only the exact
integral span matrix to IA-R6. Every addressed heading has an allowed proved
status, the source links resolve, and the family boundary preserves the
pin-perfect, row-uniform-radius, high-rank-sign, and cycle-exclusion debts.

## Entry 104: IA-R9 Closed And Nine-Family Draft Layer Audited

**Status: Complete 2026-07-27; all nine live canonical family drafts are
converted and comparison-audited.**

The contained file
`family-drafts/ia-r9-external-cycle-length-bound-results.md` now gives the
one-result IA-R9 family. IA-R9.0 states Hercher's exact Corollary 29 premise
and odd-member conclusion, imports Bařina's published strict verification
domain below $2^{71}$, checks
$3\cdot2^{69}<2^{71}$, and derives

```math
u>1.375\cdot10^{11},
\qquad
n>u\log_2 3>2.179\cdot10^{11}.
```

It remains explicitly independent of the IA-R7 direct row-floor certificate
and the internal transfer framework. CB-R10 remains numerically subsumed and
receives no second IA-R9 code.

The final draft-layer audit covers all nine files. It finds 68 unique
addressed result headings, including IA-R1.0--IA-R9.0, and resolves every one
of the 62 accepted live-numbering rows. Every result section has an allowed
proved status, all math fences are balanced, local links resolve, the
canonical math-format check passes, and the focused numbering suite passes.
The audit also normalizes IA-R6.21's prose status to the required `Proved`
class without changing its hypotheses or conclusion.
