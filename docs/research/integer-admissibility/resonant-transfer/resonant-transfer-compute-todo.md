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

## 6. Recommended Execution Order

1. RT-C1 and RT-C7 can begin independently.
2. RT-C2 follows RT-C1 and completes the current coprime finite-data reading.
3. RT-C8 follows RT-C7 and fixes the noncoprime normalization.
4. RT-C3 and RT-C9 are the two specification gates for the pin and sheet
   branches.
5. RT-C4--RT-C6 develop the pin-language branch; RT-C10--RT-C12 develop the
   legal sheet branch.
6. RT-C13--RT-C14 begin only if the earlier computations expose a finite,
   correctly typed coupled problem.

The smallest high-information first round is therefore RT-C1 plus RT-C7--RT-C8:
one extracts the actual radius-two mechanism already present in the data,
while the other makes the new all-row theory computationally usable and fixes
its interface to the established CRF noncoprime language.
