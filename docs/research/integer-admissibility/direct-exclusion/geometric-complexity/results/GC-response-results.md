# Geometric histogram response bounds

Date: 2026-09-14. Status: proved symbolic bounds.
This file follows the [results-file standard](../../../../results-file-standard.md):
stable labels, explicit status/scope, derivations and reusable named subresults.
[Work ledger](../work/GC-work-02.md); [predecessor](../work/GC-work-01.md).

## Common Result Context

```math
n=u+z,\quad 0<z<u,\quad u,z\in\mathbb Z_{>0},\quad \gcd(u,z)=1,\quad
D=2^n-3^u>1,\quad \Lambda_{n,u}=2^n/3^u,
```
```math
m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1,\quad
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,\
L_{t+1}\le L_t+a_t\}.
```

Extend $L,a$ cyclically and $m_{t+u}=m_t+n$. Put
```math
g_t=a_t+L_t-L_{t+1},\quad j_t=m_t-L_t,\quad
w(L)=\prod_{t=0}^{u-1}10^{g_t},\quad
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t}3^{u-1-t},\quad
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\}.
```

The positive rational odd-state profile satisfies
$2^{1+g_t}X_{t+1}^{\mathrm{odd}}-3X_t^{\mathrm{odd}}=1$.
On $\mathcal Z_{u,z}$ the physical states are distinct positive integers.
The kernel numerator below is local to this file:
```math
k_{t,s}:=2^{m_{t+s}-m_t}3^{u-1-s}\quad(0\le t,s<u),\qquad
X_t^{\mathrm{odd}}(L)=\frac{2^{L_t}}D
\sum_{s=0}^{u-1}k_{t,s}2^{-L_{t+s}}.
\tag{GC-C.1}
```
These are imported from
[TRA-PR.3/S105](../../../shared-research/tractable-row-atlas/results/tra-phase-rejection-results.md).
No orbit-minimum root, basin floor or phase-minimality is assumed.

## GC-R1 — Rearrangement ceiling from the height histogram

**Bound Result.** **Status: proved.**
For $L\in\mathcal L_{u,z}$ let $c_h=\#\{t:L_t=h\}$,
$0\le h\le H=\operatorname{ht}(L)$. Let $d_{(1)}\le\cdots\le d_{(u)}$
be the multiset containing $c_h$ copies of $2^{-h}$, and let
$k_{t,(1)}\le\cdots\le k_{t,(u)}$ sort the $t$th kernel row. Define the
local histogram response
```math
\overline Y_t(c):=\frac1D\sum_{i=1}^u k_{t,(i)}d_{(i)}.
\tag{GC-R1.1}
```
Then
```math
0<X_t^{\mathrm{odd}}(L)\le2^{L_t}\overline Y_t(c)
\le2^{L_t}X_t^{\mathrm{odd}}(0),
\quad
L\in\mathcal Z_{u,z}\Longrightarrow
X_t^{\mathrm{odd}}(L)\le B_t^{\mathrm{hist}}:=
\lfloor2^{L_t}\overline Y_t(c)\rfloor.
\tag{GC-R1.2}
```

**Derivation.** If $k_i\le k_j$ and $d_i\le d_j$, pairing them in the same
order increases the sum by $(k_j-k_i)(d_j-d_i)\ge0$ compared with crossing
the assignments. Successively uncrossing gives the maximum over all
permutations of the height multiset. Apply (GC-C.1); $d_i\le1$ gives the
second inequality, and integrality gives the floor.

For a binary block $V$ of length $1\le\ell<n$, let
$r_V\in[0,2^\ell)$ be its least entrance residue, and let
$t_1,\ldots,t_q$ be distinct odd starts carrying $V$, sorted by
$B_{t_i}^{\mathrm{hist}}$. Then
```math
L\in\mathcal Z_{u,z}\Longrightarrow
\#\{x\in\mathbb Z:1\le x\le B_{t_i}^{\mathrm{hist}},
\ x\equiv r_V\pmod{2^\ell}\}\ge i\quad(1\le i\le q).
\tag{GC-R1.3}
```
This is [DX-R4](../../preimage-cover/results/DX-factor-results.md)'s
nested-domain argument with the new ceiling: the first $i$ distinct states
must fit in the $i$th domain.

**Discussion.** The maximizing permutations may be nonlegal and differ
between phases. The ceiling is a relaxation. Applying it at all phases of
a fully specified bridge makes no claim of transcript nonreconstruction.

## GC-R2 — Kernel dispersion and dyadic occupancy

**Bound Result.** **Status: proved.** Define locally
```math
M_{\mathrm{dy}}(L):=\sum_{t=0}^{u-1}2^{-L_t}
=\sum_{h=0}^Hc_h2^{-h},\quad
k_{t,\min}:=\min_s k_{t,s},\quad k_{t,\max}:=\max_s k_{t,s}.
```
Then
```math
\frac{k_{t,\max}}{k_{t,\min}}<2\Lambda_{n,u},\qquad
\frac{2^{L_t}k_{t,\min}M_{\mathrm{dy}}(L)}D
\le X_t^{\mathrm{odd}}(L)
\le2^{L_t}\overline Y_t(c)
\le\frac{2^{L_t}k_{t,\max}M_{\mathrm{dy}}(L)}D.
\tag{GC-R2.1}
```
In particular,
```math
1\le\frac{2^{L_t}\overline Y_t(c)}{X_t^{\mathrm{odd}}(L)}
<2\Lambda_{n,u}.
\tag{GC-R2.2}
```

**Derivation.** Writing $\varepsilon_{n,u}=n-u\log_2 3>0$ gives
```math
\log_2\frac{k_{t,s}}{3^{u-1}}
=\frac{s\varepsilon_{n,u}}u+\{tn/u\}-\{(t+s)n/u\}.
```
The difference between any two entries on the right is strictly less than
$\varepsilon_{n,u}+1$ in absolute value. Exponentiation bounds the kernel
ratio. Bound each positive weighted sum between the minimum and maximum
kernel entries times $M_{\mathrm{dy}}(L)$, then divide.

**Discussion.** On nearest-upper rows $n=\lceil u\log_2 3\rceil$, the
unrounded ceiling is within a factor $<4$ of the rational state; as
$\Lambda_{n,u}\to1$, the factor bound tends to $2$. This is neither an
integer-realization theorem nor a row-exclusion or complexity lower bound.

## GC-R3 — Conditioned joint response and integer packing

**Bound Result.** **Status: proved.** All notation introduced here is local.
Let $A\subseteq\{0,\ldots,u-1\}$ be positions with prescribed heights
$\ell_i$ consistent with a histogram $c$. Write $\operatorname{Perm}(c,A)$
for all permutations $y$ of the multiset $\{2^{-h}:c_h\text{ copies}\}$
with $y_i=2^{-\ell_i}$ on $A$. Legality is not imposed on this set.
For $\alpha\in\mathbb R^u$ put
```math
\operatorname{coef}_i(\alpha)
=\sum_{t=0}^{u-1}\alpha_t k_{t,[i-t]_u},\qquad
\operatorname{Green}(y)_t=D^{-1}\sum_i k_{t,[i-t]_u}y_i.
```
Sort the coefficients on $A^c$ and the remaining dyadic multiset
in increasing order, denoted $\operatorname{coef}_{(i)}$ and $d'_{(i)}$.
Then
```math
\max_{y\in\operatorname{Perm}(c,A)}
\alpha\cdot\operatorname{Green}(y)
=\frac1D\left(
\sum_{i\in A}\operatorname{coef}_i(\alpha)2^{-\ell_i}
+\sum_{i=1}^{u-|A|}\operatorname{coef}_{(i)}(\alpha)d'_{(i)}
\right)=:\operatorname{Upper}(\alpha;c,A).
\tag{GC-R3.1}
```
For every legal $L$ with these data,
```math
\sum_t\alpha_t2^{-L_t}X_t^{\mathrm{odd}}(L)
\le\operatorname{Upper}(\alpha;c,A).
\tag{GC-R3.2}
```
Increasing the consistent anchor set can only decrease this upper bound.
For $I\subseteq A$ choose $\alpha_t=2^{\ell_t}\mathbf1_{t\in I}$.
If all starts in $I$ carry a common length-$\ell$ parity block $V$, put
$q=|I|$ and $r_V^+=\min\{x>0:x\equiv\operatorname{ent}(V)\pmod{2^\ell}\}$.
Then
```math
L\in\mathcal Z_{u,z}\Longrightarrow
q r_V^++2^\ell\frac{q(q-1)}2
\le\sum_{t\in I}X_t^{\mathrm{odd}}(L)
\le\operatorname{Upper}(\alpha;c,A).
\tag{GC-R3.3}
```

**Derivation.** Expand the linear functional using (GC-C.1); sort its
remaining coefficients and dyadic values by the same pair-swap argument as
GC-R1. That argument holds for signed coefficients too. Anchoring restricts
the feasible permutation set. For (GC-R3.3), the $q$ states are distinct
positive integers in one residue class; their sum is at least the sum of
its first $q$ positive members.

**Discussion.** This is one common-placement relaxation, not a legal-placement
solver. Anchor data and cylinder observations may together reconstruct $L$.
The sum test and the marginal Hall test are separate necessary conditions;
neither is asserted to dominate the other.

## GC-R4 — Exact boundary of the linear histogram relaxation

**Bound Result.** **Status: proved.** With GC-R3's notation let
$\operatorname{Hull}(c,A)=\operatorname{conv}\operatorname{Perm}(c,A)$.
Then for every $y\in\mathbb R^u$,
```math
2^{1+a_t}\operatorname{Green}(y)_{t+1}
-3\operatorname{Green}(y)_t=y_t.
\tag{GC-R4.1}
```
In particular the Green map is invertible. For any $v\in\mathbb R^u$,
```math
v\in\operatorname{Green}(\operatorname{Hull}(c,A))
\iff
\forall\alpha\in\mathbb R^u,\quad
\alpha\cdot v\le\operatorname{Upper}(\alpha;c,A).
\tag{GC-R4.2}
```
If the residual histogram has counts $c'_h$ and $r=u-|A|$, this convex
set has
```math
\#\operatorname{vertices}=\frac{r!}{\prod_hc'_h!},\qquad
\dim=
\begin{cases}
r-1,&\#\{h:c'_h>0\}\ge2,\\
0,&\text{otherwise}.
\end{cases}
\tag{GC-R4.3}
```

**Derivation.** Shift the kernel sum cyclically. The coefficient of $y_i$
cancels for $i\ne t$; at $i=t$ the difference is
$(2^n-3^u)/D=1$. A homogeneous periodic solution of (GC-R4.1)
would satisfy $2^n v_0=3^u v_0$, hence is zero. The support maximum of
a convex hull equals the maximum on its generating set, giving the forward
implication in (GC-R4.2). For the converse, a point outside the compact
convex set is separated by the vector from its nearest point: the
nearest-point inequality supplies a strictly violated linear functional.
Every distinct residual permutation is exposed by choosing its own entries
as strictly height-ordered coefficients; ties only exchange equal values.
If two residual values differ, swapping them between any two free positions
spans all coordinate differences, so the affine dimension is $r-1$.
An invertible linear map preserves dimensions and vertices.

**Discussion.** This characterizes all linear inequalities valid for the
anchored permutation relaxation, not for the smaller legal class.
Full normalized states recover $y_t=2^{-L_t}$ through (GC-R4.1), hence $L$.
Neither convex-hull membership nor a large relaxed vertex count proves an
integer zero, a legal completion count, or computational intractability.

## GC-R5 — Legal anchor envelopes and exact nested assignment

**Bound Result.** **Status: proved.** For a nonempty consistent anchor set
$A$ define, locally,
```math
\operatorname{cap}_i(A)
=\min_{a\in A}\left(\ell_a+
\sum_{k=0}^{[i-a]_u-1}a_{[a+k]_u}\right).
\tag{GC-R5.1}
```
Every legal completion has $L_i\le\operatorname{cap}_i(A)$. Let
$c'_h=c_h-\#\{i\in A:\ell_i=h\}$, and restrict GC-R3's residual
permutations to heights $h_i\le\operatorname{cap}_i(A)$.
This restricted set is nonempty exactly when
```math
\forall b\in\{0,\ldots,H\},\qquad
\sum_{h=b}^Hc'_h
\le\#\{i\notin A:\operatorname{cap}_i(A)\ge b\},
\tag{GC-R5.2}
```
assuming the fixed anchors satisfy their caps and $c'_h\ge0$.
For any signed coefficient vector, its maximum weighted dyadic sum
over this restricted set is obtained as follows: process residual heights
in decreasing order, placing each at the unused eligible position of
smallest coefficient. Consequently the resulting response bound satisfies
```math
\sum_t\alpha_t2^{-L_t}X_t^{\mathrm{odd}}(L)
\le\operatorname{Upper}_{\mathrm{cap}}(\alpha;c,A)
\le\operatorname{Upper}(\alpha;c,A).
\tag{GC-R5.3}
```
It can replace the final bound in GC-R3.3.
For a given coefficient vector, caps plus maximizing assignment require
$O(u\log u)$ comparison/arithmetic operations; this is not a bit-cost claim.

**Derivation.** Sum the legal edge inequalities from each anchor to $i$.
For (GC-R5.2), the largest heights must fit in their nested eligible sets;
successively assigning largest heights proves sufficiency.
For optimality, suppose a largest remaining height $h$ is assigned to a
position with coefficient $b_j$ instead of the eligible minimum $b_i\le b_j$.
Position $i$ carries $h'\le h$. Swapping is feasible at both positions and
changes the objective by
$(b_j-b_i)(2^{-h'}-2^{-h})\ge0$. Induct on the residual assignments.
A heap of eligible coefficients implements the rule after sorting caps.
For cap evaluation, put $p_i=\lfloor iz/u\rfloor$ locally. The cap is
```math
p_i+\min\left(
\min_{\substack{a\in A\\a\le i}}(\ell_a-p_a),
\min_{\substack{a\in A\\a>i}}(\ell_a-p_a+z)
\right),
```
with empty minima $+\infty$; prefix/suffix minima take $O(u)$ operations.
The claim follows since $H\le z<u$ for a legal histogram.

**Discussion.** Caps retain anchor-to-position upper consequences, not
all pairwise legal inequalities. Lower consequences of future anchors and
zero-bit restrictions in an observed cylinder may strengthen this relaxation.
The maximizing assignment need not be legal. GC-R4's dimension/vertex
formula describes the uncapped relaxation, not this restricted set.

## GC-R6 — Singleton occupancy and fractional pair mixing

**Bound Result.** **Status: proved.** Restrict to histogram $(u-1,1)$.
Let $F\subseteq\{0,\ldots,u-1\}$ contain $0$ and prescribe $L_t=0$
on $F$. Introduce local fractional occupancies $b_t=2(1-y_t)$, so
$y_t=1-b_t/2$. Let $e_t$ be the temporal unit vector and put
```math
\mathcal T_F=\{t\notin F:a_{t-1}=1\},\qquad
\mathcal P_F=\{t\in\mathcal T_F:a_t=0,\ t+1\notin F\}.
```
Assume $\mathcal T_F\ne\varnothing$. The exact legal singleton occupancies
are $\{e_t:t\in\mathcal T_F\}$. The histogram convex relaxation with
all adjacent legality inequalities is exactly
```math
\left\{b\in[0,1]^u:
\sum_t b_t=1,\ b|_F=0,\
2^{a_t}(1-b_{t+1}/2)\ge1-b_t/2\right\}
=\operatorname{conv}\left(
\{e_t:t\in\mathcal T_F\}
\cup
\left\{\frac{e_t+e_{t+1}}2:t\in\mathcal P_F\right\}\right).
\tag{GC-R6.1}
```
Let $\omega_t=k_{0,t}$ be the rooted mechanical weights and define locally
```math
\mu_{\mathrm{disc}}=\min_{t\in\mathcal T_F}\omega_t,\qquad
\mu_{\mathrm{frac}}=
\min\left(\mu_{\mathrm{disc}},
\min_{t\in\mathcal P_F}\frac{\omega_t+\omega_{t+1}}2\right)
=\min\left(\mu_{\mathrm{disc}},
\frac56\min_{t\in\mathcal P_F}\omega_t\right),
```
where an empty minimum is $+\infty$. Then the legal and relaxed maximum
root responses are respectively
```math
\frac{\sum_t\omega_t-\mu_{\mathrm{disc}}/2}{D},
\qquad
\frac{\sum_t\omega_t-\mu_{\mathrm{frac}}/2}{D}.
\tag{GC-R6.2}
```
Thus this objective has a strict relaxation gap exactly when
$\mu_{\mathrm{frac}}<\mu_{\mathrm{disc}}$. If $\mathcal P_F\ne\varnothing$,
the two convex sets differ even when this objective has no gap.

**Derivation.** The positive-$D$ strip implies
$z/u>\log_2 3-1>1/2$; hence the binary mechanical word $a$ has no adjacent
zeros. When $a_t=1$ the displayed inequality is automatic for
$0\le b_t,b_{t+1}\le1$; when $a_t=0$ it is $b_{t+1}\le b_t$.
These constraints partition the positions into chains of size one or two,
each starting just after an $a=1$ edge. A forbidden head forces its entire
chain to zero; a forbidden tail permits only the head.
On a free pair $(t,t+1)$ write its contribution as
$(b_t-b_{t+1})e_t+2b_{t+1}(e_t+e_{t+1})/2$.
Together with one-site chains these coefficients are nonnegative and sum
to $\sum_t b_t=1$, proving (GC-R6.1). Integer occupancy allows only a head.
The root Green objective is
$D^{-1}\sum_t\omega_t(1-b_t/2)$. On a pair, $a_t=0$ gives
$\omega_{t+1}=2\omega_t/3$, proving (GC-R6.2).
The pair vertex has positive occupancy at a non-head position; every
discrete legal singleton has zero occupancy there, proving strict hull
separation whenever a pair remains.

**Discussion.** The valid discrete cut $b_{t+1}=0$ at a non-head is specific
to total occupancy one. It is false for general multi-site support.
This is a limit of this histogram/adjacency convex relaxation, not of
all linear methods or all zero-exclusion routes. The singleton family may
already be excluded by other zero-necessary conditions; this is not evidence
of a zero or of the same gap on high-complexity survivors.

### GC-R6a — Finite illustrative specialization

**Bound Result.** **Status: proved finite illustration of GC-R6.** On $(n,u)=(13,8)$, $D=1631$ and
$F=\{0,1\}$ (prefix $11$),
```math
a=(0,1,0,1,1,0,1,1),\quad
\omega=(2187,1458,1944,1296,1728,2304,1536,2048),
```
```math
\mathcal T_F=\{2,4,5,7\},\quad \mathcal P_F=\{2,5\},\quad
\mu_{\mathrm{disc}}=1728,\quad\mu_{\mathrm{frac}}=1620,
```
and
```math
\max_{\mathrm{legal}}X_0^{\mathrm{odd}}=\frac{13637}{1631}
<
\max_{\mathrm{relaxed}}\operatorname{Green}(y)_0
=\frac{13691}{1631}.
\tag{GC-R6a.1}
```

**Derivation.** Substitute the displayed weights, whose sum is $14501$,
into GC-R6.2. The fractional maximizer has
$b_2=b_3=1/2$, all other $b_t=0$; the legal maximizer is $L=e_4$.
All four legal singletons have prefix $11$. The scaled dyadic profile of
the fractional point is $(2,2,3/2,3/2,2,2,2,2)$.
Both placements being mixed obey GC-R5's anchor caps, so those caps do not
remove the witness.

**Scope.** This single-row, singleton-support example witnesses a strict gap
in the specified relaxation. It establishes neither a zero-fiber witness nor
a gap on high-complexity survivors or rows of order $10^2$–$10^3$. It is
retained locally as an illustration, excluded from working state packets by
explicit selection decision; the row-uniform statements below carry the
reusable bounds.

### GC-R6b — Uniform singleton relaxation-gap bound

**Bound Result.** **Status: proved in the GC-R6 domain.** Put
$q=|\mathcal T_F|\ge1$, $S=\sum_t\omega_t$, and
```math
M_{\mathrm{disc}}=\frac{S-\mu_{\mathrm{disc}}/2}{D},\qquad
M_{\mathrm{frac}}=\frac{S-\mu_{\mathrm{frac}}/2}{D}.
```
Then
```math
\frac56\mu_{\mathrm{disc}}\le\mu_{\mathrm{frac}}\le\mu_{\mathrm{disc}},\qquad
0\le M_{\mathrm{frac}}-M_{\mathrm{disc}}
\le\frac{\mu_{\mathrm{disc}}}{12D},
\tag{GC-R6b.1}
```
```math
0\le\frac{M_{\mathrm{frac}}}{M_{\mathrm{disc}}}-1
\le\frac{\mu_{\mathrm{disc}}}{12S-6\mu_{\mathrm{disc}}}
\le\frac1{12q-6}.
\tag{GC-R6b.2}
```
Let $p=|F|$ and $\beta=1-(\log_2 3)^{-1}$. On the common positive row,
```math
q=z-|F\cap\{t:a_{t-1}=1\}|\ge z-p>\beta n-p.
\tag{GC-R6b.3}
```
Consequently,
```math
\beta n-p>\tfrac12
\Longrightarrow
0\le\frac{M_{\mathrm{frac}}}{M_{\mathrm{disc}}}-1
<\frac1{12(\beta n-p)-6}.
\tag{GC-R6b.4}
```

**Derivation.** Since $\mathcal P_F\subseteq\mathcal T_F$,
$\min_{t\in\mathcal P_F}\omega_t\ge\mu_{\mathrm{disc}}$;
GC-R6 gives (GC-R6b.1), including $\mathcal P_F=\varnothing$.
Divide the additive bound by $(S-\mu_{\mathrm{disc}}/2)/D>0$.
The $q$ distinct terms indexed by $\mathcal T_F$ give
$S\ge q\mu_{\mathrm{disc}}$, proving (GC-R6b.2).
There are exactly $z$ indices with $a_{t-1}=1$.
Finally $D>0\Longrightarrow u<n/\log_2 3$, hence $z>\beta n$.

**Scope.** The bound concerns the rational singleton objective, with the same
fixed forbidden set on both sides. It is uniform in row size; fixed $p$ gives
relative excess $O(n^{-1})$. It supplies no zero-fiber occupancy or gap bound
for multi-site histograms.

## GC-R7 — Exact height-one placement at fixed support

**Bound Result.** **Status: proved.** Retain the common positive coprime row.
Let $F\subseteq\mathbb Z/u\mathbb Z$, $0\in F$, and $k\in\{0,\ldots,u\}$.
Put $\omega_t=k_{0,t}$ and $S=\sum_t\omega_t$. Define
```math
\mathscr L_{F,k}^{(1)}
=\{L\in\mathcal L_{u,z}:L_t\in\{0,1\},\ L|_F=0,\
\sum_{t=0}^{u-1}L_t=k\}.
\tag{GC-R7.1}
```
For every index with $a_t=0$, form the ordered block $(t,t+1)$, with indices
modulo $u$. These blocks are disjoint. Every remaining index is a singleton
block. Enumerate the resulting partition as $B_1,\ldots,B_J$.
For a singleton and an ordered pair respectively, define
```math
\mathscr A_j=
\begin{cases}
\{(0),(1)\},&|B_j|=1,\\
\{(0,0),(1,0),(1,1)\},&|B_j|=2,
\end{cases}
\qquad
\mathscr A_j^F=\{b\in\mathscr A_j:b_i=0\ (i\in B_j\cap F)\}.
\tag{GC-R7.2}
```
Put $|b|_1=\sum_{i\in B_j}b_i$, $c_j(b)=\sum_{i\in B_j}\omega_i b_i$, and
```math
\mathsf{Cost}_0(r)=
\begin{cases}0,&r=0,\\+\infty,&r\ne0,\end{cases}
\qquad
\mathsf{Cost}_j(r)=
\min_{b\in\mathscr A_j^F}
\{\mathsf{Cost}_{j-1}(r-|b|_1)+c_j(b)\},
\tag{GC-R7.3}
```
where negative indices have value $+\infty$. Then
```math
\mathscr L_{F,k}^{(1)}=\varnothing
\iff\mathsf{Cost}_J(k)=+\infty,
\tag{GC-R7.4}
```
and, when the class is nonempty,
```math
\min_{L\in\mathscr L_{F,k}^{(1)}}\sum_t\omega_tL_t
=\mathsf{Cost}_J(k),\qquad
\max_{L\in\mathscr L_{F,k}^{(1)}}X_0^{\mathrm{odd}}(L)
=\frac{S-\mathsf{Cost}_J(k)/2}{D}.
\tag{GC-R7.5}
```
In particular,
```math
L\in\mathscr L_{F,k}^{(1)}\cap\mathcal Z_{u,z}
\Longrightarrow
X_0^{\mathrm{odd}}(L)
\le\left\lfloor\frac{S-\mathsf{Cost}_J(k)/2}{D}\right\rfloor.
\tag{GC-R7.6}
```
For the unrounded GC-R6 objective,
```math
k=1,\quad\mathcal T_F\ne\varnothing\Longrightarrow\mathsf{Cost}_J(1)=\mu_{\mathrm{disc}};
\qquad
\#\text{recurrence states}\le(J+1)(k+1),\quad
\#\text{transitions per state}\le3.
\tag{GC-R7.7}
```

**Derivation.** $D>0\Longrightarrow z/u>\log_2 3-1>1/2$, so
$a_t+a_{t+1}\ge1$. Thus the $a_t=0$ edges are disjoint.
For binary heights, an $a_t=1$ edge imposes no additional restriction;
an $a_t=0$ edge requires $L_{t+1}\le L_t$, giving exactly the three pair
patterns in (GC-R7.2). The forbidden coordinates impose precisely the
restriction to $\mathscr A_j^F$. Hence legal placements are in bijection
with choices of these block patterns whose total weight is $k$.
Induction over blocks proves the recurrence and (GC-R7.4).
Since $L_0=0$ and $2^{-L_t}=1-L_t/2$,
$DX_0^{\mathrm{odd}}(L)=\sum_t\omega_t2^{-L_t}
=S-\frac12\sum_t\omega_tL_t$. This proves (GC-R7.5); integrality gives
(GC-R7.6). At $k=1$ the permitted occupied sites are exactly $\mathcal T_F$.
Restricting the recurrence to $0\le r\le k$ proves the state/transition bounds.

**Scope.** This is exact optimization over legal height-one placements,
for any row size and support size. The maximum need not be an integer-cycle
state. Higher heights, other observed-prefix constraints, and full cyclic
integer transition compatibility are not asserted solved. The recurrence
bound counts arithmetic states, not bit complexity.
