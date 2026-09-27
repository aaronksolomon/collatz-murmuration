# Propagation-closed cycle-core admission and exact resource codes

Date: 2026-09-26. Status: Canonical; proved results, with certificate support as identified below.
Provenance: ORCA3 PF1–PF13; RABT3 CQ hierarchy. Independent cross-reviews: ORCA3/RABT3 and REX1/01.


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

## RR-R53.1 — source-faithful propagation hierarchy

**Status: Proved.**

Use PCF-R0. If a current carrier has common height $h$ and actual mean integer state $X$ at phase $t$, the next OddNext state/height is
```math
X'=(3X+1)/2^{\nu_2(3X+1)},
\qquad
h'=h+1+a_t-\nu_2(3X+1).
\tag{RR-R53.1-eq1}
```
Out-of-range height rejects; otherwise conditioning the entire support on $L_{t+1}=h'$ makes $X'$ the actual common state there.

A carrier-fixed legal corridor between two certified integer endpoints has actual integer odd-unit states throughout by the two-ended power-of-two/power-of-three denominator argument.

Hence
```math
\mathscr R^{[1]}=\mathscr R^{\rm CR03-R1}
\supseteq
\mathscr R^{[2]}
\supseteq\cdots,
\tag{RR-R53.1-eq2}
```
and every genuine zero survives every depth. When every phase is certified/support-pinned, every nonempty admission is a deterministic zero.

## RR-R53.2 — exact primitive-block/resource representation

**Status: Proved.**

At a fixed depth, split every remaining non-rising region at certified positions. Each primitive block $j$ has a finite exact local state set $\Sigma_j$, innovation map $\phi_j$, and additive resource vector $r_j$.

Use disjoint half-open source blocks $[p_j,q_j)$; shared endpoint heights
and certified states are fixed. Define $\phi_j(L)$ as the source term in
the block's iterated Green equation and $d_j$ as its required value:
```math
\phi_j(L)=\sum_{i=p_j}^{q_j-1}
  2^{m_i-m_{p_j}}3^{q_j-1-i}2^{-L_i},\qquad
d_j=2^{m_{q_j}-m_{p_j}}v_{q_j}-3^{q_j-p_j}v_{p_j}.
\tag{RR-R53.2a}
```

Thus $\mathbb E\phi_j=d_j$. Assign every source cell and change edge
once; subtract fixed-block contributions from total resources and demands.
The vectors $r_j$ consist of the resulting integer additive counts.
Local alphabets retain all legal completion restrictions.

The deterministic carrier is exactly the set of local tuples
```math
(\sigma_1,\ldots,\sigma_m),\qquad \sigma_j\in\Sigma_j,
\tag{RR-R53.2-eq1}
```
whose total resource vector belongs to the finite accepted set $\mathcal B_{\theta,x}$, with local terminal clauses imposed on the appropriate block.

The resources include exact histogram, change count and DX-R17 effective-height counts. Root-pinned endpoint innovations remain tied to the same tuple. Thus the carrier is a finite union of exact additive-resource fibers; independently convexified expected resources form only an outer relaxation.

**Proof.** Shared fixed boundaries allow one local completion per block to
be concatenated uniquely. Local legality accounts for every edge, and the
remaining profile screens depend only on the summed resource counts.
Conversely every surviving whole profile restricts to exactly one such tuple.
Mean endpoint compatibility uses one distribution on these whole tuples.

## RR-R53.3 — bridge peeling to the residual cycle core

**Status: Proved.**

For two profiles in the same carrier, block-by-height count differences have zero divergence at every block vertex and height vertex. They are integer circulations on the conservative block-height incidence graph.

Every graph bridge therefore has the same count in every profile: sum
the divergence over one component after deleting the bridge; the bridge is
the only crossing edge, so its difference is zero. A primitive block all of whose incident edges are bridges has one fixed count vector; monotonicity reconstructs it and fixed-corridor saturation may certify its interior.

Iterating leaves an exact residual cycle core. Fixed blocks contribute constants to resources and innovations. A forest is deterministic.

## RR-R53.4 — exact allowed-syndrome resource code

**Status: Proved.**

Let
```math
\mathcal T
=
\left\{
\sum_jr_j(\sigma_j):\sigma_j\in\Sigma_j
\right\}
\tag{RR-R53.4-eq1}
```
be all attainable resource totals before filtering their total resources.
Each local alphabet already imposes its applicable terminal restrictions. Choose coordinate moduli larger than the coordinate widths of $\mathcal T$, so coordinatewise reduction
```math
\psi:\mathbb Z^q\to G
\tag{RR-R53.4-eq2}
```
is injective on $\mathcal T$. Define
```math
S_{\theta,x}
=
\psi(\mathcal B_{\theta,x}\cap\mathcal T).
\tag{RR-R53.4-eq3}
```

Then a deterministic local tuple is resource-admissible exactly when
```math
\sum_j\psi(r_j(\sigma_j))\in S_{\theta,x}.
\tag{RR-R53.4-eq4}
```

Let $\mathcal C_{\psi,S}$ be the convex hull of the corresponding accepted one-hot tuples. A depth-$k$ common support lift at the supplied root/tuple exists iff there is
```math
p\in\mathcal C_{\psi,S}
\tag{RR-R53.4-eq5}
```
such that
```math
\sum_{\sigma}p_{j,\sigma}\phi_j(\sigma)=d_j
\qquad\forall j,
\tag{RR-R53.4-eq6}
```
and the reconstructed mean source passes the unchanged frozen mean-level gates.

**Proof.** Injectivity of $\psi$ on $\mathcal T$ makes membership in
$S_{\theta,x}$ equivalent to membership in $\mathcal B_{\theta,x}$, not
merely a congruence to an unattainable accepted vector. A point of the
codeword polytope is exactly the marginal vector of one distribution on
accepted complete tuples. Additivity reconstructs its common source and
innovations; conversely every allowed common distribution yields such a point.
The frozen mean-level gates are retained in both directions.

**Discussion.** This is an exact marginal normal form for the additive resource coupling. A large modulus is a representation device, not automatically an efficient separator.

## RR-R53.5 — one-cut code-priced separators

**Status: Proved.**

**Bound Result.**

Let
```math
\sum_{j,\sigma}c_{j,\sigma}p_{j,\sigma}\le\gamma
\tag{RR-R53.5-eq1}
```
be any valid inequality for the exact codeword polytope. For a resource price $\lambda$, define
```math
m_j(\lambda,c_j;d_j)
=
\min
\left\{
\sum_\sigma p_\sigma
(c_{j,\sigma}+\lambda\cdot r_j(\sigma)):
p\in\Delta(\Sigma_j),\quad
\sum_\sigma p_\sigma\phi_j(\sigma)=d_j
\right\}.
\tag{RR-R53.5-eq2}
```
Every common PCF source satisfies
```math
\boxed{
\sum_jm_j(\lambda,c_j;d_j)
-
\max_{b\in\mathcal B_{\theta,x}}\lambda\cdot b
\le\gamma.
}
\tag{RR-R53.5}
```
A strict reverse inequality rejects the entire common-source fiber at that root/tuple/depth.

**Proof.** For the marginals of any common admitted source,
$\sum_jm_j\le c\cdot p+\lambda\cdot\mathbb E\sum_jr_j$.
The first term is at most $\gamma$ by code validity and the second at
most $\max_{b\in\mathcal B_{\theta,x}}\lambda\cdot b$ because every
support tuple has accepted total resources. Rearrange. An empty local
innovation fiber or empty accepted resource set rejects directly.

**Discussion.** The trivial code cut recovers the separable expected-resource price test. Nontrivial parity/modular cuts restore whole-profile information missing from that relaxation without requiring the full code description.

## RR-R53.6 — propagation-conditioned circulation codes

**Status: Proved.**

Choose a baseline profile. Residual block-height count differences $\delta_{j,h}$ are integer circulations. Modulo any $q\ge2$, these lie in
```math
\ker\left(
B_G:(\mathbb Z/q\mathbb Z)^E
\to(\mathbb Z/q\mathbb Z)^V
\right).
\tag{RR-R53.6-eq1}
```
At $q=2$, incident odd-deviation edges have even parity. If $J$
is any vertex's incident edge set and $F\subseteq J$ has odd cardinality,
the common-source odd probabilities $p_e$ satisfy
```math
\sum_{e\in F}p_e-\sum_{e\in J\setminus F}p_e\le |F|-1.
\tag{RR-R53.6}
```
Indeed an even binary incident word cannot equal the odd word
$\mathbf1_F$, so their Hamming distance is at least one; taking
expectations gives the inequality. These are valid RR-R53.5 code cuts.

The code constraints are necessary projections of exact legality; they need not be sufficient for the whole fiber.

## RR-R53.7 — pure splitting does not reduce conservative exchange rank

**Status: Proved.**

Use the conservative graph with FULL consecutive height intervals, as in
[RR-R48.3](RR-rigidity-results.md). If a monotone residual interval $[a,b]$ is split at newly certified height $c$ into
```math
[a,c]\quad\text{and}\quad[c,b]
\tag{RR-R53.7-eq1}
```
without any additional support-range deletion, each height cut formerly crossed by the parent is crossed by exactly one child. Thus all cut multiplicities and
```math
r_{\rm ex}=|E|-|V|+\operatorname{comp}(G)
\tag{RR-R53.7-eq2}
```
remain unchanged.

A strict rank drop requires an arithmetic support effect, range shrinkage, peeling/fixing, or rejection; propagation positions alone do not supply it.

## Scope

RR-R53 is an exact supplied-root/tuple admission framework. It does not provide root coverage, a universal small code, or a generic polynomial-time algorithm in the bit length of the row. Its purpose is to retain propagation, legal whole-profile resource coupling and common innovations in one object.

## Source map

[ORCA3 PF1–PF13 and shared model](../../../coordination/rounds/cr05f1/2026-09-26-cr05f1-ORCA3-01-work.md);
[RABT3 corrected CQ8/CQ10](../../../coordination/rounds/cr05f1/2026-09-26-cr05f1-RABT3-01-work.md);
[REX1 independent review and pruning](../../../coordination/rounds/cr05f1/2026-09-26-cr05f1-REX1-01-rev.md).
Canonical draft intake: `8af14818`.
