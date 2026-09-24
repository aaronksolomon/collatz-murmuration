# Common parent carrier: frozen CR02-R0 model

Date: 2026-09-24. Status: canonical definition and imported-proved soundness composition. This is the unchanged mathematical model `CR02-R0`, not a new theorem or a strengthened R1.

This file follows the [results standard](../../../../results-file-standard.md). It makes the comparator used by the [common-carrier results](RR-common-carrier-results.md) readable without a coordination ledger. Provenance is [RABT1 Entry 2](../../../coordination/rounds/cr02/2026-09-23-cr02-RABT1-01-work.md), frozen at commit `76a9d49`, with CFOX1's boundary-pin contribution. The [REX1 review](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-02-rev.md) accepted the composition. Integration is maintainer-authorized; post-integration verification is recorded separately in the [receipt](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-03-int.md).

## Common Result Context

Use the positive coprime, maximum-walk-rooted domain of [RR common context](relative-response-results.md):

```math
n=u+z,\quad 0<z<u,\quad \gcd(n,u)=1,\quad D=2^n-3^u>1,
\quad \Lambda_{n,u}=2^n/3^u,
\quad m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1.
\tag{RR-CAR.1}
```

Extend $a$ periodically and $m_{t+u}=m_t+n$. All temporal indices are cyclic modulo $u$. Then

```math
\begin{gathered}
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,\ L_{t+1}\le L_t+a_t\},
\quad g_t=a_t+L_t-L_{t+1},\quad j_t=m_t-L_t,\quad
w(L)=\prod_{t=0}^{u-1}10^{g_t},\\
\omega_t=2^{m_t}3^{u-1-t},\quad
\rho(w(L))=\sum_t\omega_t2^{-L_t},\quad
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\},\\
x_L=\rho(w(L))/D,\quad m_{\mathrm{mech}}=D^{-1}\sum_t\omega_t,
\quad \operatorname{rise}(L)=\sum_t(L_{t+1}-L_t)_+.
\tag{RR-CAR.2}
\end{gathered}
```

The shortcut map is $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$; $\operatorname{OddNext}(x)=(3x+1)/2^{\nu_2(3x+1)}$ for a positive odd integer. The symbols $y,v,x_t,R,H,\sigma$ below are local model coordinates/metadata, not new global notation. For a source $y$, [GC-R3–R4](../../../direct-exclusion/geometric-complexity/results/GC-response-results.md) give the positive invertible map

```math
v_t=\operatorname{Green}(y)_t
=\frac1D\sum_{s=0}^{u-1}2^{m_{t+s}-m_t}3^{u-1-s}y_{[t+s]_u},
\qquad 2^{1+a_t}v_{t+1}-3v_t=y_t.
\tag{RR-CAR.3}
```

For $y_t=2^{-L_t}$, the actual rational odd state is $X_t^{\mathrm{odd}}(L)=2^{L_t}v_t$. On a zero these are distinct positive odd integers prime to three. No orbit-minimum rooting, basin floor, prime-$D$ hypothesis or noncoprime transfer is assumed.

## Records, policy and the exact legal carrier

The terminal-gap strata are

```math
\mathscr C_g=\{L\in\mathcal L_{u,z}:w(L)=11W10^g\},\qquad 1\le g\le z.
\tag{RR-CAR.4}
```

They partition the legal language: $a_0=0$ forces $L_1=0$, while $a_{u-1}=1$ gives $g=1+L_{u-1}$. This is an imported specialization, not an exclusion.

Fix $1\le\ell<n$, $3\le K\le u$, $1\le M\le K$. A record consists of $(n,u,g,\ell,K,M,c,R,A,(h_t),O,(W_t))$, where $c$ is the complete height histogram, $R$ the exact total-rise metadata, $|A|\le K$, $\varnothing\ne O\subseteq A$, $|O|\le M$, and

```math
\{0,1,u-1\}\subseteq A,\qquad h_0=h_1=0,\quad h_{u-1}=g-1.
\tag{RR-CAR.5}
```

The observed physical factor $W_t$ has length $\ell$ and starts at $j_t=m_t-h_t$. If its ones occur at $0=d_0<\cdots<d_{q-1}<\ell$, close $A$ under its induced odd phases and require

```math
h_{[t+i]_u}=m_{t+i}-m_t+h_t-d_i\quad(0\le i<q),\qquad
L_{[t+q]_u}\le m_{t+q}-m_t+h_t-\ell.
\tag{RR-CAR.6}
```

Conflicting physical bits, repeated height assignments, negative upper bounds or impossible heights invalidate a record. The last inequality says the next odd bit is not inside the observed block. The exact carrier $\mathscr C_\theta$ consists of legal profiles with these recorded data, including histogram and exact rise $R$; it does not impose zero integrality and can be empty.

For a legal $L$, $\Theta_{\ell,K,M}(L)$ is the set of all records obtained by choosing $O,A$ within the budgets, closing induced anchors by (RR-CAR.6), and reading the displayed data from $L$. Extra initial anchors count toward $K$; a choice whose closure exceeds $K$ is not in this policy. No other additional data are licensed in R0.

Record $|A|$, $|O|\ell$, the union of observed physical coordinates including the fixed head/tail, and the full histogram/rise metadata. These do not guarantee nonreconstruction. The full-anchor case is an allowed reconstructive boundary, not a new forcing mechanism.

## Exact outer candidate set

Set $b=n-g-3$, $v=u-3$, $c_g=5\cdot3^{u-2}+2^{n-g-1}$ and

```math
\begin{gathered}
p_i^+=\min\{m_{i+2}-2,b-v+i\}\quad(0\le i<v),\\
\rho_g^-=c_g+12(3^v-2^v),\qquad
\rho_g^+=c_g+12\sum_{i=0}^{v-1}2^{p_i^+}3^{v-1-i},\\
J_\theta=\{x\in\mathbb Z_{>0}:\rho_g^-\le Dx\le\rho_g^+,\
x\equiv3\pmod4,\quad 2^{g+1}x\equiv1\pmod3\}.
\tag{RR-CAR.7}
\end{gathered}
```

Empty sums are zero. These are the attained full-numerator hull endpoints of the whole $g$-stratum, from [PS.1–PS.3](../../../coordination/rounds/ar02/2026-09-22-10-ar02-parent-separator.md). The record does not further narrow this declared outer set. Its exact middle target is $(Dx-c_g)/12$, but discrete middle attainment is deliberately not imposed. Defining the finite set is not an instruction to enumerate its roots.

## Source polytope and scalar gates

Write $H=\max\{h:c_h>0\}$ and $\sigma=u-c_0$. For each phase, [GC-R5](../../../direct-exclusion/geometric-complexity/results/GC-response-results.md) supplies the anchor cap

```math
\operatorname{cap}_i(A)=\min_{a\in A}\left(h_a+
\sum_{k=0}^{[i-a]_u-1}a_{[a+k]_u}\right).
\tag{RR-CAR.8}
```

Take all permutations of the dyadic multiset $\{2^{-h}:c_h\text{ copies}\}$ whose heights match the anchors, satisfy those caps, and satisfy all unary upper-height bounds (RR-CAR.6). Intersect their convex hull with all cyclic inequalities

```math
2^{a_t}y_{t+1}\ge y_t.
\tag{RR-CAR.9}
```

For $H\le1$, additionally intersect with the convex hull of actual legal height-at-most-one placements with that histogram, those anchors and those unary caps. This is the exact [GC-R7](../../../direct-exclusion/geometric-complexity/results/GC-response-results.md) block-assignment hull. It is not the weaker expected-adjacency singleton model. Call the result $\mathscr P_\theta$.

Crucially, exact rise metadata $R$ is not imposed on all source permutations. The true legal carrier has rise $R$; the relaxation uses $R$ only through the following scalar gates. This omission is part of frozen R0.

* If $\sigma=0$, require $R=0$. Otherwise require $1\le R\le\sigma$ and $H\le R\le z-1$.
* For $\sigma>0$, impose [RR-R29.2](relative-response-results.md):

```math
m_{\mathrm{mech}}-x>
\max\left\{\frac{\sigma}{12(\Lambda_{n,u}-1)},
\frac{R}{9(\Lambda_{n,u}-1)}\right\}.
\tag{RR-CAR.10}
```

* Set $\ell_0=\min\{d\ge1:2^d\ge2m_{\mathrm{mech}}\}$. If $2\ell_0<n$, impose

```math
c_0\le(2\ell_0+1)2^{\ell_0\operatorname{EditEnt}(R/c_0)}.
\tag{RR-CAR.11}
```

* For every $1\le d\le\ell$ with $2d<n$ and each nonempty subset of $O$ with distinct observed length-$d$ prefixes, with cardinality $N$, impose

```math
N\le(2d+1)2^{d\operatorname{EditEnt}(R/N)}.
\tag{RR-CAR.12}
```

Here [DX-R18.1–.4](../../../direct-exclusion/preimage-cover/results/DX-factor-results.md) define $\operatorname{EditEnt}(p)=-2p\log_2p-(1-2p)\log_2(1-2p)$ for $0\le p\le1/3$, and $\log_2 3$ for $p\ge1/3$, with $0\log_2 0=0$.

If all gates pass, put $\mathscr Y_\theta(x)=\{y\in\mathscr P_\theta:\operatorname{Green}(y)_0=x\}$; otherwise it is empty. Full physical-low-height, exposure, first-support and parent-child inventories are not additional inputs.

## Exact common-witness relation

For $x\in J_\theta$, $\mathscr R_{\mathrm{base}}^{R0}(\theta,x)$ consists exactly of sources $y\in\mathscr Y_\theta(x)$, with $v=\operatorname{Green}(y)$ and $x_t=2^{h_t}v_t$ for $t\in A$, satisfying:

1. The anchored states are positive odd integers prime to three and pairwise distinct.
2. At $t\in O$, $x_t\equiv\operatorname{ent}(W_t)\pmod{2^\ell}$, and their actual endpoints $T^\ell(x_t)$ are pairwise distinct. Here $\operatorname{ent}(W)=[-3^{-|W|_1}\rho(W)]_{2^\ell}$, so the congruence supplies the actual parity cylinder.
3. $\operatorname{OddNext}$ is injective on the entire anchored inventory.

There is no independent endpoint, placement or repayment variable. A proper inventory need not be stationary; an unobserved endpoint need not be another anchor. The source recurrence and mandatory anchors already imply

```math
x_0=x,\qquad x_1=(3x+1)/2,\qquad
x_{u-1}=(2^{g+1}x-1)/3,\qquad T^{g+1}(x_{u-1})=x.
\tag{RR-CAR.13}
```

Observed internal odd phases also follow the same segment because (RR-CAR.6) fixes their intervening dyadic sources. No discreteness is imposed on unobserved intervals. With every phase anchored the source is fixed and the Green equations already enforce closure; this is the reconstructive boundary.

## Soundness composition

**Status: Imported proved / composition.** For every record generated from a zero,

```math
L\in\mathcal Z_{u,z}\cap\mathscr C_\theta
\Longrightarrow x_L\in J_\theta\quad\text{and}\quad
\mathscr R_{\mathrm{base}}^{R0}(\theta,x_L)\ne\varnothing.
\tag{RR-CAR-C6}
```

**Proof.** Choose $y_t=2^{-L_t}$ and its actual Green response. Legal positions give the PS hull/pins, capped permutation membership, observed height relations and all adjacent inequalities. The legal height-one branch contains this source when applicable. RR-R29 and DX-R18 give the scalar gates. GC's odd-state formula gives the required integer anchors. A repeated physical state would imply a smaller repeated parity period dividing both $n$ and $u$, contrary to coprimality. Multiplying the odd equations gives $\prod_t(3X_t+1)=2^n\prod_tX_t$, which rules out a multiple of three in the odd inventory. Equal-horizon translation preserves distinct cycle phases, while OddNext permutes the full odd inventory. All three relation clauses follow on the same witness. No converse is asserted.

## Frozen inherited-comparator boundary

| Prior restriction | R0 treatment |
|---|---|
| PS hull and integer cut pins | Imposed; exact discrete middle attainment omitted. |
| GC-R1–R2 | Implied by the common capped source hull and positive kernel. |
| GC-R3–R5 | Full signed capped support system imposed; same-tuple sum floors implied. |
| GC-R6–R7 | Exact legal hull imposed when $H\le1$; special hypotheses inapplicable otherwise. |
| GC-R8 | Implied positive-source product saturation; proper subproducts are strictly smaller. |
| GC-R9 | Exact-profile floors are not inputs; full-anchor integrality already handles the reconstructive case. |
| DX-R4, observed DX-R3 and DX-R18.2 | Distinct integer cylinder assignments imply applicable packing; selected-prefix gate is imposed. |
| DX-R18.4 and RR-R29.2 | Imposed only at their displayed hypotheses. |
| DX-R17 / DX-R18.6 and other full-profile statistics | Not separate inputs; applicable consequences are not presumed from missing data. |
| DX-R19–R23 | Actual same-tuple endpoint/OddNext injections imply applicable matching, inventory, gap and repair consequences. Common-grid/cap hypotheses and no-double-charge rules remain required. |
| RR-R26 / RR-R36–R38 stationary block bounds | Inapplicable without the required stationary equal-grade selected relation. An original-row diagonal is a loop, not a nonconstant-cycle variance witness. |
| RR-R39 | Not an R0 feasibility certificate: its weaker hull circuit supplies no common source/anchor tuple here. |
| Basin floors, TRA-HC/S129/R33 gates and prime-$D$ assumptions | Deliberately omitted. |

This is the complete declared partial comparator, not a claim to impose every theorem in the repository. Later source-height or rise-budget cuts are not silently added to R0.

## Objective, integer projection and coverage

Let $f(s)=\log(1+1/(3s))$. For nonempty $\mathscr Y_\theta(x)$ define

```math
\begin{gathered}
\operatorname{Budget}_\theta(x)=
\max_{y\in\mathscr Y_\theta(x)}\sum_{t\in O}f(2^{h_t}\operatorname{Green}(y)_t),\\
B_t=\left\lfloor\max_{y\in\mathscr Y_\theta(x)}2^{h_t}\operatorname{Green}(y)_t\right\rfloor.
\tag{RR-CAR.14}
\end{gathered}
```

Positivity and compactness supply these maxima. Empty $\mathscr Y$ rejects. Let $\mathscr I_\theta(x)$ be tuples of positive odd unit integers at most $B_t$, obeying the observed entrance classes on $O$, pairwise distinct starts, OddNext injection on $A$ and $T^\ell$ injection on $O$. Then

```math
\operatorname{Demand}_\theta(x)=\min_{s\in\mathscr I_\theta(x)}\sum_{t\in O}f(s_t),
\qquad\min\varnothing=+\infty.
\tag{RR-CAR.15}
```

Every R0 witness projects to this tuple set, but a minimizing tuple need not lift back to a common source. Demand $>$ Budget therefore soundly rejects; exact optimization is a benchmark, not a claimed inexpensive algorithm. Combine charges only on disjoint original states or through a justified joint optimization. Proper-subset product gaps cannot be substituted into a full-cycle equality. [GC-R8](../../../direct-exclusion/geometric-complexity/results/GC-repayment-boundary-results.md) supplies the automatic proper-subproduct bound.

The nontrivial coverage obligation for a class $\mathcal B$ of records is

```math
\forall L\in\mathcal Z_{u,z}\ \exists\theta\in\Theta_{\ell,K,M}(L)\cap\mathcal B,
\qquad
\forall\theta\in\mathcal B\ \forall x\in J_\theta:
\mathscr R_{\mathrm{reject}}(\theta,x)=\varnothing.
\tag{RR-CAR.16}
```

The rejecting relation must have its own zero-soundness proof. Mere availability of records establishes neither rejected-class entry nor universal rejection. A strictness claim additionally needs a full R0-feasible witness at the identical $(\theta,x)$. This model definition establishes no whole-row exclusion, neutral descent, small universal observation budget or noncoprime transfer.
