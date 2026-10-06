# Integer Admissibility Directions 14.2 — Paired Closure And Intractability

Date: 2026-08-26

Status: frozen predecessor to IA Direction 14.3; no computation authorized by
this file

Active successor:
[`IA Direction 14.3`](./ia-directions-14.3.md)

Frozen predecessor:
[`IA Direction 14.1`](./ia-directions-14.1.md)

Accepted reconciliation:
[`IA 14.2 paired-track reset`](../snapshots/ia14.2-paired-reset-2026-08-26.md)

Theorem basis:
[`RWZ-R1`, `RWZ-R20`, `RWZ-R24`, and `RWZ-R29`--`RWZ-R33`](../root-word-zero-exclusion/root-word-zero-exclusion-results.md),
[`XRS-R20`--`XRS-R26`](../cross-row-structure/cross-row-structure-results.md),
[`EIS-R26`--`EIS-R35f`](../endpoint-image-tractability/endpoint-image-results.md),
[`SDP-R18l`](../signed-descent-polygon/signed-descent-polygon-results.md),
and
[`BHC-R11`--`BHC-R13`](../borel-hall-categorification/borel-hall-results.md).

Maintained heuristic boundary:
[`IA structural principles and heuristics`](../ia-structural-heuristics.md)

Active compute companion:
[`IA14.2-CDIR-10`](../compute-directions/IA14.2-CDIR-10.md); theorem-first
absolute-phase legality frontier separating zero occupancy, zero-target
descent, and the zero-to-descent bridge; AP-1 proves the exact occupancy-period
firewall and AP-2 carrier-class specification is active; no computation
authorized

Latest completed compute companion:
[`IA14.2-CDIR-09`](../compute-directions/IA14.2-CDIR-09.md); full-state
deletion frontier through the FS-3c recurrent-defect and sampling-power stop

Frozen compute companion:
[`IA14.2-CDIR-07`](../compute-directions/IA14.2-CDIR-07.md); completed ND-0
target-isolation provenance, with no later phase opened

Paused compute companion:
[`IA14.2-CDIR-06`](../compute-directions/IA14.2-CDIR-06.md); completed
boundary calibration and early AR-1 provenance, with no active continuation

## 1. Reconciliation Decision

Direction 14.2 preserves Direction 14.1's full-determinant,
distinguished-target, cyclic-legality, absolute-phase, and integral-genealogy
architecture. It replaces the work policy.

The program is not a bound-led program. A bound is admissible when it is a
direct component of an exact closure argument—for example, incompatible upper
and lower rank inequalities forcing contradiction—or when a finite or
quantitative exploration names the general principle, mechanism, or extension
it is intended to expose. Range extension, constant improvement, or numerical
optimization without that explicit theoretical target is not progress.

Every theory round must consider both ends of one proposed mechanism:

```math
\boxed{
\begin{aligned}
\text{closure track: }&
\text{push the hard survivor toward exact row exclusion or descent},\\
\text{intractability track: }&
\text{test whether that same mechanism can analytically determine closure}.
\end{aligned}}
\tag{IA-14.2.1}
```

The two tracks are not competing programs and need not advance equally in
every return. A closure theorem narrows the survivor that the intractability
track must preserve; an exact insufficiency theorem prevents the closure track
from spending further effort on a carrier that cannot determine the
distinguished target. A discovery may also motivate a new theoretical route,
provided its relation to both fronts and the exact row target is made explicit.

## 2. Exact Target And Current Hard Survivor

Assume

```math
n=u+z,
\qquad
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D:=2^n-3^u>1.
\tag{IA-14.2.2}
```

Let $\mathcal L_{u,z}$ be the canonical legal bridges and
$\operatorname{CanWord}_{u,z}:=\{w(L):L\in\mathcal L_{u,z}\}$. The exact
row target is

```math
\boxed{
\operatorname{Hit}_{u,z}(D)=0
\iff
\nexists L\in\mathcal L_{u,z}
\text{ with }D\mid\rho(w(L)).}
\tag{IA-14.2.O1}
```

At every physical cut $j$, `XRS-R22` gives the canonical prefix--suffix
factorization and residues $\alpha_{j,r}(P)$ and $\beta_j(V)$. Hence

```math
\boxed{
\operatorname{Hit}_{u,z}(D)=0
\iff
\nexists(r,P,V)
\text{ canonical at }j
\text{ with }
[\alpha_{j,r}(P)+\beta_j(V)]_D=0.}
\tag{IA-14.2.O2}
```

`XRS-R23` proves that exact endpoint or displacement state reconstructs the
word. `XRS-R24` proves that scalar recutting repeats the same target count and
that phase-blind factor summaries do not determine the labeled alignment.
Those are closed routes, not open invitations to define more exact state.

The post-14.1 phase theorem gives the present hard survivor. For
$1\le\ell<n$, `RWZ-R32` defines the rooted mechanical factor graph
$\mathcal G_\ell^{\mathrm{mech}}$. On the displayed row, with the established
target-activated length $\ell_0$, every hypothetical aligned legal bridge
must satisfy

```math
\boxed{
|\mathcal C\setminus\mathcal A_{\ell_0}^{\mathrm{tr}}(L)|\le1
\qquad
\left(
\mathcal C\in\pi_0
(\mathcal G_{\ell_0}^{\mathrm{mech}})
\right).}
\tag{IA-14.2.S1}
```

This exact path-cover condition is necessary, not sufficient. Direction 14.2
asks whether the surviving path-cover class is structurally incompatible with
closure, whether the phase carrier is analytically incapable of proving that
incompatibility, or whether a targeted finite or quantitative analysis exposes
a general mechanism capable of extending beyond the displayed calculation.

## 3. Structural Relevance Gate

Quantitative or finite work is admissible in either of two roles:

1. **Closure squeeze.** The bound is an explicit premise in a route to exact
   contradiction, row exclusion, or proper positive legal descent, including
   incompatible inequalities such as $\operatorname{rank}>c$ and
   $\operatorname{rank}<c$ on the same survivor.
2. **Mechanism discovery.** The finite result or bound has an explicit general
   principle, structural mechanism, conjectural extension, or theorem target,
   together with a statement of how the finite work informs or tests it.

The following remain inadmissible: range extension, constant improvement,
optimization, census enlargement, or empirical pattern collection as ends in
themselves; treating a sharper number as progress without a closure or general
mechanism target; and presenting row-specific arithmetic without explaining
its proposed structural extension.

Existing bounds may therefore serve as evidence, premises, or discovery tools
when their exact theoretical role is stated. They do not independently prove
exclusion or intractability.

The exact emptiness statements (IA-14.2.O1)--(IA-14.2.O2) are not a bounding
program. They are the Boolean row-exclusion target. Future prompts and
returns must state them as emptiness or nonexistence, not disguise them as
numerical inequalities.

## 4. Paired-Consideration Protocol

Every theory handoff must choose one exact carrier $Q$ attached to the current
hard survivor. Examples include the rooted phase cover, a legal endpoint
arrangement, a target-sensitive correlation structure, an affine-semigroup
identity, an integral-genealogy relation, or a proposed lossy quotient.

The same round must address both questions, but it may make substantive
progress on only one of them.

### 4.1 Closure task

Assume a canonical aligned survivor and attempt to prove

```math
Q(W)\Longrightarrow
\text{contradiction, exact target exclusion, or proper positive legal descent}.
\tag{IA-14.2.3E}
```

The proof must retain the distinguished target, canonical root, cyclic
legality, and every positivity/integrality hypothesis needed by the claimed
conclusion.

### 4.2 Intractability task

For the same $Q$, attempt to prove one exact obstruction to that implication:

```math
\begin{cases}
\text{the target predicate does not factor through }Q,\\
Q\text{ admits target-changing aliases under the allowed operations},\\
\text{legal survivors realize the supposedly forbidden }Q\text{-state},\\
Q\text{ is reconstructive rather than genuinely lossy},\\
Q\text{ merely restates the endpoint identity or exact zero predicate},\\
\text{or the proposed analytic method class cannot distinguish closure.}
\end{cases}
\tag{IA-14.2.3I}
```

An intractability claim must name the observation map, allowed compositions,
domain, and target predicate. It must be an exact non-factorization,
indistinguishability, realizability, or equivalence theorem. Heuristic
difficulty, lack of a proof, failed examples, and complexity estimates do not
establish intractability.

### 4.3 Round synthesis

Each return should identify the carrier and survivor domain, distinguish proved
from conditional or heuristic claims, and explain what considering each front
revealed. Equal progress or a theorem on both fronts is not required. The
return may follow the strongest discovery, propose a new theoretical
direction, or leave one front open, but it must state how that choice affects
the other front and the exact row target.

## 5. Paired Front A — Mechanical Phase Survivor

Begin from the abstract path-cover condition (IA-14.2.S1). Its numerical
projections enter only through the structural relevance gate in Section 3.

### Closure side

Seek an exact theorem that one of the following is impossible for a
cycle-facing legal bridge:

- the temporal support endpoints induce a complete rooted path cover;
- canonical legality and integral genealogy coexist with that cover;
- every mechanical factor fiber is covered while the distinguished endpoint
  alignment persists; or
- a fully covered configuration avoids a proper positive legal deletion.

### Intractability side

In the same round, seek an exact theorem showing one of:

- broad legal families realize complete path covers;
- the path-cover quotient identifies words with different endpoint residues
  or labeled alignments;
- the cover is invariant under a transformation that changes the target
  relation;
- recovering enough information to decide alignment reconstructs the word;
  or
- the phase-cover statement is equivalent only to a necessary consequence
  and cannot factor the target predicate.

This front receives a focused connector-or-unavailability round before its
status is reconsidered. Component arithmetic may be developed only when it
serves an explicit closure squeeze or a stated general mechanism and extension
target.

## 6. Paired Front B — Target Alignment And Affine Identity

### Closure side

Seek an exact, independently derived incompatibility for

```math
[\alpha_{j,r}(P)+\beta_j(V)]_D=0
```

inside the canonical product language, or an affine-semigroup theorem ruling
out a canonical length-$n$, weight-$u$ identity return. A target-aligned pair
may also close the front by forcing a proper positive legal descent.

### Intractability side

For the same proposed invariant or analytic language, prove or refute exact
factorization of the labeled alignment predicate through it. Translation-
blind data, scalar recutting, and exact block state are already closed by
`XRS-R23`--`XRS-R24`; a successor must escape those theorems rather than
rename their inputs.

Fourier work is admitted only when it concerns exact labeled phase or an
exact non-factorization of the cancellation predicate. Magnitude estimates or
coefficient bounds require an explicit contradiction target or a named general
mechanism they are intended to expose.

## 7. Paired Front C — Lossy Quotient And Descent

### Closure side

A proposed quotient $Q$ must identify distinct legal words or states and
support the complete exact implication

```math
D\mid\rho(W)
\Longrightarrow
Q(W)\in\mathcal Z_Q
\Longrightarrow
\text{contradiction or proper positive legal descent}.
\tag{IA-14.2.4E}
```

Every sign, nonnegativity, $0/1$ incidence, ideal/filter closure,
containment, and decoding step must be proved.

### Intractability side

Attempt simultaneously to show that the target predicate does not factor
through $Q$, that the required decoder reconstructs the word, that distinct
legal target behaviors collide in $Q$, or that $\mathcal Z_Q$ merely imports
the original zero predicate. Any such theorem narrows or closes the quotient
route.

## 8. Active Debts And Work Order

| ID | Paired debt | Exact discharge |
|---|---|---|
| `IA-14.2/D1E` | Phase-survivor closure | Prove that every cycle-facing legal realization of (IA-14.2.S1) is impossible or forces proper positive legal descent. |
| `IA-14.2/D1I` | Phase-carrier unavailability | Prove exact realizability, aliasing, non-factorization, reconstructiveness, or tautology for the same phase carrier and declared operations. |
| `IA-14.2/D2E` | Distinguished alignment or affine identity | Exclude every canonical aligned pair on the declared row/family, or derive contradiction or proper descent from one. |
| `IA-14.2/D2I` | Alignment-method unavailability | Prove that the target predicate does not factor through the proposed invariant or analytic language under its declared compositions. |
| `IA-14.2/D3E` | Lossy closure or descent | Prove the full implication (IA-14.2.4E) with positivity and legality. |
| `IA-14.2/D3I` | Quotient unavailability | Prove collision, non-factorization, reconstructiveness, or endpoint tautology for the same quotient. |
| `IA-14.2/D4` | Tandem-round consideration | Consider both fronts and explain their interaction; balanced progress or a theorem on each front is not required. |
| `IA-14.2/D5` | Exact method-class intractability | For one fully specified observation algebra, prove composition-stable target nonidentifiability or exact equivalence to the original target predicate. |
| `IA-14.2/D6` | Compute gate | Admit only a separately authorized task with an explicit closure or general-principle target, exact witnesses, and a stated extension or falsification role. |

Work order:

1. run Front A as a connector-or-unavailability round while allowing
   structurally targeted quantitative discoveries;
2. route its exact survivor or newly exposed general mechanism into Front B
   rather than refining phase-graph arithmetic without a theorem target;
3. introduce Front C only for a demonstrably proper quotient with both paired
   tasks stated;
4. develop `D5` from exact observation algebras, never from resource or
   numerical lower bounds; and
5. require every handoff to consider both fronts under `D4`, without forcing a
   balanced or predetermined return structure.

## 9. Route Verdicts And Stop Rules

A carrier continues when the round proves a stronger exact closure implication,
an exact unavailability theorem, or a finite or quantitative result that
materially exposes a stated general mechanism or extension target.

A carrier closes when:

- the target predicate provably does not factor through it;
- its target-sensitive completion reconstructs the word or restates the
  endpoint identity;
- legal realizability defeats the proposed contradiction;
- it supplies neither an exact advance nor a credible explicit general
  mechanism target after both fronts are considered; or
- further work would consist only of numerical refinement without a closure
  squeeze or structural-extension purpose.

Full-row exclusion is claimed only after (IA-14.2.O1) or (IA-14.2.O2) is
proved, directly or through a valid proper descent. Full-row intractability is
claimed only relative to a fully specified analytic method class with an
exact composition-stable theorem. Direction 14.2 makes no claim of absolute
undecidability or generic computational hardness.

## 10. Computation Boundary

The active
[`IA14.2-CDIR-10`](../compute-directions/IA14.2-CDIR-10.md) begins from the
proved zero-control interface `EIS-R35e`. It treats zero occupancy
$\operatorname{Occ}_{E_D}(0)$ and zero-target descent $d_{E_D}(0)$ as
distinct predicates. A
descent-mediated closure must independently prove

```math
\operatorname{Occ}_{E_D}(0)=1\Longrightarrow d_{E_D}(0)=1;
```

otherwise an isolated zero remains possible. The companion first seeks an
occupancy-phase firewall and then admits only structurally defined,
non-tautological nonhomomorphic carriers strictly below full endpoint
reconstruction. `EIS-R35f` completes AP-1: on the certified $(27,17)$
translation orbit the occupancy-period subgroup is trivial, so every
sufficient homomorphic phase label retains all $D$ classes. AP-2
carrier-class specification is active; no concrete phase is authorized.

The completed
[`IA14.2-CDIR-09`](../compute-directions/IA14.2-CDIR-09.md) began from the
complete first-onset descent indicator and deleted target-anchored coordinates
adversarially. FS-1 gave exact opposite-label aliases after every one-bit
deletion in three declared phase charts and after every proper-CRT quotient.
FS-2's ten-block lattice left `AR`, `AS`, and `V` as minimal noninjective
finite separators on the reused first-onset row. FS-3a and FS-3b found no
independently complete mixed-label universe; FS-3c showed that the terminal
three-cell seam atom is recurrent but target-blind and that uniform collision
sampling has low power. The companion closed without a zero-fiber bridge.

The completed
[`IA14.2-CDIR-08`](../compute-directions/IA14.2-CDIR-08.md) proves that the
first endpoint multiplicity occurs at $n=21$ and the first comparable
equal-endpoint pair at $n=27$. It pairs this exact finite onset with the
composition-stable translation-blindness theorem, the trivial subgroup-phase
stabilizer on the certified $n=27$ orbit, and exact anchored-gauge
reconstruction.

Frozen
[`IA14.2-CDIR-07`](../compute-directions/IA14.2-CDIR-07.md) preserves the
completed ND-0 full-state target-isolation spike and its maximal constraint
stack. Its later phases did not open on the declared panel.

The paused
[`IA14.2-CDIR-06`](../compute-directions/IA14.2-CDIR-06.md) retains its exact
boundary-jet and completion-lattice calibration, covariant controls, and the
completed early AR-1 transition audits. Its simpler successive quotient-
ladder and bounded boundary-grammar continuation is inactive rather than
discarded.

Every future companion remains distinct from a preregistration or
authorization: each concrete phase requires a workspace-local
preregistration and separate explicit user authorization. Frozen
`IA14-CDIR-05` remains the exact finite reference audit; no unrun phase
transfers.

## 11. Frozen And Removed Direction-14.1 Work

Direction 14.1 is frozen with its exact theorem boundary intact. Its
absolute-phase, affine-identity, and proper-loss closure routes survive only
through the paired fronts above.

The following are removed from the active program as standalone goals:

- numerical refinement of `RWZ-R31`--`RWZ-R33` or `XRS-R25`--`XRS-R26`
  without an explicit contradiction or general-mechanism target;
- support, height, span, rank, plateau, scale, component-count, Fourier, or
  resource bounding pursued only for a sharper number;
- broader finite or higher-row searches without a named structural principle,
  falsification purpose, and intended extension; and
- theory rounds that ignore rather than merely fail to advance one of the two
  fronts.

State Packet 13.4 remains byte-unchanged. The post-13.4 theorem register
remains mathematical provenance and does not govern this strategy.
