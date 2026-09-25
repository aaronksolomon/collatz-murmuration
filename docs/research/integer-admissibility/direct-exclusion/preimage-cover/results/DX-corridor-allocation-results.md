# DX-R26 — common arithmetic boundary allocation

Date: 2026-09-24. Status: Proved analytic results after independent REX1 mathematical review; placement under the maintainer-authorized CR03 integration. No worldwide novelty certification.

This file follows the [results standard](../../../../results-file-standard.md). [Independent verification and attribution](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md).

## Common Result Context

Use [CR03-R0](../../../descent-completion/relative-response/results/RR-saturated-carrier-model.md) and [GC-R12](../../geometric-complexity/results/GC-corridor-results.md). The statements below are exact conditional GEOMETRIC projections or necessary capacity screens, not a converse for the given Green source or an integer itinerary.

### Corridor notation

Use R0's positive coprime domain, all terminal gaps and all-rise records. Work first with $R>0$. Consecutive original anchors $p_k,q_k$ in lifted cyclic order which are not prescribed adjacent rises delimit nonincreasing corridors. Put

```math
d_k=q_k-p_k-1,\qquad
\overline h_k=h_{p_k},\qquad \underline h_k=h_{q_k},\qquad
\underline h_k\le\overline h_k.
\tag{DX-R26.aux1}
```

Zero-hidden-length corridors contain no allocation variable. The mechanical increment retains its canonical notation $a_t$; corridor endpoint heights are never denoted by that base. All count and corridor indices below are local.

The residual histogram is $c_h^{\mathrm{res}}=c_h-\#\{t\in A:h_t=h\}$. The exact legal completions correspond bijectively to integer tables $N_{k,h}\ge0$ with row sums $d_k$, column sums $c_h^{\mathrm{res}}$, supported on $\underline h_k\le h\le\overline h_k$, placing each row in decreasing height order. This is the reviewed R0-ALLOC encoding. It imposes NO integer itinerary by itself.

Fix ONE putative R0 witness and its actual common anchored integer tuple $x_A$. At each nonempty corridor define the forced first-hidden height and possible last-hidden heights

```math
s_k=\overline h_k+1+a_{p_k}-\nu_2(3x_{p_k}+1),
\qquad
P_k=\{r\in\mathcal H_{q_k-1}:
 j=1+a_{q_k-1}+r-\underline h_k\ge1,\ [2^jx_{q_k}]_9\in\{4,7\}\}.
\tag{DX-R26.Ctx.1}
```

The projection $\mathcal H$ is the exact geometric projection from CR03-R0, before arithmetic filtering. We do not change the original anchor set or iterate the neighbor tests. Every true zero must have first height $s_k$ and last height in $P_k$. Where $d_k=1$ these are the SAME position, counted once.

Define $\mathscr C_\theta(x_A)$ to be legal profiles in $\mathscr C_\theta$ with those first/last height conditions on EVERY corridor. This does not require that each profile's Green response have the fixed tuple $x_A$: it is an arithmetic-conditioned GEOMETRIC outer set. Its convex source hull is a possible stronger source-support requirement. In general

```math
\operatorname{conv}\{2^{-L}:L\in\mathscr C_\theta(x_A)\}
\subseteq
\mathscr P_\theta^{\mathrm{sat}}
\cap\{y_{p_k+1}=2^{-s_k},\ y_{q_k-1}\in\operatorname{conv}2^{-P_k}\},
\tag{DX-R26.Ctx.2}
```

but the reverse inclusion is not presumed. Zero soundness follows by taking the actual profile. Nonemptiness of the left hull alone is weaker than membership of the GIVEN source in it and weaker still than exact corridor realization.

## DX-R26 — simultaneous boundary allocation and residual capacity

**Bound Result.** **Status: Proved.** Ordinary interval Hall is an imported combinatorial primitive; the application retains the same state-dependent boundary choices and shared supplies.

### C. Exact simultaneous boundary-allocation criterion at arbitrary height span

**Bound Result.** **Status: Proved zero-necessary geometric projection.** Use all nonempty corridors, with no span restriction. Set the first height to $s_k$. For every $d_k=1$ require $s_k\in P_k$ and $s_k\in[\underline h_k,\overline h_k]$, and consume one copy of that height. For each $d_k\ge2$ select one $r_k\in P_k$ with $\underline h_k\le r_k\le s_k\le\overline h_k$. These are DISCRETE choices for the last hidden heights.

For a chosen vector $r$ define

```math
\widetilde c_h=c_h^{\mathrm{res}}
-\sum_{d_k=1}\mathbf1_{h=s_k}
-\sum_{d_k\ge2}(\mathbf1_{h=s_k}+\mathbf1_{h=r_k}),
\quad m_k=d_k-2,\quad I_k=[r_k,s_k]\cap\mathbb Z\quad(d_k\ge2).
\tag{DX-R26.C.1}
```

Then $\mathscr C_\theta(x_A)$ is nonempty IF AND ONLY IF there is such a discrete vector $r$ for which all $\widetilde c_h\ge0$ and

```math
\sum_{k:\ I_k\subseteq[a,b]}m_k
\le\sum_{h=a}^{b}\widetilde c_h
\qquad(0\le a\le b\le H).
\tag{DX-R26.C.2}
```

The total identity $\sum_h\widetilde c_h=\sum_k m_k$ is automatic from the original margins; retain it explicitly when applying the criterion to external data. Empty allowed sets, impossible first heights or negative supplies reject before these inequalities. Corridors with $m_k=0$ have no remaining demand.

**Proof.** A nonincreasing corridor has prescribed first maximum $s_k$ and last minimum $r_k$. Remove those two DISTINCT positions when $d_k\ge2$; each remaining height can lie anywhere in $[r_k,s_k]$, then is uniquely sorted. When $d_k=1$ remove only its one position. Thus the remaining problem is integer allocation from interval-supported rows of masses $m_k$ to heights of capacities $\widetilde c_h$.

Necessity of (DX-R26.C.2) follows by counting rows trapped inside $[a,b]$. For sufficiency, the ordinary integral matching/augmenting-path argument says that each set of rows must have demand no greater than supply on the union of their permitted intervals. Any such union decomposes into disjoint integer intervals. Each selected row lies wholly within one component, and its demand is bounded by the sum of ALL rows whose intervals lie in that component. Apply (DX-R26.C.2) to each component and sum. Hence every row-set capacity condition holds.

To verify the matching step directly, take a maximal partial integer assignment and follow alternating occupied/unoccupied row-height edges from any unfilled row. Either an unused height token is reached and the assignment augments by one, or the reached rows have more total demand than their reached neighbor capacities. The latter is exactly the condition just excluded. Repeating assigns all tokens integrally. Restore the removed endpoint positions and sort each corridor, recovering a same-record legal profile with the required boundary heights.

This proves the exact GEOMETRIC conditional projection without enumerating complete words. It is a finite disjunction over the last-height choices, not a claimed polynomial algorithm when their number grows. Ordinary interval Hall is credited as the combinatorial primitive, not claimed new. A given source must additionally lie in the corresponding conditioned source hull, and the full corridor states/targets must additionally be realizable. None follows from (DX-R26.C.2).

#### Zero-facing rejection and coverage boundary

For every genuine zero, the GC-R11 all-rise policy produces a record whose actual anchored tuple satisfies (DX-R26.C.1–.2) for its actual last heights. Therefore failure for EVERY $r$ at one supplied tuple is a sound candidate tuple rejection. Failure for EVERY common tuple of a record/root rejects that root; all-root failure on a zero-covering record class would be row-family exclusion. The latter quantifiers have NOT been discharged here.

On narrow corridors GC-R12 proves this entire boundary-allocation test is already implied by the seed, so it is NOT new separation there. At wider corridors, superiority to full R0 is unresolved until a complete R0-feasible same-record/root witness is removed or a separate new coverage theorem is established. A count-only example is not substituted for that witness.

### D. A cheap collective predecessor demand after successor consumption

**Bound Result.** **Status: Proved necessary condition for zero tuples.** Consume one forced first-hidden position from every nonempty corridor:

```math
c_h^{\mathrm{after}}=c_h^{\mathrm{res}}-\sum_{d_k\ge1}\mathbf1_{h=s_k},
\qquad P'_k=P_k\cap[\underline h_k,s_k]\quad(d_k\ge2).
\tag{DX-R26.D.1}
```

Negative remaining supply, a failed short-corridor equality, or any empty $P'_k$ rejects. For every height subset $B$,

```math
\#\{k:d_k\ge2,\ P'_k\subseteq B\}
\le\sum_{h\in B}c_h^{\mathrm{after}}.
\tag{DX-R26.D.2}
```

These demands belong to distinct last-hidden positions, none of which is a previously consumed first-hidden position. Thus (DX-R26.D.2) is not a sum of overlapping excursion costs. It is only a weaker screen than C because the unused interior positions also need allocation.

An immediate two-class version requires no enumeration of residue classes modulo six. Define $\epsilon_k\in\{0,1\}$ by

```math
(-1)^{\epsilon_k}\equiv
(-1)^{1+a_{q_k-1}-\underline h_k}x_{q_k}\pmod3.
\tag{DX-R26.D.3}
```

Every allowed $r\in P_k$ has parity $\epsilon_k$. Consequently

```math
\#\{k:d_k\ge2,\epsilon_k=e\}
\le\sum_{h\equiv e\ (2)}c_h^{\mathrm{after}}
\qquad(e=0,1).
\tag{DX-R26.D.4}
```

**Proof.** Inverse integrality is $2^{1+a_{q_k-1}+r-\underline h_k}x_{q_k}\equiv1\pmod3$, giving (DX-R26.D.3). The actual last positions require the displayed height parities. Count those disjoint positions from the residual histogram after the known successor positions have consumed theirs. The stronger mod-nine unit filter can only reduce $P'_k$ and increase a subset demand. This is a common-inventory use of inherited arithmetic, not a new inverse-Collatz congruence.


## Scope

A conditioned legal profile may exist at the wrong root and with the wrong source means. Excluding every discrete boundary choice at one tuple excludes that tuple; root rejection needs all common tuples, and covered-class rejection needs every relevant root. These quantifiers are not supplied by interval allocation alone.

## Evidence and status boundary

**Compute Support.** The proofs are analytic. Independent bounded checks and their exact limitations are recorded in the [REX1 audit](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md) and its [run record](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-files/run.md). These checks are supporting evidence, not a separately promoted empirical result, formal verification, or a substitute for the proofs.
