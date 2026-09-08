# TRA-01 — Tractable Row Atlas And Synchronization Program

Date: 2026-09-06

Status: frozen; superseded by [TRA-02](./tra-directions-02.md). Initial static
census and small wrapped games completed; not an IA program epoch. Finite outcomes,
symbolic consequences and the next connector are recorded in
[work entries 2--5](../tractable-row-atlas-work.md#entry-2-static-census-and-acceptance-replay).

Canonical notation:
[IA symbol glossary](../../ia-canonical-symbol-glossary.md).

Theorem basis:
[endpoint-image results](../../endpoint-image-tractability/endpoint-image-results.md),
[target-fiber results](../../target-fiber-testing/target-fiber-testing-results.md),
[root-word zero results](../../root-word-zero-exclusion/root-word-zero-exclusion-results.md),
[cross-row results](../../cross-row-structure/cross-row-structure-results.md),
and
[RLL results](../../../rho-local-ladder/rho-local-ladder-results-v3.md).

Finite audit basis:
[root-phase census](../../target-fiber-testing/compute-returns/2026-09-04-TFT-rp0-01.md)
and
[FRLL return computation](../../fiberwise-rll/compute-returns/FRLL-c01-01.md).

Local compute companion:
[`TRA01-CDIR-01`](../compute-directions/TRA01-CDIR-01.md).

## 1. Verdict And Purpose

The tractable-row system is not fully mapped.  Existing exact computation
determines the static canonical endpoint map on every positive coprime row
through $n=28$, but it does not determine all target classes together with
their legal-cover, certificate, rerooting, RLL, and synchronized-state
dynamics.

The reviewed finite baseline is

```math
31\text{ rows},
\qquad
4{,}646{,}114\text{ canonical ideals},
\qquad
n\le28.
\tag{TRA-D01.1}
```

Zero is absent on all $31$ rows.  `TFT-R6` explains $22$ cases by the root
interval test.  The remaining root-allowed missing-zero rows are

```math
\begin{gathered}
(8,5,3),(13,8,5),(18,11,7),(21,13,8),(22,13,9),\\
(23,14,9),(27,16,11),(27,17,10),(28,17,11).
\end{gathered}
\tag{TRA-D01.2}
```

Only $(22,13,9)$ currently has a dedicated analytic residual exclusion,
`TFT-R19`.  Thus eight exactly observed residual exclusions lack an
identified mechanism.  Seven of the nine rows in (TRA-D01.2) already satisfy
$W_{u,z}>D$, where the binary $W_{u,z}<D$ game is inapplicable.

No proved theorem says that a complete small-row mechanism atlas cannot
inform larger rows.  `TFT-R22` says instead that the $W_{u,z}<D$ binary game
does not directly reach the cycle-facing wrapped regime.  Finite regularity
is therefore a discovery target, not evidence of transport until it has an
$n$-independent statement and proof.

The purpose of this workspace is to produce one of:

```math
\boxed{
\begin{aligned}
&\text{a complete finite mechanism taxonomy with exact coverage limits},\\
&\text{a proper zero-selective connector surviving matched-hole controls},\\
&\text{a generic family law explaining zero and nonzero holes together},\\
&\text{or a precise reconstruction/non-firing boundary for the tested data.}
\end{aligned}}
\tag{TRA-D01.3}
```

## 2. Common Row Context

Unless a node states otherwise, fix

```math
u,z\in\mathbb Z_{>0},
\qquad
n=u+z,
\qquad
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D=2^n-3^u>1.
\tag{TRA-D01.4}
```

Let

```math
P:=P_{u,z},
\qquad
\mathcal J:=J(P),
\qquad
\mathscr M_{u,z}:=\{S_+(I):I\in\mathcal J\},
\qquad
W_{u,z}:=S_+(P).
\tag{TRA-D01.5}
```

By `EIS-R6`, the flat endpoint is

```math
E_D(I)=1+\kappa_DS_+(I)\pmod D,
\qquad
t_D(a):=[\kappa_D^{-1}(a-1)]_D.
\tag{TRA-D01.6}
```

Here $[\cdot]_D$ is the representative in $\{0,\ldots,D-1\}$ and
$\kappa_D$ is the established row unit.  Every local datum must retain the
row, root, and coordinate type; rooted numerators, flat endpoints, integral
states, quotient variables, and target phases are never silently identified.

## 3. Exact All-Target Coordinate

For $0\le t<D$, define the permitted integral lifts and their occupancy word

```math
\begin{aligned}
Q_{u,z}(t)
&:=\{q\in\mathbb Z_{\ge0}:t+qD\le W_{u,z}\},\\
\operatorname{LiftOcc}_{u,z}(t;q)
&:=\mathbf1_{\{t+qD\in\mathscr M_{u,z}\}},
\qquad q\in Q_{u,z}(t).
\end{aligned}
\tag{TRA-D01.7}
```

The proved injectivity of $I\mapsto S_+(I)$ gives a unique ideal $I_{t,q}$
for every occupied lift.  Hence

```math
E_D^{-1}(a)
=
\{I_{t_D(a),q}:q\in Q_{u,z}(t_D(a)),
\operatorname{LiftOcc}_{u,z}(t_D(a);q)=1\}.
\tag{TRA-D01.8}
```

This classifies every target, uniformly across $W_{u,z}<D$ and
$W_{u,z}>D$:

| Class | Exact discriminator |
|---|---|
| root-test excluded | $Q_{u,z}(t)=\varnothing$ |
| residual hole | $Q_{u,z}(t)\ne\varnothing$ and $\operatorname{LiftOcc}_{u,z}(t;\cdot)\equiv0$ |
| singleton fiber | $\sum_q\operatorname{LiftOcc}_{u,z}(t;q)=1$ |
| collision fiber | $\sum_q\operatorname{LiftOcc}_{u,z}(t;q)\ge2$ |

Zero is a distinguished target mark on this classification, not a separate
replacement for it.  A missing target has no fiber-internal geometry; its
defined data are its lift word, nearest attained masses, exact cut profile,
certificate behavior, and matched occupied or missing controls.

For $h\ge1$, the collision-lag statistic

```math
C_h(u,z)
:=
\sum_{t=0}^{D-1}
\sum_{\substack{q\in Q_{u,z}(t)\\q+h\in Q_{u,z}(t)}}
\operatorname{LiftOcc}_{u,z}(t;q)
\operatorname{LiftOcc}_{u,z}(t;q+h)
\tag{TRA-D01.9}
```

counts equal-endpoint ideal pairs whose positive masses differ by $hD$.
Higher joint lift products classify triple and larger fibers.

## 4. What Counts As A Row-Dynamics Map

Completeness is layer-indexed.  A row is not called fully mapped merely
because every endpoint has been enumerated.

| Layer | Exact object | Completion condition |
|---|---|---|
| `L0` row arithmetic | $(n,u,z,D)$, primality status, $W_{u,z}/D$, theorem gates, enumeration cost | every scalar and gate exact |
| `L1` target ecology | (TRA-D01.7)--(TRA-D01.9), target classes, fiber multiplicities | every $t\in[0,D-1]$ classified without sampling |
| `L2` marked fibers | ideal rank, comparability, symmetric difference, boundary antichains, legal marks | every occupied lift marked |
| `L3` legal covers | $I\lessdot I\cup\{g\}$ with $\Delta S_+=s_+(g)$, phase increment, and lift carry | complete labelled Hasse transition graph or certified quotient |
| `L4` cyclic roots | every necklace, all rotations, rooted residues, critical-type word, rotation resonance | every rooted orbit represented |
| `L5` ambient flows | RLL edges, reachability, returns, and endpoint coupling | exact graph within the declared object cap; FRLL results remain separately owned |
| `L6` certificates | arbitrary-width cut index, pivot costs, adaptive policy states, transcript decoder | every exact cut-profile class dispositioned |
| `L7` synchronization | same-necklace repeated-type triples and proper state/transport constraints | every eligible triple classified at every declared tier |

The per-row coverage matrix has entries in

```math
\{\text{complete},\text{partial},\text{not run},
  \text{inapplicable},\text{output-limited},\text{model-invalid}\}.
\tag{TRA-D01.10}
```

The present $n\le28$ baseline certifies all `L0` data and the static endpoint
occupancy and multiplicity component of `L1`.  `TRA-C0` must still determine
which lift words and collision lags can be recovered losslessly from the
durable sources before marking all of `L1` complete.  Some rows have stronger
partial coverage, notably the
[FRLL return classification](../../fiberwise-rll/compute-returns/FRLL-c01-01.md)
on $(21,13,8)$ and the adaptive target game on $(22,13,9)$, but there is no
joint `L0`--`L7` census.

## 5. Exact Quotients And Controls

Only proved equivalences may reduce the atlas:

1. quotient rooted words by cyclic rotation through the canonical necklace
   section, while retaining every rooted rotation as marked data;
2. use $a\leftrightarrow t_D(a)$ only as an exact relabelling;
3. in $W_{u,z}<D$, use the `TFT-R15` mass-gap equivalence;
4. at arbitrary width, quotient targets only when their complete `TFT-R21`
   cut-index profiles agree on every legal state;
5. quotient by a poset automorphism only when it preserves every $s_+$ cell
   weight; and
6. store coincident measured profiles as alias classes while retaining target
   identity, multiplicity, and zero membership.

Reversal, complement, target translation, determinant factor, and equal
marginal statistics are not assumed symmetries.  Nonzero residual holes are
the primary controls for zero; occupied targets with matched lift capacity
and local phase geometry are secondary controls.  Artificial translation of
the endpoint map tests target-blindness only and is not evidence about the
canonical zero target.

## 6. Domain Tiers

The program distinguishes three domains.

### 6.1 Exact row registry

For every positive coprime row with $n\le100$, compute only cheap exact row
arithmetic, theorem gates, $W_{u,z}/D$, $t_D(0)$, determinant status, and
rigorous enumeration-cost bounds.

### 6.2 Complete dynamics tier

Exhaustively enumerate every row satisfying preregistered limits on canonical
objects, rooted rotations, Hasse edges, and policy states.  Limits are fixed
before endpoint outcomes are inspected.  The current complete static core is
the $31$-row baseline (TRA-D01.1); higher layers may have a smaller exact
domain and must say so.

### 6.3 Sampled structural tier

For rows outside the exact limits, a uniform fixed-weight rooted word followed
by canonical rotation gives a uniform legal-necklace sample in the coprime
primitive domain.  Sampling may estimate prevalence and feature
distributions.  It cannot certify a hole, establish zero absence, or complete
a row.

Every domain must be stratified, rather than pooled, by:

```math
\begin{gathered}
D\text{ proved prime/composite/unresolved},\qquad
W_{u,z}<D,\ W_{u,z}\approx D,\ W_{u,z}>D,\\
\text{zero root-test status},\qquad
\text{critical and less-critical slopes},\qquad
\text{complete versus sampled coverage}.
\end{gathered}
\tag{TRA-D01.11}
```

An empty intersection of hard conditions is a coverage gap, not permission to
substitute a friendlier row.

## 7. Outcome Tree

### `TRA-0` — Coverage And Representation

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `TRA-0E` | all required exact strata have validated representatives | completion matrix, hashes, exact counts | `TRA-1` |
| `TRA-0B` | a required layer exceeds its preregistered cap | first excluded row and output lower bound | exact lower layers plus sampled upper layer; `TRA-5` |
| `TRA-0G` | a hard stratum has no representative | exact empty-stratum certificate | retain separate stratum; forbid pooled claim |
| `TRA-0A` | word, necklace, bridge, ideal, mass, or endpoint maps disagree | minimal typed mismatch | repair model before downstream work |

### `TRA-1` — Full Lift-Fiber Ecology

Run the root-allowed missing-zero rows and the hardest wrapped controls first,
then complete the declared exact domain.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `TRA-1Z` | zero has a replicated exact profile shared by no nonzero hole | full profile and nearest matched controls | `TRA-2`, `TRA-3`, and symbolic extraction |
| `TRA-1A` | zero shares its complete declared profile with a nonzero hole | smallest alias and complete alias class | `TRA-2` and `TRA-3` |
| `TRA-1G` | excluded targets form a nonzero generic family | exact family partition and extremizers | generic image theorem target; `TRA-2` |
| `TRA-1R` | zero differs only by raw phase, root status, or a decoder-equivalent label | earliest decoder and matched target | reconstruction boundary; `TRA-3` control |
| `TRA-1N` | the required matched-hole or replicated-row controls do not exist | exact missing control stratum and nearest available controls | underpowered outcome; enlarge the exact tier without a uniqueness claim |
| `TRA-1X` | exact target output is too large | completed ranges, rigorous remaining counts, first blocked row | compact interval/gap representation; `TRA-5` |

The expected adverse outcome is `TRA-1A` or `TRA-1G`, not zero uniqueness.

### `TRA-2` — Fiber And Transition Mechanics

Occupied fibers carry `L2`--`L5` marks directly; holes do not.  To compare
all targets on one exact domain, let $G$ be a declared ideal-labelled Hasse
or RLL graph and define

```math
\begin{aligned}
\operatorname{dist}_t(I)
&:=\min_{q\in\mathbb Z}|S_+(I)-(t+qD)|,\\
\mathcal N_t^G(r)
&:=G[\{I:\operatorname{dist}_t(I)\le r\}],
\qquad r\in\mathbb Z_{\ge0}.
\end{aligned}
```

The target-conditioned object is the exact filtration
$\{\mathcal N_t^G(r)\}_{r\ge0}$ with preregistered vertex and edge marks.
It is defined for holes and occupied targets alike; at $r=0$ it recovers the
actual fiber.  A derived separator is proper only if its reported transcript
does not encode $t$, the ideal, the rooted word, or the full endpoint map.
Otherwise it is finite row description, not a zero connector.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `TRA-2S` | a replicated nonreconstructive target-neighborhood invariant separates residual zero from every matched hole | invariant, proof obligations, adversarial controls | symbolic connector audit |
| `TRA-2G` | a transition law classifies a generic hole or collision family | exact family and transition quotient | local row-image theorem target |
| `TRA-2A` | zero remains aliased after every proper declared mark | smallest alias and residual feature entropy | `TRA-3` and method-boundary synthesis |
| `TRA-2R` | separation begins only after full phase, ideal, word, or endpoint reconstruction | earliest decoder and transcript | reconstruction boundary |
| `TRA-2N` | every proper target-neighborhood statistic is constant, empty, or otherwise insensitive | complete non-firing profile and worst survivor | close the declared statistic class |
| `TRA-2X` | transition graph exceeds the exact cap | completed subgraph, growth certificate, worst unresolved state | certified quotient or `TRA-5` |

### `TRA-3` — All-Target Adaptive Certificate Game

Use the `TFT-R21` arbitrary-width cut index from the start when
$W_{u,z}>D$.  Properness is transcript-level: the accumulated adaptive
history must not reconstruct the target phase, ideal, rooted word, or full
endpoint query.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `TRA-3E` | zero is root-test excluded | exact `TFT-R6` certificate and row stratum | analytic baseline only; no deeper policy-uniqueness claim |
| `TRA-3P` | a root-allowed residual zero has a proper rejecting policy absent for all matched residual holes | minimal policy and nonreconstruction certificate | symbolic zero connector |
| `TRA-3G` | one proper policy rejects a generic hole class | exact class and policy | generic certificate theorem only |
| `TRA-3A` | zero and a nonzero hole have identical complete game profiles | policy-class alias and worst survivor | target-blindness boundary |
| `TRA-3R` | rejection first needs singleton leaves or reconstructive transcript | earliest decoder and terminal policy | reconstruction boundary |
| `TRA-3N` | a sound lossy policy never rejects the declared query | worst survivor and value bound | non-firing boundary for that policy class |
| `TRA-3X` | policy state space exceeds the cap | certified bounds and maximal-freedom survivor | theory compression debt or `TRA-5` |

### `TRA-4` — Same-Necklace Three-Root Synchronization

This is the first zero-specific high-complexity lane, but it is run beside,
not instead of, the all-target atlas.

For a prefix of length $j$ and weight $k$, `EIS-R1.2` gives

```math
\rho(w^{(j)})\equiv3^k2^{-j}\rho(w)\pmod D.
\tag{TRA-D01.12}
```

Put $g_{j,k}:=\gcd(D,2^j-3^k)$.  The immediate resonance consequence to be
formally audited before compute is

```math
\rho(w^{(j)})\equiv\rho(w)\pmod D
\iff
\frac{D}{g_{j,k}}\mid\rho(w).
\tag{TRA-D01.13}
```

For three roots relative to one base root, with resonance divisors $g_1,g_2$,
the algebraically permitted rotation-invariance subgroup is

```math
\frac{D}{\gcd(g_1,g_2)}\mathbb Z/D\mathbb Z,
```

of order $\gcd(g_1,g_2)$.  This is not an occupancy claim.  Under prime-$D$
and the explicit `RWZ-R17.1` proper-multiplier gate, a distinct
same-necklace repeated rooted target is equivalent to zero.  Composite
partial resonances supply the natural nonzero controls.  Adjacent-root
equality is already the exact zero projector `RWZ-R1`.  These rooted
$\rho$-collisions are separately typed from flat $E_D$ fibers, which contain
only the canonical representative of each necklace.

For three distinct cyclic cuts $r_1,r_2,r_3$ of one common critical type, fix
the cyclic orientation

```math
w^{(r_1)}=B_1B_2B_3,
```

and let $B_i$ have length $\ell_i$ and weight $v_i$.  The full necklace and
arcs are hidden replay witnesses, not observable carrier data.  For each
two-edge spanning tree $T$, the symbolic preflight must define an observation
transcript $\sigma_h(T)$ and its compatible hidden carrier set
$\mathcal C_h(\sigma_h(T))$.  A tier is proper on a record only when the
transcript leaves both the full necklace and full-$D$ endpoint phase
non-singleton.

Audit the nested necessary systems:

1. `G0`: the common critical type and ordered arc length/weight data, defined
   on every common-context row; retain `EIS-R22b.1` separately as the
   forced-triple gate and keep full arc words hidden;
2. `G1`: pairwise-distinct positive states associated to the three declared
   critical prefixes and suffixes, in the licensed intrinsic window,
   satisfying capped `EIS-R29a` data or uncapped `EIS-R29b` data only under
   its displayed hypotheses, together with applicable pair budgets and joint
   triple types;
3. `G2`: add the `EIS-R23b` root congruences, retaining every CRT candidate
   unless `EIS-R23d` proves absolute pinning;
4. `G3`: add a two-edge spanning tree of `XRS-R39`, for example

   ```math
   2^{\ell_1}x_2-3^{v_1}x_1=\rho(B_1),
   \qquad
   2^{\ell_2}x_3-3^{v_2}x_2=\rho(B_2),
   \tag{TRA-D01.14}
   ```

   and audit all three spanning trees separately; and
5. `G4`: add the omitted third edge as a reconstructive control.

Composing all three edges gives the full-lap identity

```math
Dx_1=\rho(w^{(r_1)}).
\tag{TRA-D01.15}
```

Therefore first rejection at `G4` is reconstruction, not a connector.
`EIS-R29` is imposed only as a hypothetical-zero necessary system; it is not
asserted of generic nonzero triples.

For a geometric triple $\tau$, write $\mathcal S_{G3}(\tau,T)$ for the state
tuples surviving tree $T$.  A proper universal selector has quantifiers

```math
\forall\tau\ \exists T,
\qquad
\mathcal S_{G3}(\tau,T)=\varnothing.
\tag{TRA-D01.15a}
```

The adverse quantifiers are

```math
\exists\tau\ \forall T,
\qquad
\mathcal S_{G3}(\tau,T)\ne\varnothing,
\tag{TRA-D01.15b}
```

where the surviving state tuple may differ with $T$.  Requiring one tuple to
survive all trees would already impose all three edges and collapse to `G4`.
The selected tree must be a function only of the declared observable
transcript; evaluating or accumulating several tree outcomes must itself pass
the transcript-level nonreconstruction audit.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `TRA-4U` | every forced triple has a proper empty selector at `G1`--`G3` | minimal unsatisfied cores, selected trees, and carrier ambiguity | symbolic forbidden-triple theorem |
| `TRA-4P` | only specified triple types or arc strata survive | complete forbidden/surviving taxonomy | type theorem or exact extension |
| `TRA-4F` | some $\tau$ has a nonempty `G3` survivor set for every $T$, allowing different tuples | one minimal and one maximum-freedom survivor per tree, with free phases | scalable survivor/counterfamily search |
| `TRA-4V` | a complete row satisfying `EIS-R22b.1` has no `G0` triple | minimal necklace/type replay failure and gate proof | theorem or representation validation failure; `TRA-4M` |
| `TRA-4I` | no `G0` triple occurs without the forced-triple gate, or none is observed under sampled coverage | exact failed gate and coverage type | inapplicable or underpowered outcome |
| `TRA-4N` | eligible triples exist but `G1`--`G3` cause no attrition | redundancy certificate | non-firing conclusion for the declared tier |
| `TRA-4R` | rejection begins at `G4` or an earlier transcript already reconstructs | earliest decoder and reconstruction certificate | method-boundary conclusion |
| `TRA-4X` | exact carrier or state enumeration exceeds its cap | completed triples, rigorous unresolved count, and maximal-freedom frontier | `TRA-0B`; exact lower tier plus `TRA-5` |
| `TRA-4M` | a relaxation drops a necessary case or mixes coordinate types | minimal typed counterexample | repair or retire the model |

The expected worst branch is `TRA-4F`; it is a successful outcome when the
tree-indexed free modes are preserved precisely enough for a parameterized
theory family.

### `TRA-5` — Scale And Transport

Every pattern proposed for transport must be restated without $n\le100$ and
audited against:

```math
\begin{gathered}
D\text{ prime},\qquad W_{u,z}>D,\qquad
\text{full-}D\text{ phase},\qquad
\text{actual quotient windows},\\
\text{cyclic genealogy},\qquad
\text{transcript-level nonreconstruction},\qquad
\text{the cycle-facing }z\text{-scale}.
\end{gathered}
\tag{TRA-D01.16}
```

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `TRA-5T` | an exact $n$-independent law survives every gate | theorem statement, dependencies, smallest proof debt | theory proof; only later strategy reconciliation |
| `TRA-5L` | law is exact only in a bounded, subcritical, composite, or root-excluded regime | maximal proved domain and first failed gate | retain as local theory |
| `TRA-5F` | an exact larger-row counterexample occurs | smallest counterexample and broken hypothesis | revise or close the transport claim |
| `TRA-5S` | only sampled statistical stability remains | estimates, uncertainty, strata, non-extrapolation boundary | finite evidence only |
| `TRA-5N` | proposed statistic is vacuous or non-firing at scale | worst survivor and sensitivity bound | close that statistic |

## 8. Active Order

The program begins adversarially:

1. reconcile the existing $n\le28$ static artifacts into the `L0`--`L7`
   completion matrix without re-enumeration when durable hashes suffice;
2. build the full lift, gap, collision, and cut-profile atlas, starting with
   the unexplained root-allowed zero targets and wrapped controls;
3. prove the resonance preflight (TRA-D01.13) and type-check `G0`--`G4`;
4. test candidate tier `G3` first while measuring all lower tiers, retaining
   only records whose carrier transcript passes the properness audit;
5. build legal-cover, cyclic, and RLL coupling on the same adversarial rows;
6. classify arbitrary-width adaptive games by exact cut-profile class; and
7. extend only surviving formulations through the $n\le100$ row registry and
   stratified structural samples.

Steps 4--6 are parallel research lanes after the common atlas, not a linear
claim that one must succeed before the others are meaningful.

## 9. Claim And Stop Boundary

No finite no-hit observation is a zero-exclusion theorem.  No sampled row is
complete.  No `G4` rejection is a proper three-root connector.  No target
separation depending on a decoded phase, ideal, word, or full endpoint is a
lossy invariant.

Pause a lane only after it exports one of:

- a proved or sharply stated proper connector;
- an exact generic family law;
- a smallest counterexample or parameterized survivor;
- a transcript reconstruction theorem;
- a non-firing theorem for the declared method class; or
- an exact output/decision lower bound with the unresolved domain stated.

Promotion into an IA direction, a theoretical-results file, or an
empirical-results file requires a separate review under the repository
governance rules.
