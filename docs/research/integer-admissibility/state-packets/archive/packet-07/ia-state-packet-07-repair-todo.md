# IA State Packet 07 Repair TODO

Added 2026-07-30.

Status: complete

Scope: correctness, source fidelity, standalone usability, empirical-result
normalization, compactness, and compliance with the state-packet contract for
[`ia-state-packet-07.md`](./ia-state-packet-07.md) and
[`ia-state-provenance-07.md`](./ia-state-provenance-07.md).

This file is a local correction plan. It is not part of the standalone state
supplied to a theory agent. Check an item only after the edited packet has
been compared with its governing source and can be read without repository
access.

## 0. Repair Boundary And Execution Order

- [x] Confirm that Packet 07 has not been used in a substantial theory pass,
  then repair it in place as permitted by [`README.md`](./README.md).
- [x] Preserve Packet 06 byte-for-byte and keep unrelated worktree changes
  outside this repair.
- [x] Treat the following as governing sources for the Packet 07 delta:
  - [`cap-tower-first-return-results.md`](../cap-tower-first-return/cap-tower-first-return-results.md)
    for CTF-R1d, CTF-R3a--CTF-R3c, and CTF-R5--CTF-R14a;
  - [`cap-tower-first-return-emp-results.md`](../cap-tower-first-return/cap-tower-first-return-emp-results.md)
    for CTF-E5--CTF-E17;
  - [`rho-cf-spectrum-probe-survey.md`](../../rho-cascade/rho-cf-spectrum-probe-survey.md)
    and its declared exact and sampled data tables for the early
    $\rho$-residue note;
  - [`cycle-bounds-results.md`](../../cycle-bounds/cycle-bounds-results.md)
    for the imported CC-R11 denominator bound; and
  - [`wall-unification-emp-results.md`](../wall-unification/wall-unification-emp-results.md)
    for inherited WU finite records.
- [x] Do not import a statistic or witness directly from a work ledger or
  `working_data/`. Reconcile and promote it into the governing results or
  empirical-results file first, or omit it from the packet.
- [x] Build a comparison matrix for all 34 post-06 CTF result identifiers and
  CTF-E5--CTF-E17. Record each source anchor, hypotheses, local definitions,
  conclusion, status, decisive case, and packet disposition.
- [x] Repair blocking mathematical errors before compressing prose. Do not
  shorten a statement whose exact hypotheses, definitions, or finite scope
  have not yet been restored.
- [x] Normalize the empirical entries before rewriting Section 13, so the
  disposition can cite stable local entries rather than duplicate provisional
  wording.
- [x] Update provenance, hashes, size counts, and current-pointer text only
  after the mathematical and empirical acceptance audits pass.

## 1. Critical Mathematical Corrections

### 1.1 Early $\rho$-residue note

- [x] Retain the early $\rho$ note as domain-shaping historical state: its
  exact null-model boundary closes unsupported raw-residue routes even though
  it is not an active CTF interface.
- [x] If retained, split the exact and sampled computations explicitly:

  ```math
  C=\binom{n}{u},\qquad
  \operatorname{rms}_{\mathrm{CF}}\approx C^{-1/2},
  \qquad
  \operatorname{Occ}_{\mathrm{exact}}\approx1-e^{-C/D}
  \quad\text{on the exhaustive rows},
  ```

  and

  ```math
  \operatorname{Occ}_{\mathrm{sample}}
  \approx 1-e^{-K/D}
  \quad\text{on a sample of size }K.
  ```

  Do not use $1-e^{-C/D}$ for a sampled panel.
- [x] State the sampled collision prediction $1/C+1/D$ wherever the packet
  retains the sampled collision comparison.
- [x] Define $b$, $\rho(b)$, $C$, $K$, the tested residue population, and
  “zero row” locally.
- [x] State which statistics were computed exhaustively and which were
  computed from samples. Do not imply that the sampled rows received the
  exact full-row CF computation.
- [x] Embed the complete 14-row exact domain and nine-row sampled domain, or
  use a compact table that states every row, $D$, $C$, sample size $K$ where
  applicable, and the population type.
- [x] Replace approximate scope such as “up to about” with exact displayed
  extrema or an exact row table.
- [x] Correct the zero-class conclusion to state that the exact exclusion of
  $r=0$ on zero rows is the known systematic deviation. Any null-model
  conclusion must be limited to the remaining allowed residues and must not
  say that there is no zero-class bias.
- [x] Retain only defined summary statistics. At minimum, state the observed
  CF-rms ratio range, maximum sampled occupancy error, and large-$K$
  collision-rate range if those are the claims being imported.
- [x] State the numerical arithmetic and precision model used for the
  exhaustive CF computations.
- [x] Include one exact extremal row and one sampled extremal row as decisive
  cases, with their observed and predicted statistics.
- [x] End with one boundary sentence excluding a theorem, all-row
  equidistribution, and any inference to the legal-profile obstruction map.

### 1.2 Literal formula and convention repairs

- [x] In CTF-R7b, replace the undefined shorthand $v(L)$ and
  $v(\widetilde L)$ by the canonical temporal vectors
  $v^{\mathrm{temp}}(L)$ and $v^{\mathrm{temp}}(\widetilde L)$.
- [x] Audit CTF-R9 and every later occurrence of $v(L)$ for the same notation
  drift. Use one typed notation for the temporal source vector.
- [x] In CTF-R13, restore the finite legality-poset cell domain

  ```math
  U_t=\sum_{r<t}a_r,\qquad
  1\le t<u,\qquad
  1\le h\le U_t,
  ```

  and the valid index ranges for both predecessor relations.
- [x] Define
  $v_t^{\mathrm{temp},[H]}(L)=2^{H-L_t}$ before
  $\operatorname{Obs}_H(L)$ and state the common-height range.
- [x] Define $\operatorname{Ent}_2$ and the asymptotic sequence used in
  CTF-R13c. Distinguish the legal-language count including the zero profile
  from the positive-profile count used by CTF-E17.
- [x] State CC-R11 with its exact hypotheses and bound before using it:
  positive integers $n,u$, $n\log 2-u\log 3>0$, and
  $D>10^{-3}n^{-13.3}2^n$.
- [x] In CTF-R14, state the recurrence range and the base conventions
  $\operatorname{Cap}_{-1}(L)=0$ and
  $\operatorname{NCap}_{-1}(L)=0$.
- [x] State the convention $\operatorname{ord}_1(2)=1$ wherever the exact
  period formula includes the zero class.
- [x] Narrow the CTF-R11 complexity claim to an $O(\log u)$ root-shift or
  root-query operation. State that materializing all rooted levels or the
  complete top mask has $O(u)$ output cost.

## 2. CTF Theorem Fidelity And Self-Containment

### 2.1 Shared scope

- [x] Replace “positive-$D$ binary indexed row” by a fully typed shared
  setup, then state stronger theorem-local hypotheses where required.
- [x] Reconcile every theorem against its source without silently broadening
  scope. In particular, restore:
  - $u\ge2$ and $0<z<u$ for CTF-R5a;
  - $D>1$ for CTF-R8;
  - $u\ge2$, $0<z<u$, and $\gcd(u,z)=1$ for CTF-R11; and
  - every positivity, legality, rooting, height, and interval hypothesis used
    by CTF-R1d, CTF-R3a--CTF-R3c, and CTF-R5--CTF-R14a.
- [x] Do not rely on a result identifier as a premise. If CTF-R3 equations,
  CC-R11, or another imported result is needed to interpret a conclusion,
  embed the exact used content and hypotheses locally.

### 2.2 Missing definitions and result-local context

- [x] Define the CTF-R3a block sources $q_I$ and the left and right interval
  radii before their first theorem use.
- [x] In CTF-R5a, define $\operatorname{Code}_B(L)$ by its unique-source
  congruence

  ```math
  A\operatorname{Code}_B(L)
  \equiv v^{\mathrm{temp}}(L)\pmod{2^B}.
  ```

- [x] Define every CTF-R7a modular, carry, and synchronization state/bit pair,
  including $F_B$ and $c_B$, or remove clauses that are not needed by the
  retained theorem interface.
- [x] Before CTF-R8a, define the centered walk, its unique root $s_*$, the
  rooted representative $L^{\mathrm{root}}$, and the rooted height $H'$.
  Remove the inverse phase $p$ if it is not reused.
- [x] Before CTF-R9, define the deletion operators $\mathcal D_j$, the
  multi-deletion profile $L^S$, admissible deletion paths, and increments
  $\Delta v_i$.
- [x] Before CTF-R10, introduce both profiles, the target-minus-source
  operator $\Delta$, the common-refinement intervals, their order, and the
  basepoint $t_0$.
- [x] Before CTF-R11, state the accepted edit
  $L'=L+\sigma\mathbf1_{\{j\}}$ with the range of $j$ and
  $\sigma\in\{-1,1\}$, plus the fixed-clock and legality conditions.
- [x] In CTF-R12, define coordinatewise parity notation such as $[q]_2$ and
  distinguish it from the cokernel class notation $[q]$ or
  $\operatorname{cl}_A(q)$.
- [x] Define $\operatorname{Legal}(a)$ explicitly before CTF-R13c.
- [x] State that the CTF-R13c legal count includes the zero profile and that
  the positive count is one less.
- [x] Replace the prose-only CTF-R14 consequences with exact formulas for
  every retained ceiling transfer, debt alphabet, telescoping identity,
  interval congruence, and sibling conclusion. Omit any subordinate claim
  whose complete standalone definition costs more than its state value.

### 2.3 Result-statement acceptance

- [x] Give each result or coherent group one compact hypothesis block, one
  complete mathematical conclusion, and one derivation line after the full
  statement.
- [x] Check that every result-owned display has exactly one complete
  canonical tag and that no required theorem clause exists only in
  surrounding interpretive prose.
- [x] Compare all 34 post-06 CTF result interfaces clause by clause with the
  governing results file, including hypotheses, quantifiers, alternatives,
  status, and conclusion.
- [x] Perform a fresh first-use read: every notation-bearing noun and symbol
  in the CTF delta must resolve inside the packet before it is used.

## 3. Proportionate Empirical-Result Normal Forms

Every retained full-form empirical entry must permit reconstruction of the
following using the packet alone:

```math
\text{exact domain and population}
\xrightarrow{\ \text{exact computation and arithmetic}\ }
\text{summary statistics}
\;+\;
\text{one decisive case}
\;+\;
\text{one no-extrapolation boundary}.
```

An entry whose durable role is primarily negative, search-space-shaping, or
otherwise simple may instead use the README's exactly three-sentence
summary-only form. For such an entry, the first sentence gives status, exact
domain, and method; the second gives headline statistics and at most one
indispensable case; and the third gives the exclusion and
non-extrapolation boundary. The detailed checklist below governs full-form
entries unless a summary-only sentence supplies its compact equivalent.

- [x] Give every entry a visible $[\mathrm E]$, $[\mathrm{CAP}]$, or
  $[\mathrm N]$ status and identify it as exhaustive, deterministic-catalog,
  or seeded sample without replacement.
- [x] In full-form entries, define every measured predicate, equivalence
  relation, atom, graph object, transition, signature, and count before
  reporting its aggregate.
- [x] Name the arithmetic model: exact Python integers, exact rational
  arithmetic, modular arithmetic at stated moduli, or another explicit
  model.
- [x] State each population denominator and distinguish records, profiles,
  unordered pairs, transitions, node occurrences, and abstract node types.
- [x] Prefer a compact statistics display or table to a prose inventory in a
  full-form entry; summary-only entries use prose by definition.
- [x] Retain one minimum, maximum, collision, failure, or representative
  witness per distinct full-form computation. “Zero failures” still requires
  a concrete domain and exact checked predicate.
- [x] Make a decisive full-form case inspectable: include its row, profile
  ordinal/identifier where applicable, and enough mathematical data to verify
  why it is extremal or falsifying.
- [x] End each full-form entry with one labeled `Boundary` paragraph; put the
  same scope limit in the third sentence of a summary-only entry.

### 3.1 CTF-E5--CTF-E7 complete-population panels

- [x] Declare the shared ten-row CTF-E1 population once, including its exact
  row set, $1{,}552{,}622$ positive profiles, completeness reason, and exact
  arithmetic.
- [x] CTF-E5: define the response $y$, the top scale $B_{\mathrm{top}}$,
  top-adaptive overshoot, primitive excursion, non-elementary excursion, and
  decorated atom; report the four counts in one display and retain a specific
  overshooting or decorated-atom witness.
- [x] CTF-E6: define native-height obstruction class, mixed-height class,
  lower-height representative, deterministic lower-target rule, and height
  drop; retain the promoted row-$(8,5)$ ordinal-$11$ source/target and exact
  integral response as the decisive minimum-drop/minimum-support case.
- [x] CTF-E7: define the exchange vector, simultaneous-sign quotient,
  support-inclusion minimality, minimum row support, realized-legal conformal
  indecomposability, and ambient conformal indecomposability; retain the
  promoted row-$(8,5)$ minimal exchange and its exact ambient conformal
  decomposition.
- [x] State the shared empty-zero-class fact once. Keep only the
  entry-specific non-implication in each boundary.

### 3.2 CTF-E8--CTF-E14 pilot panels

- [x] Declare the shared pilot rows $(5,3)$, $(7,4)$, and $(8,5)$ once, then
  state each entry's profile, control, transition, or occurrence population
  separately.
- [x] CTF-E8: define indexed sources, frozen controls, logical visits, debt
  states, class-shadow periods, and the exact period preflight; omit the
  unexecuted storage/runtime projection.
- [x] CTF-E9: define indexed transport checks, typed presentations, physical
  roots, controls, and the truncated-height quotient; retain a representative
  transported object or extremal orbit.
- [x] CTF-E10: define positive pilot starts, cap-layer deletion edges,
  two-layer diamonds, the typed language, and neutral edge charge; retain a
  concrete neutral edge or exact diamond.
- [x] CTF-E11: define normalized edits, rooted occurrences, endpoint classes,
  fundamental cycles, same-residue paths, neutral edges, and neutral
  composites; retain one decisive neutral path or composite.
- [x] CTF-E12: define the three transition namespaces, accepted transition,
  positive refinement, height-zero exclusion, interval reconstruction check,
  and endpoint-response predicate; retain one representative refinement.
- [x] CTF-E13: define the fitted dictionary, frozen replay, and exact rooted
  residual predicate; omit record-stream, digest, and byte-accounting
  implementation history.
- [x] CTF-E14: define the prefix-extrema decoder, calibration and replay
  populations, exact block-state residual, and fallback; omit digest framing
  and byte accounting because they have no later mathematical use.
- [x] Give CTF-E8--CTF-E14 separate exact computation/statistics/case/boundary
  records, preferably as a compact table rather than seven dense paragraphs.

### 3.3 CTF-E15

- [x] Define common-height homogenization, fixed-height obstruction classes,
  zero controls, raw proper-cap classes, lattice-interval atoms, strict-rank
  atoms, and canonical standard seams.
- [x] Define the deterministic Farey-parent standard-word interval tree and
  its exact interval coefficients before any seam or charged-node census.
- [x] Separate the fixed-height fiber census from the raw-cap collision and
  neutral-pair atom census in aligned statistics blocks.
- [x] Retain one promoted serialized repeated-fiber pair with its common
  residue, profiles, exact source difference, and integral response.
- [x] Preserve the exact ten-language boundary and the absence of a nonzero
  full-zero profile.

### 3.4 CTF-E16

- [x] Split CTF-E16 into two internally complete computations:
  factor-conditioned cap descent and charged standard-tree anatomy.
- [x] Define projected zero modulo $q$, $q$-cap-primitivity, complementary
  residual, active node, neutral node, Green-order pass, standard-node
  occurrence, node shape, and primitive boundary triple.
- [x] Enumerate all 13 proper prime-power panels and the additional
  row-$(27,17)$ divisor ladder, including the three zero-population panels.
  State the complete profile and pair populations and exact integer
  arithmetic.
- [x] Retain the explicit projected-zero cap-primitive witness

  ```math
  (n,u)=(12,7),\qquad q=23,\qquad
  L=(0,0,1,2,0,0,1,0).
  ```

- [x] Retain row $(29,18)$ and the exact maximum condition ratio $33/14$;
  promote and retain the maximizing pair's profiles, response, root/child
  charges, and node counts rather than an opaque pair identifier alone.
- [x] Reconcile the $4{,}759$ shape-plus-boundary signature statistic. Either:
  - promote it into the governing empirical-results entry with its exact
    definition, domain, arithmetic, source artifacts, decisive case, and
    boundary; or
  - remove it from Packet 07 and Section 13.
- [x] Keep profile-modulus records, distinct profiles, node occurrences, and
  signatures visibly distinct.
- [x] Preserve the boundary that proper-divisor counterexamples do not test
  full-modulus CTF-C1 and that the charged census proves no finite kernel,
  cone theorem, or compressed grammar.

### 3.5 CTF-E17

- [x] State the exact stars-and-bars sampling construction, unique
  cycle-lemma rotation, zero and duplicate rejection, preregistered stopping
  rule, and exact-integer obstruction computation.
- [x] Pin CPython 3.12.4, MT19937 `random.Random(20260730)`, the one
  `sample(range(30), 18)` call per draw, and the exact cut-to-gap map.
- [x] Retain the seed, total positive language, draw count, accepted count,
  accepted fraction, duplicate count, and without-replacement justification.
- [x] Put full-modulus and proper-factor collision counts in one compact table
  with their exact moduli and population denominators.
- [x] Report the coordinate-cover direction counts
  $786{,}100/663{,}059$ if the sentence “move in both directions” remains.
- [x] Promote and retain one exact unit-gap pair with both profile payloads,
  fixed residues, profile identifiers, and draw counts.
- [x] Preserve the sampled boundary: no exhaustive row claim, no constraint
  on unsampled profiles without a statistical model, no other-row claim, and
  no Green test because the sample contains no full same-class pair.

## 4. Inherited Whole-Packet Domain Repairs

These defects predate the Packet 07 delta but still prevent the current
packet from satisfying the present standalone contract.

- [x] WU-E1: replace the absent “pinned row table” reference by the exact
  36-row continued-fraction/semiconvergent catalog or by a compact internal
  construction that uniquely recovers all rows.
- [x] WU-E3: embed the exact 26-row catalog or its unique deterministic
  construction as a defined positive-$D$ subcatalog of the shared 36-row
  catalog before reporting the 130 row/cap records.
- [x] WU-E4: embed the same 26-row pinned component and distinguish it from
  the consecutive and logarithmic grid construction.
- [x] Reconcile WU-E1, WU-E3, and WU-E4 with the governing empirical-results
  file, including arithmetic model, denominators, witnesses, and boundaries.
- [x] Re-audit every retained Packet 06 empirical entry for an absent table,
  catalog, policy list, or source-local noun. Repair any additional
  context-dependent finite domain found by the fresh read.
- [x] Make WU-E3 packet-local by defining its exact mechanical prefix,
  cylinder entrance/endpoint, forced parity suffix, completed word, and
  five-cap address-continuation quantities; omit undefined diagnostics.
- [x] Pin the historical $\rho$ sampler to NumPy 2.4.4/PCG64, a per-row
  `default_rng(42)` reset, the exact position-choice map, and shared-prefix
  $K$ semantics.

## 5. Compactness Repair

Compactness means information-equivalent mathematical compression, not
deletion of hypotheses, definitions, witnesses, or boundaries.

- [x] Preserve the Packet 06 theorem spine and CTF-R1--CTF-R4 unless a
  concrete defect is found; these sections already provide the preferred
  formula-led style.
- [x] For each post-06 theorem group, replace prose that reads a display aloud
  by one complete displayed hypothesis/conclusion block.
- [x] Move every exact retained theorem clause into its mathematical
  statement. Remove subordinate prose claims that are neither formalized nor
  needed later.
- [x] Factor genuinely shared definitions once, especially the CTF-E1
  complete population and the three-row CTF-E8--CTF-E14 pilot domain. Do not
  factor theorem-local hypotheses whose scopes differ.
- [x] Use one notation for a fixed-row cokernel class. Reconcile $[q]$,
  $[q]_2$, and $\operatorname{cl}_A(q)$ without conflating class and parity.
- [x] Remove CTF-R7c if it merely repeats CTF-R3; retain it only if its
  stronger domain and conclusion are explicit in the displayed antecedent.
- [x] Remove the unused inverse phase $p$ and the unused decimal entropy rates
  unless a later threshold or conclusion depends on them.
- [x] Replace qualitative phrases such as “tracked,” “sparse,” “broad,”
  “tiny,” “did not capture,” or “proves exact reconstruction” by the exact
  predicate and statistic, or delete them.
- [x] Convert CTF-E5--CTF-E17 prose inventories to aligned displays or compact
  tables. Do not repeat a population count within the same entry.
- [x] In Section 13, cite the local empirical or theorem entry and state only
  the failed implication and its finite boundary. Remove repeated counts
  already present in CTF-E15--CTF-E17.
- [x] Reduce the Green disposition to its exact open predicate and the finite
  scope of CTF-E15--CTF-E17; remove decorative lists of coordinate systems.
- [x] Perform a final information-equivalence comparison against the
  pre-repair packet and governing sources. Every deletion must preserve
  domain, predicate, conclusion, decisive case, and boundary.

## 6. Provenance And Navigation Repair

- [x] Correct the provenance claim that every theorem interface retains its
  full contextual hypotheses only after the theorem audit actually passes.
- [x] Correct the symbol-reconciliation claim that
  $\operatorname{Ent}_2$ and every listed local operator are defined before
  use.
- [x] Record every notation repair, including $v\mapsto v^{\mathrm{temp}}$,
  parity/class notation, and any locally factored CTF setup.
- [x] Record the exact disposition of the early $\rho$ note: removed to
  provenance, or retained with separate exhaustive and sampled formulas and
  domains.
- [x] Make the state-packet README normative that a packet is a research-state
  record, not a current-edge memo, and must retain domain-shaping historical
  results and closed-route boundaries.
- [x] Record the $4{,}759$-signature source decision and ensure every retained
  statistic is represented in the declared governing source.
- [x] Replace the claim that all decisive empirical cases were retained only
  after each CTF-E5--CTF-E18 entry has a concrete case or an explicit,
  justified no-witness disposition.
- [x] Update Packet 07 SHA-256, line count, whitespace-delimited word count,
  byte count, tag count, and fence count after the final edit.
- [x] Update [`README.md`](./README.md) and any current-state pointer only
  after the repaired packet passes acceptance. Do not describe a packet as
  current and handoff-ready while blocking items remain.

## 7. Acceptance Audit

### Mathematical and contextual acceptance

- [x] Every notation-bearing noun and symbol resolves inside the packet
  before first use.
- [x] Every proved, imported, conditional, computer-assisted, empirical,
  open, negative, and heuristic claim has the correct visible status.
- [x] Every named theorem agrees with its canonical source in hypotheses,
  quantifiers, alternatives, scope, and conclusion.
- [x] Every imported theorem is embedded with the exact content and
  hypotheses used downstream.
- [x] Every finite record has an exact domain, method, headline statistics,
  and no-extrapolation boundary; full-form entries additionally retain
  population construction and a decisive case where the source supplies one.
- [x] Exhaustive, deterministic-catalog, and sampled populations are visibly
  distinct.
- [x] Every retained number has a named population and denominator.
- [x] A reader can reconstruct each empirical predicate and reproduce its
  interpretation without opening a repository file.
- [x] A fresh reader can recover every result's domain, predicate,
  conclusion, derivation, witness where applicable, and boundary from the
  packet alone.
- [x] The packet contains no repository path, artifact dependency, prior-chat
  dependency, requested deliverable, work order, or research recommendation.
- [x] The packet remains request-neutral, agnostic, scope-exact, and
  internally consumable.

### Mechanical acceptance

- [x] Every result-owned display has exactly one complete canonical identifier
  in its equation tag.
- [x] Every tagged display is covered exactly once by a nearby derivation
  line after its full contextual statement.
- [x] Status symbols use only the packet's declared status classes.
- [x] Markdown and math fences are balanced.
- [x] `tools/repair_math.py --check` passes on the packet, provenance,
  README, and this TODO.
- [x] `tests/test_ia_canonical_symbol_glossary.py` passes as the focused
  notation test. Do not run the full test suite without explicit user
  authorization.
- [x] `git diff --check` passes.
- [x] The provenance companion's recorded packet hash, size, tag count, and
  fence count agree with the final packet.
- [x] An independent clause-level review confirms that mechanical validation
  has not been mistaken for mathematical or contextual completeness.

## 8. Implementation Comparison Matrix

Recorded 2026-07-30. This matrix is implementation audit provenance, not
content for the standalone packet and not an acceptance declaration. Source
references use stable result-heading identifiers rather than line numbers.
`Retained` means the stated packet interface agrees with the governing source
on the listed scope and conclusion. Full proof bodies, repository links,
reproduction commands, artifact paths, and hashes are deliberately omitted
throughout.

### CTF theorem interfaces

| ID | Canonical source heading | Required scope and local definitions | Retained conclusion | Status | Packet disposition and deliberate compactness omission |
|---|---|---|---|---|---|
| CTF-R1 | `CTF-R1. Exact cap descent and modular cap determination` | Fixed coprime positive-$D$ row; legal normalized $L$; $e^{(h)},s^{(h)},\widetilde L,\xi^{(h)}$ | Exact deletion source, obstruction/integrality equivalence, strict response contraction, and valuation rigidity | $[\mathrm P]$ | Retained; the full-source endpoint commentary is omitted |
| CTF-R1a | `CTF-R1a. Minimal-height proper-cap nonvanishing` | Fixed coprime $(n,u)\ne(2,1)$; least-height primitive nontrivial admissible object | Every proper cap class is nonzero | $[\mathrm P]$ | Retained without substantive omission |
| CTF-R1b | `CTF-R1b. Modular cap window` | $B\ge1$; full-source convention when $B-1\ge H$ | $\eta\equiv A^{-1}\operatorname{Cap}_{B-1}(L)\pmod{2^B}$ | $[\mathrm P]$ | Retained; expanded coordinatewise finite-window formula omitted |
| CTF-R1c | `CTF-R1c. Exact top absorption` | $e^{\mathrm{top}},\xi^{\mathrm{top}},v^-,b^{\mathrm{top}}$ on the fixed odd cokernel | Exact opposite peel classes, rational responses, and top-deletion criterion | $[\mathrm P]$ | Retained without substantive omission |
| CTF-R1d | `CTF-R1d. Minimal-height coupled top-debt normal form` | CTF-R1a minimum-height domain with $H>0$; explicit $\eta'$ | Separate top debts are nonintegral nonzero opposite classes; their coupled sum has nonnegative integral repayment | $[\mathrm P]$ | Retained without substantive omission |
| CTF-R2 | `CTF-R2. Top-peel sign localization and canonical cap pins` | Binary strip; top entrance, first repayment distance $\ell$, residual $\Theta$ | Exact negative prefixes, positive first repayment, and three pin factorizations | $[\mathrm C]$ | Retained; no-neutral-span corollary prose omitted |
| CTF-R2a | `CTF-R2a. Conditional closest-row pin inventory` | Closest row, $u\ge67$, no $00$ or $111$ | Exact five local $(A,B,q^{\mathrm{FR}})$ types | $[\mathrm C]$ | Retained without substantive omission |
| CTF-R3 | `CTF-R3. Positive first-return circuit and height–rank duality` | Binary strip; top entrances, intervals, positive integral amplitudes | Arc equations, product closure, adjacent congruences, and component/rank bounds | $[\mathrm C]$ | Retained; logarithmic restatement of product closure omitted |
| CTF-R3a | `CTF-R3a. Extremal block and CRT hierarchy` | $u\ge2$, $0<z<u$, coprime integral CTF-R3 circuit; $A_I,B_I,q_I,I_r^-,I_s^+$ | Backward supercriticality, two-sided bounds/congruences, CRT class, odd minimum, and positive-cycle ceiling | $[\mathrm C]$ | Retained without substantive omission |
| CTF-R3b | `CTF-R3b. Amplitude cap and proper-window dichotomy` | CTF-R3 domain; $\varepsilon_{n,u},\alpha,\vartheta,Y_{n,u,H},r_\star$; radius-window definition | Coordinate/entrance caps, short-circuit or proper-window alternative, and repayment-distance bounds | $[\mathrm C]$ | Retained without substantive omission |
| CTF-R3c | `CTF-R3c. Exact five-arc minimum gate` | Closest-row five-arc language and $u\ge67$ | $x_{\min}\ge155$ and the $Y_{n,u,H}<155$ exclusion | $[\mathrm C]$ | Retained; six-class CRT proof table and three rejected successors omitted |
| CTF-R4 | `CTF-R4. Prefix-weighted noncoprime sheet energy` | Noncoprime cofactor-closed sheet carry; declared divisibility weights | Weighted oscillation lower bound and common-divisor corollary | $[\mathrm P]$ | Retained without substantive omission |
| CTF-R5 | `CTF-R5. Multidigit coupled peel and ordered excursions` | Positive integral binary circuit; coordinate digit division and $q_{\mathrm{dig}}^{(B)}$ | Exact digit identity, selected-depth carry alphabet, zero-boundary intervals, and primitive excursions | $[\mathrm C]$ | Retained; individual prefix/suffix residual displays and the redundant selected-depth dichotomy are omitted |
| CTF-R5a | `CTF-R5a. Canonical digit-wall exactness and code rigidity` | $u\ge2$, $0<z<u$, $\gcd(u,z)=1$; $\operatorname{Code}_B,\operatorname{Debt}_B$ | Obstruction iff zero selected-depth debt; integral high digit vanishes; complete code is profile-rigid | $[\mathrm P]$ | Retained without substantive omission |
| CTF-R5b | `CTF-R5b. Top-adaptive ordered excursions` | Integral top-to-top circuit; $M_{\mathrm{top}},B_{\mathrm{top}}$ | Adaptive depth bounds, forced excursions, and exact overshoot equivalence | $[\mathrm C]$ | Retained without substantive omission |
| CTF-R6 | `CTF-R6. Debt renormalization, class rotation, and the positive terminating basin` | Integral odd-determinant $A\equiv I\pmod2$; $P_B,Q_B^{\mathrm{mod}},b_B$; canonical binary clauses typed separately | Exact scale recurrence/reconstruction, cap parity, alphabet, causal support, class rotation, and terminating basin | $[\mathrm P]$ | Retained; class-shadow period clause is deferred to the stronger CTF-R12 classification |
| CTF-R6a | `CTF-R6a. Dual-orbit synchronization` | Positive rational response on one row; $Z_B^{\mathrm{ar}},\beta_B,\operatorname{Carry}_B^{\mathrm{ar}},\operatorname{Sync}_B$ | Archimedean recurrence, nested positive supports, exact synchronization wall, and defect recurrence | $[\mathrm P]$ | Retained without substantive omission |
| CTF-R7 | `CTF-R7. Same-class scale coalescence` | Two positive responses on one odd-determinant row with $\Delta y\in\mathbb Z^u$ | Difference recurrence and finite common modular tail | $[\mathrm P]$ | Retained; intermediate $\Delta y_B^{\mathrm{mod}}$ abbreviation omitted |
| CTF-R7a | `CTF-R7a. Interval boundary contraction of the scale fields` | Nonempty fixed interval; three explicitly listed state/bit pairs | One exact boundary-bit recurrence covering modular, carry, and synchronization fields | $[\mathrm P]$ | Retained as one generic formula instead of three repeated displays |
| CTF-R7b | `CTF-R7b. Rational cap-deletion contraction` | Positive-height legal profile on fixed positive-$D$ binary row; no integral repayment required | Exact $v^{\mathrm{temp}}$ and response identities, strict contraction, and class transport | $[\mathrm P]$ | Retained; oriented edge-charge abbreviation is omitted to avoid collision with canonical $\kappa$ |
| CTF-R7c | `CTF-R7c. Rational first-return contraction and divided closure` | Positive-height legal rational profile; integral congruences gated separately | Positive rational arc equations, $1/9$ lower bound, and exact divided closure | $[\mathrm P]$ | Retained without substantive omission |
| CTF-R8 | `CTF-R8. Indexed phase conjugacy and unit character transport` | Fixed binary row with $D>1$; $\mathcal R_s,E_s,\mu_s$ and exact cocycle range | Operator/response conjugacy, field rotation, character unit, and class invariants | $[\mathrm P]$ | Retained; cap-token serialization is omitted |
| CTF-R8a | `CTF-R8a. Fixed-clock canonical rerooting and physical class unit` | Coprime lower-mechanical clock; canonical packet gap $\mathbf g$; centered walk, $s_*$, rooted profile, inverse phase, $H'$ | Exact physical reroot/reconstruction and obstruction-character unit | $[\mathrm P]$ | Retained; source-local $\boldsymbol\gamma$ is translated to packet-canonical $\mathbf g$; coboundary and stabilizer side clauses omitted |
| CTF-R9 | `CTF-R9. Fixed-index cap-layer face algebra and Boolean deletion closure` | Fixed binary row; $\mathcal D_h,c_S,L^S,\widehat h_i$ and path increments | Face identity, order-independent Boolean endpoint, normalized source, numerator, and class telescoping | $[\mathrm P]$ | Retained; explicit cap-tree rank-reindex formula omitted |
| CTF-R10 | `CTF-R10. Weighted common-refinement return calculus and exchange holonomy` | Two profiles on one positive-$D$ row; $\Delta$, $M,\widetilde M$, ordered common refinement, weights, $t_0$ | Exact weighted reconstruction, dense holonomy, peel correction, and integral-only congruence gate | $[\mathrm P]$ | Retained; expanded peeled holonomy and rational divided-closure displays omitted |
| CTF-R11 | `CTF-R11. Exact rooted unit-cell prefix-extrema decoder` | $u\ge2$, $0<z<u$, coprime fixed clock; accepted $L'=L+\sigma e_j$; rooted $\bar{\mathbf g}$, inverse phase, prefix-extrema monoid | Two-leaf update, exact normalized/rooted target and top mask, associative decoder, and query complexity | $[\mathrm P]$ | Retained; $O(\log u)$ applies only to updates/root query, while explicit outputs remain $O(u)$; bit-size bound omitted |
| CTF-R12 | `CTF-R12. Canonical debt representatives and exact cycle classification` | Odd-determinant $A\equiv I\pmod2$; coordinate parity, $\operatorname{FD}_A^-$, $\operatorname{rep}_A^-$; canonical positive response for eventual clauses | Exact debt-step conjugacy, eventual representative/alphabet, periods, cycle count, and $\operatorname{ord}_1(2)=1$ | $[\mathrm P]$ | Retained; three pilot-row numerical corollaries omitted |
| CTF-R12a | `CTF-R12a. Finite space--scale code for same-class exchanges` | Positive class-neutral pair, chosen coalescence depth, initial support | Finite signed-digit exchange code and backward causal cone | $[\mathrm P]$ | Retained without substantive omission |
| CTF-R13 | `CTF-R13. Legal-profile lattice and cokernel valuation` | Fixed binary clock; positive-$D$ only for obstruction clauses; $\operatorname{Legal}(a)$, finite poset bounds, homogenized source, $\operatorname{Obs}_H$ | Finite distributive/ideal lattice, valuation identity, source expansion, native/homogeneous zero equivalence, and weighted ideal equation | $[\mathrm P]$ | Retained without substantive omission |
| CTF-R13a | `CTF-R13a. Legal covers, join-irreducibles, and full-order charges` | CTF-R13 lattice; eligible cell, principal-ideal profile, common $H_{\mathrm{hom}}\ge z$ | Cover criterion, join-irreducible decomposition, exact source/class charge, and order $D$ | $[\mathrm P]$ | Retained; downward-cover dual and indexed phase-transport side clause omitted |
| CTF-R13b | `CTF-R13b. Cap-deletion ribbons and minimal-zero ideals` | Fixed-clock lattice; $G,h_0,k$, ribbon, common-height zero fiber, nonzero empty-ideal class | Exact ribbon deletion/charge and inclusion-minimal cap-primitive zero member | $[\mathrm C]$ | Retained; reverse-linear-extension realization, native-source restatement, and automatic coprime gap primitivity omitted |
| CTF-R13c | `CTF-R13c. Rational-Catalan cardinality and legal-language entropy` | Coprime $u,z$, lower-mechanical clock; $\theta_n,\operatorname{Ent}_2$; CC-R11 uses positive $\mathcal L_{n,u}$ | Counts including/excluding zero, uniform Stirling expansion, exact denominator bound, and fixed-$m$ cardinality budget | $[\mathrm P]$ | Retained; stronger bounded-distance critical-density refinement omitted |
| CTF-R14 | `CTF-R14. Scale-free vertical cap calculus and positive transfer lift` | Positive-$D$ binary row; $0\le k\le H$; $\operatorname{Cap}_{-1}=\operatorname{NCap}_{-1}=0$; ceiling-flow/debt and interval objects | Scale-free recurrence, primitive endpoints, nonnegative transfers, debt alphabet/equivalence, telescoping sum, and source-free interval congruences | $[\mathrm P]$ | Retained; representative wall-carry and level-color side interfaces omitted |
| CTF-R14a | `CTF-R14a. Raw cap-class collision gives a strict sibling exchange` | Positive-height legal profile; full raw cap-class collision $0\le i<j<H$ | Same-class legal children and strict positive even response difference | $[\mathrm P]$ | Retained; normalized/projected collisions explicitly excluded |

### CTF empirical interfaces

All empirical entries below retain an exact population, computation and
arithmetic model, statistics, a decisive finite case or an explicit
no-profile-case disposition, and one no-extrapolation boundary.

| ID | Canonical source heading | Required scope and local definitions | Retained statistics and decisive case | Status | Packet disposition and deliberate compactness omission |
|---|---|---|---|---|---|
| CTF-E5 | `CTF-E5. Globally glued rational top-scale overshoot census` | Exhaustive $\mathcal L_{10}$; exact rational $y$; $B_{\mathrm{top}}$, overshoot, primitive/non-elementary excursion, decorated atom | $339{,}136$ overshoots; $1{,}198{,}812$ excursions; $11{,}800$ non-elementary; six displayed decorated atoms; maximum length $5$ | $[\mathrm E]$ | Retained in full normal form; per-record identifiers omitted because the decorated local data are the inspectable cases |
| CTF-E6 | `CTF-E6. Finite obstruction-class height-exchange incidence` | Exhaustive $\mathcal L_{10}$; native class, mixed height, deterministic minimum-height/lexicographic target | $1{,}541{,}084$ classes; $10{,}442$ mixed-height; $10{,}543$ lower targets; minimum drop $1$ attained $6{,}260$ times; serialized ordinal-$11$ minimum | $[\mathrm E]$ | Retained with the exact row-$(8,5)$ source, target, source difference, and integral response |
| CTF-E7 | `CTF-E7. Complete same-class exchange anatomy` | All same-native-class unordered positive pairs; sign quotient, support minimality, realized and ambient conformal tests | $11{,}667$ pairs; $7{,}193$ exchanges; $399$ support-minimal; $6{,}339$ realized-indecomposable; zero ambient-indecomposable; serialized minimum | $[\mathrm E]$ | Retained with the exact row-$(8,5)$ exchange and ambient conformal decomposition |
| CTF-E8 | `CTF-E8. Shared scale-orbit pilot and literal-atlas resource gate` | Exact $1{,}402$-source $\mathcal R_3$ pilot plus exact $\mathcal L_{10}$ preflight; modular/paired visits and class-shadow periods | Zero certificate failures; legal maxima $(6,4),(8,23),(10,12)$; row $(7,4)$ supplies period $23$; exact preflight totals | $[\mathrm E]$ | Retained; full orbit rows and unexecuted GB/runtime projections omitted |
| CTF-E9 | `CTF-E9. Root and indexed-phase transport pilot` | Every cyclic shift of $1{,}402$ pilot sources; typed $\mathcal U_4$ presentations and fixed-clock physical roots | $6{,}593$ object/shift and $23{,}486$ state checks, zero failures; exact $(5,3)$ quotient $6\to2$ | $[\mathrm E]$ | Retained; per-shift records omitted |
| CTF-E10 | `CTF-E10. Fixed-index cap-deletion and diamond pilot` | All $55$ positive $\mathcal U_4$ profiles and cap layers; edge, neutral charge, adjusted two-layer diamond | $80$ edges, $25$ diamonds, five neutral edges, zero failures; $(5,3)$ has two neutral edges and one diamond | $[\mathrm E]$ | Retained; individual edge payloads omitted |
| CTF-E11 | `CTF-E11. Normalized and rooted cell-edit charge landscape` | All $58$ $\mathcal U_4$ profiles, both edit signs; normalized and occurrence-preserving rooted multigraphs | $518$ attempts, $93$ edges, $14$ rooted vertices, $120$ cycle checks; row $(7,4)$ needs neutral composites of lengths $2,4$ | $[\mathrm E]$ | Retained; individual graph adjacency lists omitted |
| CTF-E12 | `CTF-E12. Three-row first-return common-refinement atlas` | $80$ cap, $93$ normalized, $93$ rooted transitions plus $332$ controls; typed height-zero handling | $266$ accepted, $189$ positive, $306$ intervals, $423$ reconstruction checks; four transitions attain three intervals | $[\mathrm E]$ | Retained; individual transition identifiers and stored refinement rows omitted |
| CTF-E13 | `CTF-E13. Frozen three-row return-patch replay and flat-gate failure` | Frozen row-$(5,3)$ rules; $(7,4)$ scoring and frozen $(8,5)$ replay; exact residual policy | Cap $50/50$ and normalized $85/85$ reconstruct; rooted $54/54$ residual; $(8,5)$ gives $87$ indexed successes and $39$ rooted residuals | $[\mathrm E]$ | Retained; digest, record-stream, and byte-accounting history omitted |
| CTF-E14 | `CTF-E14. Frozen rooted prefix-extrema block replay` | All $93$ rooted occurrences; $35$ calibration and $58$ frozen $(8,5)$ replay; exact block-state residual and fallback | $93/93$ exact, zero fallback; $58$ residual replay transitions; only $1/47$ target block states covered on $(8,5)$ | $[\mathrm E]$ | Retained; digest framing, tree serialization, and byte accounting omitted |
| CTF-E15 | `CTF-E15. Complete common-height closure incidence and atom census` | Exhaustive $\mathcal L_{10}$ plus ten zero controls; fixed-height fibers, raw-cap pairs, $d_1$, interval/rank atoms, exact standard tree and seam split | $5{,}211$ repeated fibers, $5{,}261$ neutral pairs, $25$ tripletons, zero raw-cap collisions; serialized row-$(21,13)$ doubleton | $[\mathrm E]$ | Retained with both profiles, their fixed residue, source difference, integral response, and atom status |
| CTF-E16 | `CTF-E16. Factor-conditioned cap descent and charged standard-tree anatomy` | Two exact domains: thirteen prime-power panels plus divisor ladder; all $5{,}261$ same-class pairs and standard-node occurrences on the defined tree | $74{,}943$ projected-zero records, $39{,}316$ cap-primitive; ordinal-$50$ $(12,7;23)$ counterexample; $5{,}261/0$ Green passes/falsifiers; serialized row-$(29,18)$ $33/14$ maximum | $[\mathrm E]$ | Retained as two explicitly separated computations; the maximizing profiles/response/charges replace the opaque pair ID, and the unpromoted $4{,}759$-signature statistic is omitted |
| CTF-E17 | `CTF-E17. Million-profile sampled obstruction separation on row $(31,19)$` | CPython 3.12.4 MT19937 seed `20260730`; exact uniform stars-and-bars sample without replacement; preregistered stop; exact $\operatorname{Obs}_{12}$ | $1{,}000{,}000$ accepted from $1{,}129{,}076$ draws; zero full collisions; full factor table; serialized unit-gap pair; unique maximum gap $13{,}962$ | $[\mathrm E]$ | Retained with both unit-gap profiles, residues, accepted identifiers, and draw counts |

## Completion Gate

Do not mark this file complete until every blocking item above is checked and
the final independent read finds no external-context dependency. On
completion, record the date, whether Packet 07 was repaired in place or
superseded, the final packet hash and size, the focused checks run, and any
deliberate omission made for compactness.

Completed 2026-07-30.

- **Disposition:** Packet 07 was repaired in place. Repository-reference
  review found no completed substantial theory pass using it; Packet 06
  remains byte-preserved.
- **Final packet:** SHA-256
  `451a7903ab671ac23657168d22a16ebcfb0cfacb77ce7f6a3ec3a93d41076bde`;
  4,690 lines, 14,076 whitespace-delimited words, 133,712 bytes; 82/82
  unique equation tags; 666 balanced fence markers.
- **Validation:** `tools/repair_math.py --check` passed on the packet,
  provenance, both READMEs, this TODO, and all repaired governing empirical
  sources; `tools/unwrap_markdown.py --check` passed on the packet;
  the decimal-precision scan found no decimal literal beyond eight places;
  all designated summary-only entries passed the three-sentence audit and
  all 18 CTF-E headings remain represented;
  `tests/test_unwrap_markdown.py` passed 4/4;
  `tests/test_ia_canonical_symbol_glossary.py` passed 3/3; `git diff --check`
  passed; Packet 06's SHA-256 remains
  `f3ef3f291f93a28c5d4d068390583233f8b6a9e2211fe3f261c1d231b3de69f4`;
  and a fresh independent packet-local read passed.
- **Compactness omissions:** unexecuted CTF-E8 storage/runtime projections;
  CTF-E13--CTF-E14 digest, byte, and record-framing history; the unpromoted
  CTF-E16 count of 4,759 shape-plus-boundary signatures; opaque record IDs
  without mathematical payload; reproduction commands and artifact paths;
  and theorem side clauses listed as deliberate omissions in the comparison
  matrix.

Post-completion compactness pass, 2026-07-30:

- The README now defines an exactly three-sentence summary-only empirical
  format for primarily negative, search-space-shaping, or simple results.
- WU-E1, WU-E3--WU-E4, RT-E3, RT-E6, CTF-E1--CTF-E3, CTF-E8,
  CTF-E13--CTF-E14, the historical $\rho$ null model, and CTF-N1 use that
  form.
- WU-E2, RT-E4--RT-E5, CTF-E4, and CTF-E9--CTF-E12 retain the definitions,
  exact minimizer, or circuit criteria required by their stated caveats while
  otherwise using compact summaries.
- PLC-E1, RT-E1--RT-E2, CTF-E15, and the charged-tree half of CTF-E16 remain fully presented.

Post-completion CTF delta, 2026-07-30:

- CTF-R15--CTF-R15c are incorporated as compact conditional-proved interfaces covering odd-state normalization and legal component lowering, coarea slack and exceptional rank, standard-run and low-rank full-modulus pins, and exceptional-skeleton amplitude, CRT-window, and high-digit localization.
- CTF-E18 is incorporated in the exactly three-sentence summary-only form with its exhaustive corpus and pair domains, rank distribution, full-modulus low-rank failures, signature compression, and finite boundary.

Negative-result compression pass, 2026-07-30:

- CBR-C2 retains the shared deterministic low-height corpus once for RT-E1, but its false strict span--pin target is reduced to the exact failure counts, certified rearranged and actual-orientation signs, and admissibility boundary.
- CTF-E5, the factor-conditioned half of CTF-E16, and CTF-E17 use three-sentence summary-only form.
- CTF-E6 and CTF-E7 retain their definitions, principal counts, and one exact witness in caveated compact form.
