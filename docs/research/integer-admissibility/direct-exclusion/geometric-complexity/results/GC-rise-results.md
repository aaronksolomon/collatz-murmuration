# Rise-budget geometry and saturated observation covers

Date: 2026-09-24. Status: Proved analytic results GC-R10–GC-R11, accepted in the independent REX1 review and integrated under maintainer authorization; post-integration verification remains separate.

This file follows the [results standard](../../../../results-file-standard.md). Provenance: [RABT1 rise-coverage proof](../../../coordination/rounds/cr02/2026-09-23-cr02-RABT1-01-files/results/rise-coverage.md), [REX1 review](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-02-rev.md), and [integration receipt](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-03-int.md). These are exact geometric and coverage interfaces, not full-row exclusions. The positive-variation algebra and edit/rise dictionary are inherited; no external-literature novelty is asserted.

## Common Result Context

Use the positive coprime domain and legal bridge dictionary of [GC response results](GC-response-results.md):

```math
\begin{gathered}
n=u+z,\quad 0<z<u,\quad \gcd(n,u)=1,\quad D=2^n-3^u>1,\\
m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1\in\{0,1\},\\
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,\ L_{t+1}\le L_t+a_t\},\\
g_t=a_t+L_t-L_{t+1},\quad j_t=m_t-L_t,\quad
w(L)=\prod_t10^{g_t},\quad
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\},\\
\operatorname{rise}(L)=\sum_t(L_{t+1}-L_t)_+.
\tag{GC-RISE.1}
\end{gathered}
```

Extend temporal coordinates cyclically, with $m_{t+u}=m_t+n$. A cyclic anchor set $A$ contains $0$ and fixes nonnegative integer heights $h_a$, with $h_0=0$. For consecutive anchors $p,q$ in lifted cyclic order, define

```math
E(p,q)=\sum_{t=p}^{q-1}a_t,\qquad
V_A=\sum_{(p,q)\text{ consecutive}}(h_q-h_p)_+,
\qquad s_A=R-V_A.
\tag{GC-RISE.2}
```

Here $R$ is a local nonnegative rise allowance or exact-rise datum, as specified. Histogram constraints are additional, not part of the interpolation claim below. The source coordinate is $y_t=2^{-L_t}$.

## GC-R10 — Exact least-rise interpolation and two-sided envelopes

**Bound Result. Status: Proved.** Suppose every consecutive anchor pair satisfies $h_q-h_p\le E(p,q)$. Then

```math
\min\{\operatorname{rise}(L):L\in\mathcal L_{u,z},\ L|_A=h\}=V_A.
\tag{GC-R10.1}
```

For $p<i<q$ between consecutive anchors, an extra prescribed height $L_i=h$ is feasible only if $h\ge0$, $h-h_p\le E(p,i)$ and $h_q-h\le E(i,q)$. Under these conditions its exact additional minimum-rise cost is

```math
(h-h_p)_+ +(h_q-h)_+ -(h_q-h_p)_+
=\operatorname{dist}(h,[\min(h_p,h_q),\max(h_p,h_q)]).
\tag{GC-R10.2}
```

Consequently, with $s_A\ge0$, the exact integer heights at phase $i$ permitted by the anchors and rise at most $R$, before any histogram or exact-rise constraint, form the interval

```math
\begin{aligned}
\operatorname{lo}_i&=\max\{0,h_q-E(i,q),\min(h_p,h_q)-s_A\},\\
\operatorname{hi}_i&=\min\{h_p+E(p,i),\max(h_p,h_q)+s_A\}.
\end{aligned}
\tag{GC-R10.3}
```

An empty interval or $s_A<0$ rejects. For several additional prescribed phases, merge them into $A'$; their joint feasibility under rise at most $R$ is exactly the consecutive mechanical-cap conditions and $V_{A'}\le R$. It is not the sum of independently computed one-point charges.

**Proof.** Between heights $b,c$, upward variation is at least $(c-b)_+$. If $c\ge b$, use $c-b$ of the available unit-increment edges as rises and keep the rest flat. If $c<b$, one downward jump and otherwise flat steps give zero rise. Nonnegativity holds in both cases. Concatenate these constructions over disjoint anchor intervals to prove (GC-R10.1). Splitting one interval at $(i,h)$ proves (GC-R10.2). Its mechanical capacities and extra cost at most $s_A$ are precisely (GC-R10.3). The same interval construction proves the joint statement after merging every prescribed point.

**Bound Result. Saturation consequence.** If the anchors are completed by a legal bridge of rise exactly $R=V_A$, each anchor interval is monotone: nondecreasing when $h_q>h_p$, nonincreasing when $h_q<h_p$, and constant when $h_p=h_q$.

**Proof.** Oppositely directed variation would make that interval's upward variation exceed $(h_q-h_p)_+$, contradicting equality in the sum of disjoint lower bounds. In source coordinates monotonicity becomes a linear order inequality.

**Discussion.** For an exact-$R$, fixed-histogram carrier, these are necessary envelopes, not a claim that every interval endpoint is jointly attained with that histogram. Independent excursions may overlap; the ordered joint variation avoids double charging. GC-R5's one-sided mechanical caps are retained and sharpened by the second anchor and shared rise budget. No integer-cycle premise is needed for this theorem.

## GC-R11 — All-rise selection and monotone hidden corridors

**Bound Result. Status: Proved.** For $L\in\mathcal L_{u,z}$ with $R=\operatorname{rise}(L)>0$, choose

```math
\begin{gathered}
O=\{t:L_{t+1}=L_t+1\},\qquad \ell=2,\\
A=\{0,1,u-1\}\cup O\cup(O+1),\qquad
h=L|_A,\qquad W_t=11\ (t\in O),\\
|O|=R,\qquad |A|\le\min(u,2R+3),\qquad V_A=R.
\tag{GC-R11.1}
\end{gathered}
```

Together with the complete height histogram, exact rise $R$ and terminal gap $g=1+L_{u-1}$, this is a record in the [frozen common carrier](../../../descent-completion/relative-response/results/RR-common-carrier-model.md). Every legal completion of this record has all its rises at $O$. In particular the following constraints are sound on its dyadic source, and on the convex hull of its exact-record legal sources:

```math
2y_{t+1}=y_t\quad(t\in O),\qquad
y_{t+1}\ge y_t\quad(t\notin O).
\tag{GC-R11.2}
```

For a fixed independently licensed integer bound $1\le R_*\le z-1$, the budgets

```math
\ell=2,\qquad K=\min(u,2R_*+3),\qquad M=R_*
\tag{GC-R11.3}
```

cover every zero with $0<R\le R_*$ in every terminal-gap stratum. Allowing the displayed parameter slices covers all positive-rise legal and zero profiles.

**Proof.** Legality makes every positive increment exactly one. A rise requires $a_t=1$ and gives $g_t=0$, so its two-bit factor is 11. Its induced odd phase $t+1$ is already in $A$; its next-odd cap is satisfied by the actual word. Each rise lies between adjacent anchors and contributes one to $V_A$; the remaining anchor intervals of $L$ contain no rises and contribute zero. Any completion has these same $R$ recorded unit rises, exhausting its exact rise total, and therefore no others. The source inequalities and budget bounds follow. The common-carrier soundness inclusion preserves the actual integer witness on zeros.

For $R=0$, cyclic nonnegativity with $L_0=0$ forces $L=0$. Its histogram fixes the source, and a record can use $\ell=2$, $O=\{0\}$, $A=\{0,1,u-1\}$. This is a separate mechanical case: (GC-R11.2)'s rise equality is not applied to that auxiliary $O$. A unified bound permits $M=\max(1,R_*)$ when $R_*=0$.

**Discussion.** This proves a selecting cover, not a rejected cover. Writing $\mathcal B_{\mathrm{rise}}$ for these saturated records, the established implication is

```math
\forall L\in\mathcal Z_{u,z}\text{ in the stated rise range}\quad
\exists\theta\in\Theta_{2,K,M}(L)\cap\mathcal B_{\mathrm{rise}}.
\tag{GC-R11.4}
```

It does not prove that every candidate root of every selected record is rejected. Large $R$ can give $K=u$ and reconstruct the word. The older [DXF.C6–C7](../../preimage-cover/proofs/DX-factor-connector.md) already supply a square-root-scale lower bound on rise on sufficiently large zeros; no constant-cost cover is claimed here. The selection is existential mathematics, not a cheap algorithm for discovering an unknown zero's rises.

At unobserved $a_t=1$ edges, (GC-R11.2) couples exact rise metadata to the source beyond frozen R0. At $a_t=0$, it is already the adjacent source inequality. Adding it to a new baseline requires an explicit model revision.

### Legal nonreconstruction and extra-rise controls

At $(n,u,z)=(21,13,8)$ the increments are $(0,1,0,1,1,0,1,0,1,1,0,1,1)$. The legal profiles

```math
\begin{aligned}
L^{(1)}&=(0,0,1,1,2,1,0,0,0,1,1,0,0),\\
L^{(2)}&=(0,0,1,1,2,0,0,0,0,1,1,1,0)
\end{aligned}
\tag{GC-R11.5}
```

share $(g,R,c_0,c_1,c_2)=(1,3,7,5,1)$, $O=\{1,3,8\}$ and anchor set $A=\{0,1,2,3,4,8,9,12\}$, with identical anchor heights and factors 11. Directly taking successive differences verifies legality, the three rises and the common histogram. Thus the saturated record need not reconstruct the word, even at height two.

The profile $(0,0,1,1,2,0,0,1,0,1,1,0,0)$ has the same histogram and observed data but an extra rise at edge six. Its dyadic source passes the original capped histogram/adjacency geometry and fails (GC-R11.2). It is not in the exact-$R$ carrier and supplies no integer root/anchor witness. Accordingly this is a geometric control, not a strictness certificate for the complete common model.

## Open boundary and provenance

No full-row exclusion, complete integer witness removed by (GC-R11.2), or uniformly small observation budget is established here. Source-aware successor/predecessor refinements and terminal localization are in [DX-R24–R25](../../preimage-cover/results/DX-phase-height-results.md); common-model strictness and method limits are in [RR-R40–R42](../../../descent-completion/relative-response/results/RR-common-carrier-results.md).

**Compute Support.** The analytic interpolation, saturated-policy and fixed geometric-control obligations have bounded independent checks in the [REX1 evidence record](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-02-files/run.md). Computation is not a premise of these proofs and is not separately promoted as a theorem or empirical result.
