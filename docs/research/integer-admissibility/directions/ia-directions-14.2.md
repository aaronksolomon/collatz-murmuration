# Integer Admissibility Directions 14.2 — Paired Closure And Intractability

Date: 2026-08-26

Status: active theorem-delta IA strategy; no numerical bounding work; no
active compute companion; no computation authorized by this file

Frozen predecessor:
[`IA Direction 14.1`](./ia-directions-14.1.md)

Accepted reconciliation:
[`IA 14.2 paired-track reset`](../snapshots/ia14.2-paired-reset-2026-08-26.md)

Theorem basis:
[`RWZ-R1`, `RWZ-R20`, `RWZ-R24`, and `RWZ-R29`--`RWZ-R33`](../root-word-zero-exclusion/root-word-zero-exclusion-results.md),
[`XRS-R20`--`XRS-R26`](../cross-row-structure/cross-row-structure-results.md),
[`EIS-R26`--`EIS-R34`](../endpoint-image-tractability/endpoint-image-results.md),
[`SDP-R18l`](../signed-descent-polygon/signed-descent-polygon-results.md),
and
[`BHC-R11`--`BHC-R13`](../borel-hall-categorification/borel-hall-results.md).

Maintained heuristic boundary:
[`IA structural principles and heuristics`](../ia-structural-heuristics.md)

## 1. Reconciliation Decision

Direction 14.2 preserves Direction 14.1's full-determinant,
distinguished-target, cyclic-legality, absolute-phase, and integral-genealogy
architecture. It replaces the work policy.

The program is not a numerical-bounds program. Existing numerical bounds are
retained as proved historical results, but they are no longer active inputs,
debts, objectives, progress measures, or success criteria. They may point to
a structural phenomenon worth explaining; no future round may improve,
combine, extrapolate, optimize, or extend them as an end in itself.

Every theory round must work both ends of one proposed mechanism:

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

The two tracks are not competing programs. A closure theorem narrows the
survivor that the intractability track must preserve; an exact insufficiency
theorem prevents the closure track from spending further effort on a carrier
that cannot determine the distinguished target.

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
does not seek sharper sizes, counts, spans, support thresholds, component
censuses, or related numerical consequences. It asks only whether the
surviving path-cover class is structurally incompatible with closure, or
whether the phase carrier is analytically incapable of proving that
incompatibility.

## 3. No-Bounds Firewall

The following work is inadmissible under Direction 14.2:

1. improving, extending, combining, or optimizing a numerical bound;
2. deriving new support, height, span, rank, component-count, growth-rate,
   asymptotic, resource, or finite-range estimates;
3. treating a larger constant, stronger exponent, longer range, or sharper
   census as progress toward exclusion or intractability;
4. opening a computation whose purpose is to discover, test, or sharpen such
   a bound;
5. using existing numerical results as the main engine or discharge condition
   of a new theory route; or
6. presenting a row-specific arithmetic refinement without an independently
   stated exact structural implication.

Existing bounds may be cited only as pointers to a structural object,
failure mode, alias, survivor, or conjectural exact mechanism. A new theorem
is admissible only when its principal conclusion is qualitative and exact:
nonexistence, incompatibility, descent, realizability, non-factorization,
indistinguishability, reconstructiveness, or tautology.

The exact emptiness statements (IA-14.2.O1)--(IA-14.2.O2) are not a bounding
program. They are the Boolean row-exclusion target. Future prompts and
returns must state them as emptiness or nonexistence, not disguise them as
numerical inequalities.

## 4. Mandatory Tandem-Round Protocol

Every theory handoff must choose one exact carrier $Q$ attached to the current
hard survivor. Examples include the rooted phase cover, a legal endpoint
arrangement, a target-sensitive correlation structure, an affine-semigroup
identity, an integral-genealogy relation, or a proposed lossy quotient.

The same round must perform both tasks.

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

### 4.3 Required round return

Every return must contain:

1. the shared carrier $Q$ and exact survivor domain;
2. the strongest proved closure implication, if any;
3. the strongest proved exact insufficiency or realizability theorem, if any;
4. the interaction between the two conclusions;
5. the surviving premise after both attacks; and
6. a route verdict: continue, narrow, bifurcate, or close the carrier.

A one-sided return is incomplete. A closure attempt without an exact
availability audit may not set the next route. An intractability claim without
a simultaneous closure attempt may not close the route.

## 5. Paired Front A — Mechanical Phase Survivor

Use the abstract path-cover condition (IA-14.2.S1), not its numerical
projections.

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

This front receives one connector-or-unavailability round before its verdict
is reconsidered. No refinement of its component arithmetic is admissible.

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
exact non-factorization of the cancellation predicate. Magnitude estimates
and coefficient bounds are prohibited.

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
| `IA-14.2/D4` | Tandem-round integrity | Supply both sides, their interaction, the surviving premise, and a route verdict in every theory return. |
| `IA-14.2/D5` | Exact method-class intractability | For one fully specified observation algebra, prove composition-stable target nonidentifiability or exact equivalence to the original target predicate. |
| `IA-14.2/D6` | Compute gate | Admit only a separately authorized exact structural falsification or realizability task serving both sides of a paired theorem; numerical bounding work is forbidden. |

Work order:

1. run Front A once as a connector-or-unavailability round;
2. route its exact survivor into Front B rather than refining phase-graph
   arithmetic;
3. introduce Front C only for a demonstrably proper quotient with both paired
   tasks stated;
4. develop `D5` from exact observation algebras, never from resource or
   numerical lower bounds; and
5. reject any handoff that does not satisfy `D4`.

## 9. Route Verdicts And Stop Rules

A carrier continues only if the paired round proves either a stronger exact
closure implication or an exact unavailability theorem that materially
narrows the admissible closure mechanism.

A carrier closes when:

- the target predicate provably does not factor through it;
- its target-sensitive completion reconstructs the word or restates the
  endpoint identity;
- legal realizability defeats the proposed contradiction;
- it supplies neither an exact closure advance nor an exact analytic-
  availability boundary in the paired round; or
- further work would consist of numerical refinement.

Full-row exclusion is claimed only after (IA-14.2.O1) or (IA-14.2.O2) is
proved, directly or through a valid proper descent. Full-row intractability is
claimed only relative to a fully specified analytic method class with an
exact composition-stable theorem. Direction 14.2 makes no claim of absolute
undecidability or generic computational hardness.

## 10. Computation Boundary

There is no active compute companion. Frozen `IA14-CDIR-05` remains the exact
finite reference audit; no unrun phase transfers.

A future `IA14.2-CDIR-06` may be proposed only after a paired theory round
defines:

1. one exact carrier and survivor domain;
2. the closure statement the task could falsify;
3. the intractability or realizability statement it could falsify;
4. exact witnesses preserved for both outcomes; and
5. a nonnumerical stop rule.

Any such companion still requires explicit user authorization. It may seek an
exact counterexample, alias, realizability certificate, or symbolic identity.
It may not estimate, optimize, extend, or search for numerical bounds.

## 11. Frozen And Removed Direction-14.1 Work

Direction 14.1 is frozen with its exact theorem boundary intact. Its
absolute-phase, affine-identity, and proper-loss closure routes survive only
through the paired fronts above.

The following are removed from the active program:

- numerical refinement of `RWZ-R31`--`RWZ-R33` or `XRS-R25`--`XRS-R26`;
- support, height, span, rank, plateau, scale, and component-count bounding;
- magnitude-only Fourier work;
- aggregate resource-budget lower bounds;
- broader finite or higher-row searches intended to suggest a bound; and
- any theory round addressing only closure or only intractability.

State Packet 13.4 remains byte-unchanged. The post-13.4 theorem register
remains mathematical provenance and does not govern this strategy.
