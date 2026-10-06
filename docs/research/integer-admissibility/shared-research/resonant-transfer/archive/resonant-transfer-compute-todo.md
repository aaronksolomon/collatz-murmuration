# Resonant Transfer Compute TODO

Status: active scoped compute backlog  
Reviewed: 2026-07-22

This list evaluates the tractable computations proposed in the four received
theory packets against RT-R1--RT-R7 and the current repository artifacts.  It
also adds the smallest computations now made meaningful by the audited
framework.  It is a workspace backlog, not a change to IA-04 or the root
project TODO.

Every accepted probe must follow the repository streaming, checkpoint,
detached-`screen`, raw-artifact, and summary rules.  No item below is a search
for Collatz cycles.  Each asks a finite structural question and must retain
counterexamples and exact definitions.

## 1. Disposition Of Packet Proposals

| Packet proposal | Disposition | Reason after RT-R1--RT-R7 |
|---|---|---|
| Symbolic commuting-square audit | Closed as research compute | RT-R2 and RT-R5 prove the exact intertwining and carry-completed square. Small examples belong in regression tests for a reusable implementation, not in a new empirical claim. |
| Matrix conjugation and Smith audit | Closed as research compute | RT-R2 proves the conjugacy, cyclic quotient, and Smith form for every row. |
| Integral sheet-gluing Smith index | Closed in its original form | RT-R4 and RT-R6 identify the saturated two-boundary complex and the complete augmentation--cofactor extension, including wild nonsplitting. |
| Pin-perfect local automaton | Viable after an exact state specification | This directly targets the zero-depth residual of RT-R7 and the open pin-perfect rigidity theorem. |
| Outer work versus pin defects | Reformulate | The two sheet boundaries are signed and do not carry independent positive cones. A blind least-positive or sum-of-squares search would test the wrong object. |
| Legal carry graph | Viable after a legal reduced-block enumerator exists | RT-R6 proves that closed walks are the correct unrestricted algebraic object; legality is now the only substantive restriction. |
| Isodefect collision audit | Viable and should be folded into the legal carry graph | Decorations by cylinder and extension data test exactly what scalar defect forgets. |
| Elementary carry realizability | Viable and should be folded into the legal carry graph | Adjacent mixed-radix carries are the primitive algebraic exceptions in RT-R6. |
| Wild moment depth | Viable as a derived view of the same noncoprime census | It should not be a separate broad probe; compute the finite jet data only on selected wild rows. |
| Representative-lift image | Viable as the principal output of the noncoprime census | RT-R6 proves unrestricted surjectivity, so the meaningful question is the image of legal decorated representatives. |
| Block-defect identification | High-value exact normalization task | The expected relation between $(S-1)\mathcal V_L^{(d)}$ and CRF-R48--CRF-R53 has not been promoted and is the cleanest bridge between the new sheet coordinates and existing noncoprime results. |
| Coupled pin-lift census | Deferred and reformulated | Independent least-positive CRT sections for $Q_Y$ and $Q_S$ are not justified because both components are signed. A typed signed affine feasibility problem is needed first. |
| Outer-circuit localization | Viable after sheet normalization and noncoprime source construction | It directly tests sign, support, and valuation information before cyclotomic projection. |
| Extract the two radius-two survivor motifs | Immediately viable | All exact inputs already exist in the completed CBR pin artifacts. |
| Test the next upper convergent $(485,306)$ | Viable as a targeted motif-realizability test | Existing Layer 1 exact artifacts cover the row, but the task must transport only the identified local motifs rather than launch another broad panel. |
| Pin-perfect transition graph | Viable after state specification | This is the same core task as the transverse packet's pin-perfect automaton. |
| Rational local-potential certificate | Viable only after the automaton is built | Feasibility gives a checkable certificate; infeasibility must return an exact negative cycle. |

## 2. Immediate Reuse Of Existing Coprime Artifacts

### RT-C1 — Exact radius-two killer motifs

- [x] Add a derived motif-extraction pass
  for the two first-lift survivors, base ordinals 2770 and 2841 on $(65,41)$.
- [x] For every center where radius two first strengthens the forced amplitude,
  emit the exact local tuple

  ```math
  (A_i,B_i,d_i,d_{i+1},A_{i+1}d_i+B_id_{i+1}),
  ```

  the forward and backward CRT residues and moduli, local heights, span data,
  Knight orientation, and exact change in the gap polynomial.
- [x] Canonicalize motifs by the declared local tuple and test intersection
  across the two survivors.  No fully decorated strengthened key is shared;
  this rules out only a one-key explanation at the chosen local resolution.

Inputs:
[`cbr_pin_lift_20260720_survivors.jsonl`](../../../../working_data/central_bridge/cbr_pin_lift_20260720_survivors.jsonl)
and
[`cbr_low_height_structure_20260720_circuits.jsonl`](../../../../working_data/central_bridge/cbr_low_height_structure_20260720_circuits.jsonl).

Falsification target: the claim that one common signed radius-two motif explains
both survivors.  Different canonical motifs favor a finite-state potential
over a single local lemma.

Status: **completed first pass; 72 centers retained, with 28 and 29 strengthened
centers in the two survivors and no shared fully decorated strengthened key.**

### RT-C2 — Full RT-R7 descent traces on the existing residual

- [x] Implement the literal iterative CRT descent of RT-R7, retaining every
  source, digit, modulus, remaining cap, and budget update.
- [x] Run it on all 5,874
  records as a consistency pass.
- [x] Report the first rejection level and reason.
  cumulative budget, inconsistent overlapping singleton, or nonzero terminal
  source.
- [x] Distinguish exact RT-R7 descent depth from the existing radius-$r$
  sufficient gap sign; they are related but not identical quantities.

Result: every record has a negative initial correction cap because the source
population was already selected as positive rational, not integral, repayment.
The pass is a successful consistency check but is tautological for
no-acceptance and supplies no meaningful descent-depth evidence.  A future
descent probe needs a theorem-defined candidate source language not already
known to be nonintegral.

Status: **closed on the current population; redesign required before rerun.**

## 3. Pin-Language Classification Front

### RT-C3 — Exact pin-perfect state specification

- [ ] Before coding a graph, write the finite state schema in the work ledger:
  closest-row mechanical factor, adjacent heights, contracted span pair,
  boundary source, least CRT amplitude data, and the overlap fields required
  to glue two windows.
- [ ] Prove that equality of overlap fields is sufficient for legal local
  concatenation; sampled co-occurrence alone is not a transition rule.
- [ ] State the row dependence explicitly.  A fixed-row graph is finite; a
  uniform graph needs a symbolic parameter or a proved finite grammar quotient.

Priority: **P0 theory/specification gate.**

### RT-C4 — Pin-perfect automaton and neutral-cycle classification

- [ ] Build the graph from the RT-C3 schema and retain only transitions with
  zero pin defect.
- [ ] Compute strongly connected components and exact directed cycles.
- [ ] Classify each cycle as a proper repetition, the known height-two neutral
  motif, a grammar violation, or a new neutral component.
- [ ] Emit exact cycle certificates, not only counts.

Falsification target: every pin-perfect cycle is repeated or assembled from
the already known neutral motif.  Any new component is a theory-relevant
counterexample.

Priority: **P1 after RT-C3.**

### RT-C5 — Rational local-potential certificate

- [ ] On the block-compressed radius-two graph, assign the exact oriented
  charge and solve for a rational vertex potential.
- [ ] If feasible, clear denominators and emit an integer certificate checked
  edge by edge.
- [ ] If infeasible, emit an exact negative directed cycle and its reconstructed
  legal local pattern.
- [ ] Treat equality cycles as the residual neutral language to be classified,
  not as numerical noise.

Priority: **P1 after RT-C4.**

### RT-C6 — Targeted $(485,306)$ motif transport

- [x] Use the canonical motifs from RT-C1 and the existing exact
  $(485,306)$ Layer 1 artifacts to locate mechanically compatible embeddings.
- [x] Attempt exact height-two legal realization only at those embeddings.
- [x] For realized motifs, compute RT-R7 descent through at least four levels
  and record the first rejection or accepted residual.

Falsification target: an absolute radius-two canonical-boundary conjecture.
This task must not become a broad random height-two panel.

Status: **completed sampled calibration.**  Among 10,000 unique primitive
exact-height-two bridges, 3,913 are excluded by R5 and 6,087 have positive
response.  The coarse transported signature matches every positive circuit,
so it is too permissive for enlargement.  There are 976 exact full-key
embeddings, all from one signature family representing four RT-C1 source
labels, and no pin-perfect circuit.  Every requested descent stops at depth
zero with a negative initial cap; therefore the four-level computation was
attempted but no record enters level one.  As in RT-C2, this is tautological
for a population already selected to have nonintegral positive response, not
new no-acceptance evidence.  See the
[`RT-C6 summary`](../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_summary.md).

Disposition: **do not enlarge the current sample.**  Reopen only after a
sharper proved motif quotient or a theorem-defined candidate language makes
descent informative.

## 4. Sheeted Noncoprime Front

The existing 5,874-record Central Bridge circuit population is entirely
coprime.  It cannot answer RT-R6 legal-lift questions without a new, explicitly
noncoprime source construction.

### RT-C7 — Reusable exact sheet-coordinate implementation

- [x] Implement the finite free-module arithmetic for $\mathscr K_d$, the
  temporal basis $e_t$, $\Psi_d$, $h$, $W_{\mathrm{in}}$,
  $W_{\mathrm{out}}$, and $\partial_d$.
- [x] Add focused property tests for RT-R2--RT-R4: basis permutation, gauge
  change, intertwining, $hW=D$, boundary reconstruction, curl exactness, and
  scalar evaluation.
- [x] Keep this as reusable exact logic; a small regression matrix is not a
  new research probe or empirical result.

Status: **completed in `collatz/resonant_transfer.py`; focused tests pass on
tame and wild rows.**

### RT-C8 — Sheet-boundary/CRF defect normalization

- [x] On exactly declared small noncoprime legal bridges, compute
  $\mathcal V_L^{(d)}$ and $(S-1)\mathcal V_L^{(d)}$.
- [x] Apply the CRF-R48 rooted-loss functional and identify the exact
  for the exact reindexing, unit, reversal, and background subtraction relating
  the sheet boundary to the CRF defect polynomial.
- [x] Prove and promote the resulting formula symbolically as RT-R8.
  to expose the correct normalization and counterexamples to naive versions.

Falsification target: the packet's expectation that the CRF defect polynomial
is a fixed unimodular within-block reindexing followed by a sheet derivative.

Status: **completed; 7,259 exact records, zero failures, RT-R8 promoted.**

### RT-C9 — Noncoprime row and legal-source inventory

- [x] Select a small deterministic row set covering $d=2$, larger tame $d$,
  and wild primes $p\mid\gcd(D_0,d)$.
- [x] Define the legal reduced-block generator and its completeness or sampling
  boundary.  Retain the bridge, rooted numerator, cylinder pair, extension
  class, scalar defect, and sheet source for every record.
- [x] Prefer exhaustive small reduced rows plus sharply targeted larger rows;
  do not begin with a broad random noncoprime panel.

Status: **completed first pass.**  The deterministic inventory contains 7,392
exact legal sources: 6,614 exhaustive $d=2$ pairs, eight exhaustive toy $d=3$
tuples, 217 tame $d=5$ repeated/single-replacement sources, and 553 wild
$d=13$ repeated/single-replacement sources.  All construction identities pass.
There are 106 zero cofactor classes, all repeated backgrounds, and zero full
obstruction classes.  See the
[`RT-C9 summary`](../../../../working_data/resonant_transfer/rt_legal_source_inventory_20260722_summary.md).

Priority: **P0 specification and source-data gate after RT-C8.**

### RT-C10 — Decorated legal carry graph and lift image

- [ ] For each RT-C9 row, build the RT-R6 carry graph with state $m$ and exact
  edges labeled by the full legal decoration, not just scalar defect.
- [ ] Report constant cycles, isodefect heterogeneous cycles, elementary
  adjacent-carry cycles, longer superpositions, and proper powers separately.
- [ ] Group successively by $\Delta_0$, $(\Delta_0,R,H)$,
  $(\Delta_0,\rho,R,H)$, and the full sheet/cylinder decoration.
- [ ] For each fixed reduced-class vector, compute the realized legal image in
  $\mathbb Z/S_d\mathbb Z$ and whether it contains zero.
- [ ] Emit each nonconstant closed walk as an exact reconstructible witness.

First bounded screen: **completed on the RT-C9 language, but RT-C10 remains
open.**  Exact RT-R6 reconstruction finds 106 closed walks; all are constant
proper powers with zero carry vector.  No heterogeneous, elementary-carry, or
longer-superposition walk occurs.  However, every fixed reduced-class vector
is a singleton fiber, so this dataset cannot test representative-lift
multiplicity or legal cofactor-image supply.  The next source construction
must deliberately contain distinct legal representatives of one reduced
class before the remaining grouping and image tasks are meaningful.  See the
[`bounded carry summary`](../../../../working_data/resonant_transfer/rt_legal_carry_graph_20260722_summary.md).

Collision-first enlargement: **completed exact sufficient-condition pilot.**
On reduced row $(65,41)$, all 944,784 legal height-one prefixes of length 26
and all 1,534,626 legal height-two prefixes of length 21 have distinct
endpoint/scaled-partial-defect residue states.  Hence neither finite prefix
language supplies the desired pair of distinct legal representatives after a
shared zero suffix.  This rules out only that collision construction; it does
not prove reduced-class injectivity or settle the legal lift image.  See the
[`height-one`](../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h1_20260722_summary.md)
and
[`height-two`](../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h2_20260722_summary.md)
summaries.

Next gate: **theory/design before more volume.**  The next enlargement should
either weaken the sufficient collision state using a proved completion rule,
or use an exact meet-in-the-middle construction that allows distinct suffixes.
Simply extending these injective prefix tables is low-value.

Falsification targets: legal narrow spectrum, isodefect synchronization, and
omission of zero from the legal representative-lift image.

Priority: **P1 after RT-C9.**

### RT-C11 — Wild character-jet audit

- [ ] For only the wild RT-C9 rows, compute the required binomial moments up to

  ```math
  m<\left\lceil
  \frac{v_p(S_d)}{v_p(q^e-1)}
  \right\rceil.
  ```

- [ ] Attach the moment profile to each legal carry-graph witness and identify
  the first unresolved jet depth.
- [ ] Compare jets with the integral lift image; do not treat individual
  cyclotomic resultants as independent at ramified primes.

Priority: **P1 as a derived output of RT-C10, not a standalone census.**

### RT-C12 — Outer-circuit source localization

- [ ] Compute $W_{\mathrm{in}}\mathcal V_L^{(d)}$ for the RT-C9 sources and
  record its outer-sheet source vector.
- [ ] Measure exact support, sign changes, valuations, augmentation, and
  distance from repeated background.
- [ ] Test whether legal grammar forbids the adjacent-carry and isodefect
  witnesses surviving RT-C10.

Falsification target: any proposed support, sign, or valuation restriction
strong enough to rule out a stated RT-R6 exceptional family.

Priority: **P1 after RT-C9; can run alongside RT-C10.**

## 5. Deferred Coupled-Sheet Work

### RT-C13 — Typed signed boundary feasibility

- [ ] Define finite bounds and legal affine sections for the signed repayment
  variables of $Q_Y$ and $Q_S$.
- [ ] Express curl compatibility in those typed coordinates and determine
  whether the feasible set is finite, an affine lattice, or a bounded slice of
  one.
- [ ] Only then decide whether a coupled CRT census, integer program, or exact
  lattice enumeration is appropriate.

This replaces the packet's independent least-positive coupled pin census.

Priority: **P2; theory prerequisite, no current probe.**

### RT-C14 — Cone-compatible outer energy or potential

- [ ] After RT-C12--RT-C13, search for a functional on the reconstructed common
  potential whose pullbacks to the two signed boundaries telescope or sum to a
  nonnegative legal quantity.
- [ ] Require exact certificates and classify equality configurations.
- [ ] Do not search for a componentwise positive sum of squares unless a
  theorem first supplies the missing component cones.

This is the corrected form of the transverse packet's outer-work proposal.

Priority: **P2 after the legal signed section is defined.**

## 6. Post-RT-R9--RT-R10 Exact Probes

### RT-C15 — Short-carry and constant-intercept decoder

- [x] Compute $C_H^{\mathrm{sh}}$ and verify the RT-R9 no-wrap condition on
  every RT-C9 source.
- [x] Decode centered reduced-code differences, the zero-sum carry, sheet
  potential, and intercept vector.
- [x] Compare constant-intercept acceptance with the direct RT-R6 cofactor
  class and retain the first failed decoder stage.

Status: **completed exact on RT-C9.**  All 7,392 sources satisfy no-wrap; the
decoder and direct cofactor class agree with zero failures.  First failure
counts are 3,944 at carry-sum divisibility, 3,332 at carry range, and 10 at
intercept constancy.  All 106 acceptances are constant block tuples.  The 10
intercept failures are exhaustive $d=2$ pairs on reduced row $(13,8)$ with
$C_H^{\mathrm{sh}}=1$.  See the
[`RT-C15 summary`](../../../../working_data/resonant_transfer/rt_short_carry_decoder_20260722_summary.md).

Disposition after RT-R13: **closed uniformly.** Every one of the 10 intercept
failures has decoded carry $\pm1$, while every legal constant seam has carry
in $4\mathbb Z$. No enlargement is needed for this question.

### RT-C16 — Full proper-interval pin hull

- [x] Form every proper cyclic RT-R10 interval residual on each negative-base
  CBR-E2 circuit.
- [x] Accumulate simultaneous endpoint lower bounds by radius and certify the
  exact weighted gap sign.
- [x] Retain the minimum exclusion radius and every maximizing interval
  witness.

Status: **completed exact on the 5,874-record CBR-E2 population.**  The 5,852
positive base gaps have radius zero.  All 22 negative base gaps are excluded:
17 at radius one, two at radius two, two at radius four, and one at radius
six.  Ordinals 2770 and 2841 on $(65,41)$ require radii four and six,
respectively.  See the
[`RT-C16 summary`](../../../../working_data/resonant_transfer/rt_interval_hull_20260722_summary.md).

Disposition: do not enlarge the same sampled population.  The next useful
object is the exact interval-transfer state/transition grammar needed for a
uniform window-descent theorem.

### RT-C17 — Exact legal-loss wall and first short-code crossing

- [x] Replace the coefficient-free height-two ceiling by an exact
  three-height dynamic program on reduced closest positive rows.
- [x] Locate the first row where the attainable legal-loss span reaches
  $\mathsf U+\mathsf V$.
- [x] Exhaust the first-crossing legal language and index it by the translated
  code $\chi_{\mathrm{sh}}$.
- [x] Retain every unordered pair with translated-code distance at most
  $2C_2^{\mathrm{sh}}$, together with loss chord, cylinder displacement,
  boundary states, decoded carry, potential, and intercepts.

Status: **completed exact.**  Among the 187 reduced closest positive rows with
$2\le u_0\le306$, $(21,13)$ is still below the exact wall and $(23,14)$ is the
first crossing.  The complete $(23,14)$ height-two language has 11,169
distinct losses and 11,169 distinct translated codes.  Exactly 12 unordered
short-code pairs reach the decoder; all have code difference $2$, loss chord
$2{,}354{,}660$, cylinder-displacement difference $-2$, and intercept
oscillation $10{,}816{,}917$.  None closes.  See the
[`RT-C17 summary`](../../../../working_data/resonant_transfer/rt_legal_loss_wall_20260722_summary.md).

Next target: explain the common chord and boundary displacement of the 12
pairs symbolically, then test the resulting replacement class rather than
enlarging an unconditioned bridge population.

### RT-C18 — Complete reduced-code fibers and bounded carry cycles

- [x] Replace raw-word enumeration by a legality-aware height-two generator.
- [x] Exhaust the next tractable reduced closest row $(27,17)$.
- [x] Retain every non-singleton translated-code fiber with complete bridge
  and cylinder decorations.
- [x] Decode every unordered short-code pair under
  $C_2^{\mathrm{sh}}=3$.
- [x] Search the exact affine-potential graph for primitive heterogeneous
  cycles through length 13.

Status: **completed exact three-row series and promoted as RT-E5.**  The
74,709 bridges on $(27,17)$ produce 187 size-two fibers, while all 209,034
codes on $(29,18)$, all 567,693 codes on $(31,19)$, and all 2,455,272 codes on
$(34,21)$ are distinct.  The respective decoder-reaching pair counts are
3,593, 432, 184, and 956; none closes.  No row has a primitive heterogeneous
carry cycle of length at most 13.  See the
[`RT-C18 summary`](../../../../working_data/resonant_transfer/rt_reduced_code_fibers_20260722_summary.md).

Disposition after RT-R13: retain as reduced-code spectrum data, but do not
enlarge for closure. All four rows lie below the exact height-two
four-quantum wall and cannot support a heterogeneous cofactor closure.

### RT-C19 — Local fiber-equation transfer

- [x] Classify the minimal contiguous difference support of every RT-E5
  $(27,17)$ fiber.
- [x] Build a boundary-conditioned local loss hash modulo $4D_0$.
- [x] Verify that the local solver reconstructs all 187 known fibers.
- [x] Exhaust every length-13--15 replacement window on the next
  near-resonant row $(46,29)$.

Status: **completed exact and promoted as RT-E6.**  Every $(27,17)$ fiber has
contiguous difference span 13, 14, or 15.  On $(46,29)$, the exact local
solver checks 45 windows, 333 globally completable boundary cases, and
16,300,071 legal internal paths.  There are zero residue collisions modulo
$4D_0$ and zero reconstructed full fibers.  See the
[`RT-C19 summary`](../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722_summary.md).

Disposition after RT-R13: closed as a closure-search branch. $(46,29)$ lies
below the exact height-two four-quantum wall; longer or disconnected windows
may remain interesting as spectrum questions, but are not current
integer-admissibility probes.

### RT-C20 — Quantized-wall formula regression

- [x] Verify $R(K)\equiv3\pmod4$ on an exhaustive legal language.
- [x] Compare the closed legal-envelope formula with exhaustive maximization.
- [x] Reproduce the first rows surviving the height and positive-lift gates.
- [x] Check the positive top-layer peel algebra on its one-phase atoms.

Status: **completed exact.** The focused regression is
`tests/test_rt_lifted_cylinder_quantization.py`. It verifies the legal
cylinder residue law on all $(13,8)$ height-two bridges, the envelope formula
against exhaustive maxima, the threshold rows $(78,49)$, $(73,46)$, and
$(65,41)$, and the peel atoms.

### RT-C21 — First surviving height-two lifted-cylinder map

- [ ] Specify a streaming generator for the legal height-two states on
  $(78,49)$ without materializing the full raw language.
- [ ] Use the carry alphabet $\{-4,0,4\}$ and the early-divergence bound to
  construct only states and edges eligible for the exact seam equation.
- [ ] Retain every state, edge, pruning count, and directed-cycle certificate.
- [ ] Prove the generator complete against the exact RT-R13 and RT-R14 bounds
  before treating a null result as an exclusion.

Priority: **P0 after specification.** This is the first probe that tests a row
surviving both current exclusion gates. No run has been started.

## 7. Current Execution Order

1. Treat RT-C15's ten deep failures as closed by RT-R13.
2. Retain RT-C18--RT-C19 as spectrum evidence; do not enlarge them for
   closure.
3. Complete the RT-C21 generator specification and completeness argument.
4. Run RT-C21 only after that review.
5. Keep RT-C12--RT-C14 theory-gated; the new return does not supply their
   missing legal signed-section or coupled-cone theorem.
