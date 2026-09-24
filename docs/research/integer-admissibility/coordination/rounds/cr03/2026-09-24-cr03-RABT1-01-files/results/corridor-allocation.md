# RABT1 — Residual corridor allocation and integer boundary demand

Date: 2026-09-24. Status: candidate analytic statements with complete proofs below; independent review/promotion pending. This file follows the [results standard](../../../../../../results-file-standard.md). Shared comparison: **CR03-R0**, [primary receipt Entry 2](../../2026-09-24-cr03-RABT1-01-work.md), frozen at `32d5e452228f845071ddcc066934bcf8dd2f1ed1`, blob `c2def7037eb14af137ecbab37418a8b5ce92b75e`. Local section labels are not new canonical theorem IDs.

## Prior map before claims

| Claim | Strongest inspected prior | Relationship | Supplied delta / boundary | Disposition |
|---|---|---|---|---|
| Corridor transportation encoding | GC-R10–R11; TED1 section 2; REX1 readiness section 2 | duplicate / corollary | None claimed for ordinary table encoding | Import |
| Narrow-corridor support absorption | DX-R24; exact CR03-R0 hull; REX1 mixed-source caution | corollary / model-specific absorption | Under a stated geometric width gate the mixed equalities DO force one jointly conditioned legal support | Candidate proof A |
| Unit-drop factorization and rigidity | GC-R5/R7 assignment; saturated corridor encoding | specialization / structural corollary | Exact product by adjacent-level groups, closed projections, identified remaining exchange mode | Candidate proof B; not an integer obstruction alone |
| Joint arithmetic boundary allocation | DX-R24 separate neighbor tests; same-source R0; ordinary interval Hall | source-aware strengthening target; dominance unresolved for wide corridors | Exact discrete feasibility criterion after arithmetic endpoint choices, not a generic solver or added exact middle test | Candidate necessary condition C |
| Collective predecessor-height capacity/parity demand | DX-R24 modular support plus R0 histogram | corollary / new joint application | Count disjoint last-hidden positions AFTER consuming forced successors | Candidate proof D; full-seed strictness not supplied |
| Whole-row rejection / new noncoprime transfer | GC-R11 selecting cover; RR-CAR.16 | unresolved | All tuples/roots in a zero-covering class must reject | Not claimed |

No external historical novelty certification. A new notation or flow formulation is not claimed as a Collatz theorem. The potentially additional content is the precise discrete conditioning and its absorption/coverage boundary. Standard transportation geometry is only a comparison: De Loera and Kim, *Combinatorics and Geometry of Transportation Polytopes: An Update*, arXiv:1307.0124v1, section 2 (https://arxiv.org/html/1307.0124v1). The proofs below are supplied directly, without an external theorem needed as an unproved premise.

## Common context

Use R0's positive coprime domain, all terminal gaps and all-rise records. Work first with $R>0$. Consecutive original anchors $p_k,q_k$ in lifted cyclic order which are not prescribed adjacent rises delimit nonincreasing corridors. Put

```math
d_k=q_k-p_k-1,\qquad
\overline h_k=h_{p_k},\qquad \underline h_k=h_{q_k},\qquad
\underline h_k\le\overline h_k.
```

Zero-hidden-length corridors contain no allocation variable. The mechanical increment retains its canonical notation $a_t$; corridor endpoint heights are never denoted by that base. All count and corridor indices below are local.

The residual histogram is $c_h^{\mathrm{res}}=c_h-\#\{t\in A:h_t=h\}$. The exact legal completions correspond bijectively to integer tables $N_{k,h}\ge0$ with row sums $d_k$, column sums $c_h^{\mathrm{res}}$, supported on $\underline h_k\le h\le\overline h_k$, placing each row in decreasing height order. This is the reviewed R0-ALLOC encoding. It imposes NO integer itinerary by itself.

Fix ONE putative R0 witness and its actual common anchored integer tuple $x_A$. At each nonempty corridor define the forced first-hidden height and possible last-hidden heights

```math
s_k=\overline h_k+1+a_{p_k}-\nu_2(3x_{p_k}+1),
\qquad
P_k=\{r\in\mathcal H_{q_k-1}:
 j=1+a_{q_k-1}+r-\underline h_k\ge1,\ [2^jx_{q_k}]_9\in\{4,7\}\}.
\tag{CA.1}
```

The projection $\mathcal H$ is the exact geometric projection from CR03-R0, before arithmetic filtering. We do not change the original anchor set or iterate the neighbor tests. Every true zero must have first height $s_k$ and last height in $P_k$. Where $d_k=1$ these are the SAME position, counted once.

Define $\mathscr C_\theta(x_A)$ to be legal profiles in $\mathscr C_\theta$ with those first/last height conditions on EVERY corridor. This does not require that each profile's Green response have the fixed tuple $x_A$: it is an arithmetic-conditioned GEOMETRIC outer set. Its convex source hull is a possible stronger source-support requirement. In general

```math
\operatorname{conv}\{2^{-L}:L\in\mathscr C_\theta(x_A)\}
\subseteq
\mathscr P_\theta^{\mathrm{sat}}
\cap\{y_{p_k+1}=2^{-s_k},\ y_{q_k-1}\in\operatorname{conv}2^{-P_k}\},
\tag{CA.2}
```

but the reverse inclusion is not presumed. Zero soundness follows by taking the actual profile. Nonemptiness of the left hull alone is weaker than membership of the GIVEN source in it and weaker still than exact corridor realization.

## A. Narrow-corridor absorption of support conditioning

**Status: Proved candidate, pinned to CR03-R0.** Suppose every corridor with $d_k>0$ has $\overline h_k-\underline h_k\le1$. No bound on global height $H$, known zero-length drops or corridor length is imposed. Then EVERY R0 source $y$ at $x_A$ belongs to

```math
\operatorname{conv}\{2^{-L}:L\in\mathscr C_\theta(x_A)\}.
\tag{CA-A.1}
```

Thus ALL simultaneous first/last-height allocation screens are absorbed by R0 on this class. Further Hall inequalities on these unchanged boundary-height demands cannot strengthen the seed there.

**Proof.** Choose any convex representation of $y$ by same-record legal sources. In a singleton-height corridor all coordinates are fixed. Otherwise each hidden coordinate has height in $\{\underline h_k,\underline h_k+1\}$, hence its source value is one of the two corresponding dyadic values. A feasible successor equality to a dyadic power forces $s_k$ to be one of these two heights: any other integer height gives a source value outside the interval. Its source value is an EXTREME of the coordinate range. Equality of an average to that extreme forces every positive-weight supporting profile to have that first height.

For the predecessor, integrality modulo three in (CA.1) fixes the parity of $j$, hence the parity of $r$. Two adjacent integer heights have opposite parity, so $P_k$ has at most one element in the corridor range. Feasibility makes it a singleton. The source cut is therefore again equality to one of the two extreme source values, forcing every positive-weight profile to use that last height. The same finite supporting combination satisfies every such restriction simultaneously; no independent distributions are introduced. For $d_k=1$, feasible first/last equalities agree. This proves (CA-A.1).

The proof depends on the corridor's hidden-height span, not a claim that arbitrary dyadic means force support concentration. At a span of two, $2^{-1}=\frac13 2^0+\frac23 2^{-2}$; predecessor allowed heights can also share parity while straddling a forbidden intermediate height. This is the exact place the proof stops. The numerical convexity identity is not itself a full-R0 counterexample.

## B. Exact factorization of all narrow residual allocations

**Bound Result. Status: Proved candidate geometric specialization.** In A's domain remove all singleton-height corridors, subtracting $d_k$ from the corresponding residual height supply. Write the remaining supplies as $c'_h$. Each remaining corridor has interval $[h-1,h]$ for one $h\ge1$. Let $G_h$ be that group, $D_h=\sum_{k\in G_h}d_k$, and let $t_k$ be its number of high entries $h$. Define $T_0=0$ and

```math
T_h=\sum_{j=1}^hD_j-\sum_{j=0}^{h-1}c'_j\quad(1\le h\le H).
\tag{CA-B.1}
```

Subject to nonnegative supplies and the global total-supply identity, the exact legal allocation set is

```math
\prod_{h=1}^{H}\{(t_k)_{k\in G_h}\in\mathbb Z^{G_h}:
0\le t_k\le d_k,\quad\sum_{k\in G_h}t_k=T_h\}.
\tag{CA-B.2}
```

To include the boundary heights forced in A, replace $[0,d_k]$ by $[l_k,u_k]$: first high gives $l_k\ge1$; first low gives $u_k=0$; last high gives $l_k=d_k$; last low gives $u_k\le d_k-1$. Intersect all applicable bounds. Then feasibility is exactly nonnegative residual supplies and

```math
l_k\le u_k\quad\text{for every }k,\qquad
\sum_{k\in G_h}l_k\le T_h\le\sum_{k\in G_h}u_k\quad\text{for every }h.
\tag{CA-B.3}
```

For every member $k$ of a feasible group its EXACT possible integer range is

```math
\max\left(l_k,T_h-\sum_{j\ne k}u_j\right)
\le t_k\le
\min\left(u_k,T_h-\sum_{j\ne k}l_j\right),\qquad j\in G_h.
\tag{CA-B.4}
```

**Proof.** At height zero the balance equation is $c'_0=D_1-T_1$. At $h\ge1$ it is $c'_h=T_h+D_{h+1}-T_{h+1}$, with $D_{H+1}=T_{H+1}=0$. Telescoping solves these equations uniquely as (CA-B.1); total mass closes the highest equation. Once the totals $T_h$ are fixed, no count variable links different groups. A corridor's high entries form its unique initial block, proving the bijection and (CA-B.2). Its first/last conditions are exactly the displayed bounds. Integer intervals have every intermediate sum, by starting at all lower bounds and distributing the remaining units up to the upper bounds. This proves (CA-B.3). Fix $t_k$ and apply the same sum argument to the other coordinates, proving (CA-B.4).

The exact number of legal allocations is the product over $h$ of the coefficients of $\xi^{T_h}$ in $\prod_{k\in G_h}(\xi^{l_k}+\cdots+\xi^{u_k})$, with the indeterminate $\xi$ local to this sentence. This is a count identity, not an algorithmic-hardness or cost claim. Since distinct groups use disjoint source coordinates and their table choices are independent, their MAPPED exact source hull factors as the Cartesian product of their mapped group hulls. Within a group the count-to-source map is still nonlinear; do not replace its mapped hull by the image of a fractional box-sum set. Green/root constraints continue to couple the groups and do NOT inherit geometric independence.

### Rigidity and the surviving exchange mode

**Status: Proved candidate model consequence.** For a particular R0 witness $y$ with tuple $x_A$, suppose every interval (CA-B.4) for the corresponding conditioned allocation is a singleton. Then $y=2^{-L}$ for a single legal profile $L$, and its integer root implies exact full-word realization by PS/parity-cylinder divisibility:

```math
y\in\mathscr R^{\mathrm{CR03-R0}}(\theta,x),\quad
\text{all conditioned count ranges for its tuple are singletons}
\ \Longrightarrow\ y=2^{-L},\quad L\in\mathcal Z_{u,z},\quad x_L=x.
\tag{CA-B.5}
```

If this rigidity property holds for EVERY feasible R0 tuple of a given record/root, relation nonemptiness is equivalent to an actual zero completion there. This is exactness of a relaxation on a structural subclass, NOT an exclusion theorem for that subclass. The uniform hypothesis is not supplied merely by checking one conveniently chosen tuple.

**Proof.** A confines the source support to the conditioned carrier. The singleton coordinate ranges leave just one count table, hence one profile. The relation pins $\rho=Dx$ at a positive integer root, so its exact legal parity word is the actual closing itinerary. The reverse actual-zero inclusion is C6. In particular, all $d_k\le2$ suffices when all nonempty corridor spans are at most one: the first and last hidden positions exhaust each such corridor, with $d_k=1$ counted once. Singleton-height corridors may instead have arbitrary length and remain fixed.

Conversely, a nonrealizing R0 witness in A's domain requires a nonunique group in (CA-B.2). Some two distinct corridors at the SAME adjacent height pair must exchange high-level occupation while preserving $T_h$. Differences between bounded-sum integer vectors decompose into transfers of one unit from an excess coordinate to a deficit coordinate, staying within bounds. Thus the remaining geometric mode is cross-corridor plateau-length exchange, not peak movement, changing the rise set, or transfer between unrelated height groups. This gives the adversary a precise residual degree of freedom; it does not assert that such a mode can satisfy all integer/Green equations.

## C. Exact simultaneous boundary-allocation criterion at arbitrary height span

**Bound Result. Status: Proved candidate zero-necessary geometric projection.** Use all nonempty corridors, with no span restriction. Set the first height to $s_k$. For every $d_k=1$ require $s_k\in P_k$ and $s_k\in[\underline h_k,\overline h_k]$, and consume one copy of that height. For each $d_k\ge2$ select one $r_k\in P_k$ with $\underline h_k\le r_k\le s_k\le\overline h_k$. These are DISCRETE choices for the last hidden heights.

For a chosen vector $r$ define

```math
\widetilde c_h=c_h^{\mathrm{res}}
-\sum_{d_k=1}\mathbf1_{h=s_k}
-\sum_{d_k\ge2}(\mathbf1_{h=s_k}+\mathbf1_{h=r_k}),
\quad m_k=d_k-2,\quad I_k=[r_k,s_k]\cap\mathbb Z\quad(d_k\ge2).
\tag{CA-C.1}
```

Then $\mathscr C_\theta(x_A)$ is nonempty IF AND ONLY IF there is such a discrete vector $r$ for which all $\widetilde c_h\ge0$ and

```math
\sum_{k:\ I_k\subseteq[a,b]}m_k
\le\sum_{h=a}^{b}\widetilde c_h
\qquad(0\le a\le b\le H).
\tag{CA-C.2}
```

The total identity $\sum_h\widetilde c_h=\sum_k m_k$ is automatic from the original margins; retain it explicitly when applying the criterion to external data. Empty allowed sets, impossible first heights or negative supplies reject before these inequalities. Corridors with $m_k=0$ have no remaining demand.

**Proof.** A nonincreasing corridor has prescribed first maximum $s_k$ and last minimum $r_k$. Remove those two DISTINCT positions when $d_k\ge2$; each remaining height can lie anywhere in $[r_k,s_k]$, then is uniquely sorted. When $d_k=1$ remove only its one position. Thus the remaining problem is integer allocation from interval-supported rows of masses $m_k$ to heights of capacities $\widetilde c_h$.

Necessity of (CA-C.2) follows by counting rows trapped inside $[a,b]$. For sufficiency, the ordinary integral matching/augmenting-path argument says that each set of rows must have demand no greater than supply on the union of their permitted intervals. Any such union decomposes into disjoint integer intervals. Each selected row lies wholly within one component, and its demand is bounded by the sum of ALL rows whose intervals lie in that component. Apply (CA-C.2) to each component and sum. Hence every row-set capacity condition holds.

To verify the matching step directly, take a maximal partial integer assignment and follow alternating occupied/unoccupied row-height edges from any unfilled row. Either an unused height token is reached and the assignment augments by one, or the reached rows have more total demand than their reached neighbor capacities. The latter is exactly the condition just excluded. Repeating assigns all tokens integrally. Restore the removed endpoint positions and sort each corridor, recovering a same-record legal profile with the required boundary heights.

This proves the exact GEOMETRIC conditional projection without enumerating complete words. It is a finite disjunction over the last-height choices, not a claimed polynomial algorithm when their number grows. Ordinary interval Hall is credited as the combinatorial primitive, not claimed new. A given source must additionally lie in the corresponding conditioned source hull, and the full corridor states/targets must additionally be realizable. None follows from (CA-C.2).

### Zero-facing rejection and coverage boundary

For every genuine zero, the GC-R11 all-rise policy produces a record whose actual anchored tuple satisfies (CA-C.1–.2) for its actual last heights. Therefore failure for EVERY $r$ at one supplied tuple is a sound candidate tuple rejection. Failure for EVERY common tuple of a record/root rejects that root; all-root failure on a zero-covering record class would be row-family exclusion. The latter quantifiers have NOT been discharged here.

On narrow corridors A proves this entire boundary-allocation test is already implied by the seed, so it is NOT new separation there. At wider corridors, superiority to full R0 is unresolved until a complete R0-feasible same-record/root witness is removed or a separate new coverage theorem is established. A count-only example is not substituted for that witness.

## D. A cheap collective predecessor demand after successor consumption

**Bound Result. Status: Proved candidate necessary condition for zero tuples.** Consume one forced first-hidden position from every nonempty corridor:

```math
c_h^{\mathrm{after}}=c_h^{\mathrm{res}}-\sum_{d_k\ge1}\mathbf1_{h=s_k},
\qquad P'_k=P_k\cap[\underline h_k,s_k]\quad(d_k\ge2).
\tag{CA-D.1}
```

Negative remaining supply, a failed short-corridor equality, or any empty $P'_k$ rejects. For every height subset $B$,

```math
\#\{k:d_k\ge2,\ P'_k\subseteq B\}
\le\sum_{h\in B}c_h^{\mathrm{after}}.
\tag{CA-D.2}
```

These demands belong to distinct last-hidden positions, none of which is a previously consumed first-hidden position. Thus (CA-D.2) is not a sum of overlapping excursion costs. It is only a weaker screen than C because the unused interior positions also need allocation.

An immediate two-class version requires no enumeration of residue classes modulo six. Define $\epsilon_k\in\{0,1\}$ by

```math
(-1)^{\epsilon_k}\equiv
(-1)^{1+a_{q_k-1}-\underline h_k}x_{q_k}\pmod3.
\tag{CA-D.3}
```

Every allowed $r\in P_k$ has parity $\epsilon_k$. Consequently

```math
\#\{k:d_k\ge2,\epsilon_k=e\}
\le\sum_{h\equiv e\ (2)}c_h^{\mathrm{after}}
\qquad(e=0,1).
\tag{CA-D.4}
```

**Proof.** Inverse integrality is $2^{1+a_{q_k-1}+r-\underline h_k}x_{q_k}\equiv1\pmod3$, giving (CA-D.3). The actual last positions require the displayed height parities. Count those disjoint positions from the residual histogram after the known successor positions have consumed theirs. The stronger mod-nine unit filter can only reduce $P'_k$ and increase a subset demand. This is a common-inventory use of inherited arithmetic, not a new inverse-Collatz congruence.

## Scope and next mathematical discriminator

The substantive established structure is A/B: narrow residual corridors have exact group factorization, support conditioning is already forced, and the only nontrivial source-mixing mode is same-level cross-corridor plateau exchange. C/D turn the wide-corridor boundary arithmetic into a precise zero-necessary collective allocation obligation with correct shared supplies and no duplicate endpoints. Its strictness on the full wide-corridor R0 remains open.

Useful adverse outcome: C/D are absorbed on the exact narrow domain, so do not spend another round obtaining their Hall consequences there. For a genuine additional boundary-conditioning cut, look for a wide corridor with an interior dyadic mean or a discrete predecessor hole, while retaining all source/state clauses. Alternatively the narrow plateau-exchange mode is a sharply specified target for an arithmetic survivor or a more-than-one-generation incompatibility theorem. Neither branch assumes a row is excluded.

$R=0$ remains the mechanical singleton of R0 and is outside the positive-rise corridor allocation argument. No terminal-gap stratum was discarded: all endpoint formulas retain the actual $h_{u-1}=g-1$ and actual anchored states. No stationary proper-inventory inference, basin floor or noncoprime transfer is used.

Sources: [GC-R10–R11](../../../../../direct-exclusion/geometric-complexity/results/GC-rise-results.md), [DX-R24–R25](../../../../../direct-exclusion/preimage-cover/results/DX-phase-height-results.md), [canonical old model](../../../../../descent-completion/relative-response/results/RR-common-carrier-model.md), the [CR03-R0 receipt](../../2026-09-24-cr03-RABT1-01-work.md), [TED1 proposal](../../2026-09-24-cr03-TED1-01-prop.md) and [REX1 first-wave caution](../../2026-09-24-cr03-REX1-02-rev.md). No computational evidence is a proof premise. The notation/rigidity clarification after first publication changes no shared-model clause: lower/upper corridor heights now have distinct bases, and the per-witness versus uniform-tuple rigidity quantifiers are explicit.
