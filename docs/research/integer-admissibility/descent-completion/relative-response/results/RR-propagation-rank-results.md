# Exchange-rank structure, propagation contraction and a depth-two control

Date: 2026-09-26. Status: Canonical; proved results, with certificate support as identified below.
Primary provenance: ORCA3 PF14–PF17 and IBEX3 depth-two certificate. Independent review: REX1/01; bounded certificate additionally audited by ORCA3.


This file follows the [results standard](../../../../results-file-standard.md).

## Common Result Context

The domain and all original mean/root/tuple gates are those of the
[frozen CR03-R1 comparator](RR-screened-carrier-model.md), importing
[CR03-R0](RR-saturated-carrier-model.md) unchanged. Work on the positive
coprime core: $n>u>0$, $\gcd(n,u)=1$, $D=2^n-3^u>0$,
$m_t=\lfloor nt/u\rfloor$, $a_t=m_{t+1}-m_t-1$.
A record $\theta$ fixes the legal height profiles $L$, maximum $H$, histogram,
original rises and anchors $A$, and terminal stratum. One distribution on
complete profiles supplies $y_t=\mathbb E\,2^{-L_t}$ and the periodic response
$2^{1+a_t}v_{t+1}=3v_t+y_t$. At a support-pinned height $h_t$ write
$X_t=2^{h_t}v_t$; integrality is required at original anchors and
must be certified before propagation at any other phase. The root is $x=v_0$;
$\rho(L)$ denotes the deterministic numerator, so a deterministic zero at
root $x$ means $\rho(L)=Dx$. No support atom inherits the mean root.

The propagation semantics are fixed in [PCF-R0](RR-propagation-closed-model.md).

## RR-R54.1 — rank-one cycle-core synchronization

**Status: Proved.**

Suppose the post-peeling conservative residual graph uses FULL consecutive
height intervals, with the convention of [RR-R48.3](RR-rigidity-results.md),
and has exchange rank
```math
r_{\rm ex}=1.
\tag{RR-R54.1-eq1}
```
There is one shared adjacent-height cut crossed by the two potentially varying blocks $A,B$. Their high-side counts satisfy
```math
K_A+K_B=T.
\tag{RR-R54.1-eq2}
```
Thus one integer parameter $s=K_A$ determines both block count vectors, and monotonicity reconstructs the profiles. The carrier is a finite family
```math
\mathcal C=\{L^{(s)}:s\in T_A\}.
\tag{RR-R54.1-eq3}
```

If $\Phi(s)$ is the complete residual innovation vector, exact support/innovation admission is
```math
\boxed{
d\in\operatorname{conv}\{\Phi(s):s\in T_A\}.
}
\tag{RR-R54.1}
```
For full PCF admission, a representing distribution must ALSO reconstruct a
mean source satisfying every unchanged frozen mean/root/tuple gate.
The same distribution on $s$ supplies all block marginals. Independent local innovation intervals can therefore be strictly weaker.

For any linear innovation functional, equality with an exposed support maximum restricts every representing distribution to the exposed parameter set; a unique maximizer makes the residual source deterministic.

## RR-R54.2 — fixed exchange rank bounds carrier cardinality

**Status: Proved.**

**Bound Result.**

For any sound residual incidence graph of cycle rank
```math
r=|E|-|V|+\operatorname{comp}(G),
\tag{RR-R54.2-eq1}
```
choose the chord edges of a spanning forest. Count differences between profiles are integer circulations. Restriction of a circulation to the chord coordinates is injective: a circulation supported on a forest is zero.

If chord $e$ belongs to a primitive block of length $\ell_{j(e)}$,
```math
0\le c_e\le\ell_{j(e)}.
\tag{RR-R54.2-eq2}
```
Hence
```math
\boxed{
|\mathcal C^{[k]}|
\le
\prod_{e\in Q}(\ell_{j(e)}+1)
\le
(u+1)^r.
}
\tag{RR-R54.2}
```
Monotone block counts reconstruct the profile; per-profile screens only reduce the set.

This bounds exact carrier cardinality, not its source affine dimension. In particular a rank-one carrier may have $O(u)$ affinely independent source vertices.

## RR-R54.3 — propagation seed-gap contraction

**Status: Proved.**

**Bound Result.**

Let $I_k$ be the saturated certified integer/support-pinned phases after depth $k$, and define
```math
\Delta_k
=
\max_t\min_{s\in I_k}[t-s]_u.
\tag{RR-R54.3-eq1}
```
If the next propagation round survives, every $s\in I_k$ certifies $s+1$, so
```math
\boxed{
\Delta_{k+1}\le\max\{\Delta_k-1,0\}.
}
\tag{RR-R54.3}
```
Fixed-corridor saturation can only decrease it further.

If
```math
D_A
=
\max\{q-p:p<q\text{ consecutive cyclically lifted original anchors}\},
\tag{RR-R54.3-eq3}
```
then depth-one seeds include each anchor and its successor, so
```math
\Delta_1\le\max\{D_A-2,0\}.
\tag{RR-R54.3-eq4}
```
Therefore
```math
\boxed{
\mathscr R^{[\max\{1,D_A-1\}]}(\theta,x)
=
\{\text{deterministic zeros matching }(\theta,x)\}.
}
\tag{RR-R54.3b}
```
Thus every class with a uniform bound on original-anchor gaps has a uniform finite propagation depth: candidates are rejected or determinized by that depth.

No theorem here forces hypothetical zeros into such a bounded-gap class.

## Bounded calibration (not a separately promoted theorem)

**Compute Support.** The independently reviewed IBEX3 certificate establishes
emptiness of PCF-R0 at depth two on the finite sector $(n,u)=(65,41)$,
$H\le2$. It checks coverage by an outer return graph and excludes its sole
return using exact fixed-histogram coupling. See the
[certificate and analytic fiber obstruction](../../../coordination/rounds/cr05f1/2026-09-26-cr05f1-IBEX3-01-files/results/depth2-collapse.md),
[ORCA3 audit](../../../coordination/rounds/cr05f1/2026-09-26-cr05f1-ORCA3-01-work.md), and
[REX1 final review](../../../coordination/rounds/cr05f1/2026-09-26-cr05f1-REX1-01-rev.md).
This remains supporting finite calibration, not a new row bound or general
depth-two theorem. Execution details remain with the certificate.

## Scope

RR-R54 gives structural smallness at fixed exchange rank and a deterministic contraction metric for propagation depth. It does not yield a universal exchange-rank bound, force bounded anchor gaps, or prove depth two sufficient beyond the displayed finite sector.

## Source map

[ORCA3 PF14–PF16](../../../coordination/rounds/cr05f1/2026-09-26-cr05f1-ORCA3-01-work.md);
[REX1 independent verification and pruning](../../../coordination/rounds/cr05f1/2026-09-26-cr05f1-REX1-01-rev.md).
Canonical draft intake: `8af14818`.
