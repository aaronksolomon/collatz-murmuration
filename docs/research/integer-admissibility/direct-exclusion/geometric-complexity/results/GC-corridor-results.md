# GC-R12 — saturated corridor support and exchange geometry

Date: 2026-09-24. Status: Proved analytic results after independent REX1 mathematical review; placement under the maintainer-authorized CR03 integration. No worldwide novelty certification.

This file follows the [results standard](../../../../results-file-standard.md). [Independent verification and attribution](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md).

## Common Result Context

Use [the frozen CR03-R0 model](../../../descent-completion/relative-response/results/RR-saturated-carrier-model.md) and the canonical GC-R10–R11 bridge dictionary. The following geometric statements have no cycle-existence premise; their source-conditioning applications use the stated common integer tuple.


### Corridor notation

Use R0's positive coprime domain, all terminal gaps and all-rise records. Work first with $R>0$. Consecutive original anchors $p_k,q_k$ in lifted cyclic order which are not prescribed adjacent rises delimit nonincreasing corridors. Put

```math
d_k=q_k-p_k-1,\qquad
\overline h_k=h_{p_k},\qquad \underline h_k=h_{q_k},\qquad
\underline h_k\le\overline h_k.
\tag{GC-R12.aux1}
```

Zero-hidden-length corridors contain no allocation variable. The mechanical increment retains its canonical notation $a_t$; corridor endpoint heights are never denoted by that base. All count and corridor indices below are local.

The residual histogram is $c_h^{\mathrm{res}}=c_h-\#\{t\in A:h_t=h\}$. The exact legal completions correspond bijectively to integer tables $N_{k,h}\ge0$ with row sums $d_k$, column sums $c_h^{\mathrm{res}}$, supported on $\underline h_k\le h\le\overline h_k$, placing each row in decreasing height order. This is the reviewed R0-ALLOC encoding. It imposes NO integer itinerary by itself.

Fix ONE putative R0 witness and its actual common anchored integer tuple $x_A$. At each nonempty corridor define the forced first-hidden height and possible last-hidden heights

```math
s_k=\overline h_k+1+a_{p_k}-\nu_2(3x_{p_k}+1),
\qquad
P_k=\{r\in\mathcal H_{q_k-1}:
 j=1+a_{q_k-1}+r-\underline h_k\ge1,\ [2^jx_{q_k}]_9\in\{4,7\}\}.
\tag{GC-R12.Ctx.1}
```

The projection $\mathcal H$ is the exact geometric projection from CR03-R0, before arithmetic filtering. We do not change the original anchor set or iterate the neighbor tests. Every true zero must have first height $s_k$ and last height in $P_k$. Where $d_k=1$ these are the SAME position, counted once.

Define $\mathscr C_\theta(x_A)$ to be legal profiles in $\mathscr C_\theta$ with those first/last height conditions on EVERY corridor. This does not require that each profile's Green response have the fixed tuple $x_A$: it is an arithmetic-conditioned GEOMETRIC outer set. Its convex source hull is a possible stronger source-support requirement. In general

```math
\operatorname{conv}\{2^{-L}:L\in\mathscr C_\theta(x_A)\}
\subseteq
\mathscr P_\theta^{\mathrm{sat}}
\cap\{y_{p_k+1}=2^{-s_k},\ y_{q_k-1}\in\operatorname{conv}2^{-P_k}\},
\tag{GC-R12.Ctx.2}
```

but the reverse inclusion is not presumed. Zero soundness follows by taking the actual profile. Nonemptiness of the left hull alone is weaker than membership of the GIVEN source in it and weaker still than exact corridor realization.

## GC-R12 — narrow support absorption, factorization and rigidity

**Bound Result.** **Status: Proved.** RABT1 A/B supplies the support-level theorem and exact geometry. TIGR1 M3 follows from the same common supporting distribution and is consolidated here, not counted again.

### A. Narrow-corridor absorption of support conditioning

**Status: Proved , pinned to CR03-R0.** Suppose every corridor with $d_k>0$ has $\overline h_k-\underline h_k\le1$. No bound on global height $H$, known zero-length drops or corridor length is imposed. Then EVERY R0 source $y$ at $x_A$ belongs to

```math
\operatorname{conv}\{2^{-L}:L\in\mathscr C_\theta(x_A)\}.
\tag{GC-R12.A.1}
```

Thus ALL simultaneous first/last-height allocation screens are absorbed by R0 on this class. Further Hall inequalities on these unchanged boundary-height demands cannot strengthen the seed there.

**Proof.** Choose any convex representation of $y$ by same-record legal sources. In a singleton-height corridor all coordinates are fixed. Otherwise each hidden coordinate has height in $\{\underline h_k,\underline h_k+1\}$, hence its source value is one of the two corresponding dyadic values. A feasible successor equality to a dyadic power forces $s_k$ to be one of these two heights: any other integer height gives a source value outside the interval. Its source value is an EXTREME of the coordinate range. Equality of an average to that extreme forces every positive-weight supporting profile to have that first height.

For the predecessor, integrality modulo three in (CA.1) fixes the parity of $j$, hence the parity of $r$. Two adjacent integer heights have opposite parity, so $P_k$ has at most one element in the corridor range. Feasibility makes it a singleton. The source cut is therefore again equality to one of the two extreme source values, forcing every positive-weight profile to use that last height. The same finite supporting combination satisfies every such restriction simultaneously; no independent distributions are introduced. For $d_k=1$, feasible first/last equalities agree. This proves (GC-R12.A.1).

The proof depends on the corridor's hidden-height span, not a claim that arbitrary dyadic means force support concentration. At a span of two, $2^{-1}=\frac13 2^0+\frac23 2^{-2}$; predecessor allowed heights can also share parity while straddling a forbidden intermediate height. This is the exact place the proof stops. The numerical convexity identity is not itself a full-R0 counterexample.

### B. Exact factorization of all narrow residual allocations

**Bound Result.** **Status: Proved geometric specialization.** In A's domain remove all singleton-height corridors, subtracting $d_k$ from the corresponding residual height supply. Write the remaining supplies as $c'_h$. Each remaining corridor has interval $[h-1,h]$ for one $h\ge1$. Let $G_h$ be that group, $D_h=\sum_{k\in G_h}d_k$, and let $t_k$ be its number of high entries $h$. Define $T_0=0$ and

```math
T_h=\sum_{j=1}^hD_j-\sum_{j=0}^{h-1}c'_j\quad(1\le h\le H).
\tag{GC-R12.B.1}
```

Subject to nonnegative supplies and the global total-supply identity, the exact legal allocation set is

```math
\prod_{h=1}^{H}\{(t_k)_{k\in G_h}\in\mathbb Z^{G_h}:
0\le t_k\le d_k,\quad\sum_{k\in G_h}t_k=T_h\}.
\tag{GC-R12.B.2}
```

To include the boundary heights forced in A, replace $[0,d_k]$ by $[l_k,u_k]$: first high gives $l_k\ge1$; first low gives $u_k=0$; last high gives $l_k=d_k$; last low gives $u_k\le d_k-1$. Intersect all applicable bounds. Then feasibility is exactly nonnegative residual supplies and

```math
l_k\le u_k\quad\text{for every }k,\qquad
\sum_{k\in G_h}l_k\le T_h\le\sum_{k\in G_h}u_k\quad\text{for every }h.
\tag{GC-R12.B.3}
```

For every member $k$ of a feasible group its EXACT possible integer range is

```math
\max\left(l_k,T_h-\sum_{j\ne k}u_j\right)
\le t_k\le
\min\left(u_k,T_h-\sum_{j\ne k}l_j\right),\qquad j\in G_h.
\tag{GC-R12.B.4}
```

**Proof.** At height zero the balance equation is $c'_0=D_1-T_1$. At $h\ge1$ it is $c'_h=T_h+D_{h+1}-T_{h+1}$, with $D_{H+1}=T_{H+1}=0$. Telescoping solves these equations uniquely as (GC-R12.B.1); total mass closes the highest equation. Once the totals $T_h$ are fixed, no count variable links different groups. A corridor's high entries form its unique initial block, proving the bijection and (GC-R12.B.2). Its first/last conditions are exactly the displayed bounds. Integer intervals have every intermediate sum, by starting at all lower bounds and distributing the remaining units up to the upper bounds. This proves (GC-R12.B.3). Fix $t_k$ and apply the same sum argument to the other coordinates, proving (GC-R12.B.4).

The exact number of legal allocations is the product over $h$ of the coefficients of $\xi^{T_h}$ in $\prod_{k\in G_h}(\xi^{l_k}+\cdots+\xi^{u_k})$, with the indeterminate $\xi$ local to this sentence. This is a count identity, not an algorithmic-hardness or cost claim. Since distinct groups use disjoint source coordinates and their table choices are independent, their MAPPED exact source hull factors as the Cartesian product of their mapped group hulls. Within a group the count-to-source map is still nonlinear; do not replace its mapped hull by the image of a fractional box-sum set. Green/root constraints continue to couple the groups and do NOT inherit geometric independence.

#### Rigidity and the surviving exchange mode

**Status: Proved model consequence.** For a particular R0 witness $y$ with tuple $x_A$, suppose every interval (GC-R12.B.4) for the corresponding conditioned allocation is a singleton. Then $y=2^{-L}$ for a single legal profile $L$, and its integer root implies exact full-word realization by PS/parity-cylinder divisibility:

```math
y\in\mathscr R^{\mathrm{CR03-R0}}(\theta,x),\quad
\text{all conditioned count ranges for its tuple are singletons}
\ \Longrightarrow\ y=2^{-L},\quad L\in\mathcal Z_{u,z},\quad x_L=x.
\tag{GC-R12.B.5}
```

If this rigidity property holds for EVERY feasible R0 tuple of a given record/root, relation nonemptiness is equivalent to an actual zero completion there. This is exactness of a relaxation on a structural subclass, NOT an exclusion theorem for that subclass. The uniform hypothesis is not supplied merely by checking one conveniently chosen tuple.

**Proof.** A confines the source support to the conditioned carrier. The singleton coordinate ranges leave just one count table, hence one profile. The relation pins $\rho=Dx$ at a positive integer root, so its exact legal parity word is the actual closing itinerary. The reverse actual-zero inclusion is C6. In particular, all $d_k\le2$ suffices when all nonempty corridor spans are at most one: the first and last hidden positions exhaust each such corridor, with $d_k=1$ counted once. Singleton-height corridors may instead have arbitrary length and remain fixed.

Conversely, a nonrealizing R0 witness in A's domain requires a nonunique group in (GC-R12.B.2). Some two distinct corridors at the SAME adjacent height pair must exchange high-level occupation while preserving $T_h$. Differences between bounded-sum integer vectors decompose into transfers of one unit from an excess coordinate to a deficit coordinate, staying within bounds. Thus the remaining geometric mode is cross-corridor plateau-length exchange, not peak movement, changing the rise set, or transfer between unrelated height groups. This gives the adversary a precise residual degree of freedom; it does not assert that such a mode can satisfy all integer/Green equations.

### Interior pins and common-inventory propagation

**Additional analytic corollary of the support and group-factorization assertions above, not a new observation rule.** In a narrow corridor of pair $\{h-1,h\}$, an additional sound exact source equality at hidden position j (one-based) to height h gives $t_k\ge j$; equality to height h-1 gives $t_k\le j-1$. As in the support-concentration assertion above, these are extreme source values and hence restrict EVERY profile in a common supporting combination. For any collection of such supported pins, update the lower bound by their maximum high-position index and the upper bound by their minimum low-position index minus one. The exact projection formula in the group-factorization assertion above then forces further high/low positions across OTHER corridors of the same group.

**Proof.** The high entries form exactly the initial block of length t_k. Therefore membership of position j is equivalent to the displayed bound. Intersect these integer intervals, then apply the already proved box-sum projection. Every range endpoint is attained by an integer allocation, so no stronger coordinate bound follows from these count constraints alone. Replacing the original bounds by these exact ranges changes no feasible allocation and is idempotent. This is geometric propagation of a sound arithmetic pin, not free iteration of additional integer transitions and not a change to R0.

This explains how a local arithmetic restriction can have a collective consequence: it consumes a fixed group total and fixes another corridor's plateau, even when that corridor was not directly observed. It remains possible that a new integer test used to obtain the pin is itself inherited; attribution must be retained.


## Scope

The support-concentration theorem implies every supported marginal-moment inequality on its narrow domain. It does not assert nonemptiness of the integer relation, arbitrary wide-corridor absorption, or exclusion of a rigid true-zero fiber. No bound on global height or corridor length is imposed by the local span gate.

## Evidence and status boundary

**Compute Support.** The proofs are analytic. Independent bounded checks and their exact limitations are recorded in the [REX1 audit](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md) and its [run record](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-files/run.md). These checks are supporting evidence, not a separately promoted empirical result, formal verification, or a substitute for the proofs.
