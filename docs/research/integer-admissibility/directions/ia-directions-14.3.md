# Integer Admissibility Directions 14.3 — Structural Severity Junction

Date: 2026-09-01

Status: frozen predecessor as of 2026-09-01; superseded by Direction 14.4

Active successor:
[`IA Direction 14.4`](./ia-directions-14.4.md)

Frozen predecessor:
[`IA Direction 14.2`](./ia-directions-14.2.md)

Theorem basis:
[`RWZ-R20`, `RWZ-R24`, and `RWZ-R29`--`RWZ-R34`](../root-word-zero-exclusion/root-word-zero-exclusion-results.md),
[`XRS-R23`--`XRS-R31`](../cross-row-structure/cross-row-structure-results.md),
[`EIS-R35a`--`EIS-R36`](../endpoint-image-tractability/endpoint-image-results.md),
[`SDP-R18l`](../signed-descent-polygon/signed-descent-polygon-results.md),
and
[`BHC-R12`--`BHC-R13`](../borel-hall-categorification/borel-hall-results.md).

Maintained heuristic boundary:
[`IA structural principles and heuristics`](../ia-structural-heuristics.md).

Active compute companion:
[`IA14.3-CDIR-11`](../compute-directions/IA14.3-CDIR-11.md), the adversarial
structural-survivor capacity program; SC-1a completed with threshold cubes on
all three declared modeled rows, closing that stack and pausing the companion
at the next-theorem gate.

Completed predecessor:
[`IA14.2-CDIR-10`](../compute-directions/IA14.2-CDIR-10.md), which closed the
declared phase-chart, anchored-affine, and one-cell-family deletion carriers
without producing a proper nonreconstructive zero-control carrier.

## 1. Reconciliation Decision

Direction 14.3 preserves Direction 14.2's full-determinant, distinguished-
target, canonical-root, cyclic-legality, absolute-phase, and integral-
genealogy architecture. It changes the work order after the completed
absolute-phase carrier program.

The paired closure--intractability discipline remains in force. The new
closure emphasis consists of two peer programs at one structural-severity
junction:

```math
\boxed{
\begin{aligned}
\mathrm{SJ\!-\!S}:\quad&
\text{prove that the exact zero-necessary structural survivor class has}\\
&\text{insufficient capacity, or is empty, without evaluating the target;}\\
\mathrm{SJ\!-\!R}:\quad&
\text{assume a minimal canonical zero and force internal recurrence}\\
&\text{giving a proper neutral legal descendant.}
\end{aligned}}
\tag{IA-14.3.1}
```

The programs have equal research standing. Their execution order is
conditional: the cheapest exact lower-capacity attack on `SJ-S` runs first.
Its surviving degrees of freedom either close that severity stack or become
the adversarial input to `SJ-R`.

The completed AP-2a--AP-2c probe outcomes remain supporting evidence until
their abstract components are promoted. They motivate this strategy but are
not invoked as unproved universal lower bounds.

## 2. Exact Target And Hard Boundary

Assume

```math
n=u+z,
\qquad
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D:=2^n-3^u>1.
\tag{IA-14.3.2}
```

Let $\mathcal L_{u,z}$ be the canonical legal bridges and let
$E_D:\mathcal L_{u,z}\to\mathbb Z/D\mathbb Z$ be the canonical endpoint
map. The target remains

```math
\boxed{
\operatorname{Hit}_{u,z}(D)=0
\iff
\nexists L\in\mathcal L_{u,z}:E_D(L)=0.}
\tag{IA-14.3.O1}
```

Exact endpoint or displacement state reconstructs the word by `XRS-R23`;
phase-blind scalar recutting does not identify the labeled target by
`XRS-R24`; and the complete anchored Hasse difference field reconstructs the
endpoint map by `EIS-R35c`. A closing theorem must therefore use an
independently restricted structural class or a conditional recurrence
mechanism rather than another endpoint presentation.

The strongest current severity inputs include:

- maximal target-scale cyclic factor complexity for a hypothetical displayed-
  row affine identity (`RWZ-R20.4`);
- the mechanical absolute-phase path cover and its displayed $2$--$7$--$9$
  spectrum (`RWZ-R32`--`RWZ-R33`, `XRS-R26`);
- macroscopic cycle-facing temporal support and bottom-cell floors
  (`SDP-R18l`); and
- the displayed neutral-containment survivor at generator rank at least $23$
  (`RWZ-R29`--`RWZ-R30`).

These conditions are exact only on their stated domains. Their conjunction is
not currently known to be empty or to force descent.

## 3. Shared Structural Gate

Every round must declare one endpoint-independent structural class
$\mathcal S_{n,u}$ and prove, rather than assume, its relation to a
hypothetical zero. The declaration must state:

1. whether $\mathcal S_{n,u}$ is rooted or canonical;
2. whether every canonical zero belongs to it;
3. whether all $n$ rooted rotations of a zero belong to it;
4. which conditions are rotation-invariant, root-covariant, or canonical-
   root only;
5. which conditions are independent rather than restatements of the endpoint
   identity; and
6. the exact legal, positivity, integrality, and genealogy hypotheses.

No capacity comparison may use the rooted threshold $n$ without the full
rooted-inclusion statement. On a canonical-only class the closure target is
literal emptiness.

`XRS-R28` is the mandatory adversarial baseline. On the displayed row it
constructs a $(z-2)$-dimensional fixed-support legal cube with complete
transport cover and unit endpoint changes. Thus legality, fixed support, and
complete phase coverage alone have enormous capacity. A successor severity
stack must add a zero-necessary condition not already constant on that cube.

## 4. Program SJ-S — Severity-Only Capacity

### 4.1 Closure target

Put

```math
\operatorname{RootZero}_{n,u}
:=
\{\operatorname{rot}^j(W):
W\in\operatorname{CanZero}_{u,z}(D),\ 0\le j<n\}.
\tag{IA-14.3.S0}
```

For a rooted class satisfying the shared gate, seek

```math
\boxed{
\operatorname{RootZero}_{n,u}\subseteq\mathcal S_{n,u},
\qquad
|\mathcal S_{n,u}|<n.}
\tag{IA-14.3.S1}
```

For a canonical-only class, seek

```math
\boxed{
\operatorname{CanZero}_{u,z}(D)\subseteq\mathcal S_{n,u},
\qquad
\mathcal S_{n,u}=\varnothing.}
\tag{IA-14.3.S2}
```

Small density, generic sparsity, an average bound, or a finite zero-free
calibration row does not discharge either target.

### 4.2 Adversarial lower-capacity task

Before attempting an upper bound, seek an explicit injection

```math
\{0,1\}^k\hookrightarrow\mathcal S_{n,u}.
\tag{IA-14.3.S3}
```

If $2^k\ge n$, the declared rooted capacity target fails on that domain. A
scalable $k=\Omega(n)$ construction closes the corresponding severity stack
far more strongly. Every cube edge must be a decoded legal modification, not
an abstract occupancy toggle.

### 4.3 Upper-capacity task

Only after the lower-capacity attack fails may the program count the survivor
class exactly or derive a transfer, recurrence, automaton, decision-diagram,
or spectral upper bound. The calculation must preserve the adversarial row or
family maximum. Sampling cannot certify an orbit threshold or emptiness.

## 5. Program SJ-R — Conditional Recurrence And Descent

Let $I$ be an inclusion-minimal canonical zero ideal. Then no nonempty proper
subideal is zero. The desired connector is

```math
\boxed{
\begin{aligned}
&E_D(I)=0
+\text{ canonical legality}
+\text{ integral genealogy}
+\text{ forced mechanical coverage}\\
&\hspace{20mm}\Longrightarrow
\exists\,\varnothing\ne J\subsetneq I:E_D(J)=0.
\end{aligned}}
\tag{IA-14.3.R1}
```

The preferred bounded-rank form produces an upper filter
$F=I\setminus J$ with

```math
D\mid S_+(F),
\qquad
1\le\operatorname{gen}(F)\le22,
\tag{IA-14.3.R2}
```

which meets the existing displayed-row rank exclusion. An arbitrary-rank
connector is also closing if it supplies a proper positive legal child and
can be iterated well-foundedly.

No recurrence computation opens until an exact return state $R$ is proved to
satisfy

```math
R(a)=R(b),\quad a<b
\Longrightarrow
\text{the intervening cells form a proper legal neutral filter}.
\tag{IA-14.3.R3}
```

This gate prevents a repeated target-blind summary from being mistaken for
descent.

## 6. Active Debts

| ID | Debt | Exact discharge |
|---|---|---|
| `IA-14.3/S0` | Structural inclusion and rooting | Prove the canonical-zero and, when used, rooted-rotation inclusion for the declared survivor class. |
| `IA-14.3/S1` | Adversarial survivor capacity | Construct a legal survivor cube or other exact lower-capacity family, or prove that the declared attack cannot reach the threshold. |
| `IA-14.3/S2` | Severity upper bound | Prove (IA-14.3.S1) or (IA-14.3.S2) for the declared class. |
| `IA-14.3/R0` | Typed recurrence state | Prove (IA-14.3.R3) with containment, legality, positivity, and integrality. |
| `IA-14.3/R1` | Forced recurrence | Prove that every hard survivor repeats the typed state in the required order. |
| `IA-14.3/R2` | Neutral-descent closure | Produce the proper zero child, preferably through (IA-14.3.R2), and complete well-founded descent. |
| `IA-14.3/I0` | Method boundary | For every failed carrier or severity stack, state the exact observation class, allowed compositions, and counterfamily. |
| `IA-14.3/C0` | Compute gate | Admit only exact lower-capacity witnesses, exact counts, or mechanism-discriminating finite models under a separate preregistration and authorization. |

## 7. Work Order And Junction

1. consolidate the AP-2 method boundary and state the common structural class;
2. run the `SJ-S` adversarial lower-capacity attack first;
3. if an extensive survivor family appears, stop upper-bound work on that
   stack and route its free modes into `SJ-R`;
4. if free modes collapse toward the exact threshold, continue `SJ-S` by
   exact counting before opening a recurrence computation;
5. open an `SJ-R` compute companion only after debt `R0` is proved; and
6. reconcile the two programs after one decisive round on each open lane.

The order is operational, not a ranking of scientific importance.

## 8. Stop Rules And Scope

A severity stack closes when it admits an exact threshold-sized counterfamily,
retains positive asymptotic entropy, fails zero inclusion, or imports the
endpoint predicate. It continues only after an exact survivor-capacity
collapse or a new independently justified condition.

A recurrence route closes when its state equality does not imply a legal
neutral filter, hard survivors admit arbitrarily long collision-free state
sequences, or its decoder reconstructs the endpoint without producing
descent. It continues only after a proved return-state connector or exact
forced-recurrence theorem.

Direction 14.3 claims no absolute proof-complexity lower bound, generic
computational hardness, or zero-fiber exclusion. Full closure is claimed only
after (IA-14.3.O1) is proved directly or through a valid proper descent.

Every concrete computation requires a workspace-local preregistration and
separate user authorization.
