# Exact filter targets and prefix completion

Date: 2026-10-03. Status: proved reductions and a conditional nonattainment
boundary; no neutral-filter existence or positive-cycle exclusion.
This file follows the [results standard](../../../../results-file-standard.md).
[Work ledger](../work/order-apery-carry-work.md).

## Common Result Context

OAC-R27 concerns any finite poset $P$ with strictly positive real weights
$w(c)$ and $S(A)=\sum_{c\in A}w(c)$. An upper filter contains every successor
of each of its cells; $\uparrow_Pc$ and $\downarrow_Pc$ include $c$.
No Collatz or integrality premise is imposed in that result.

For OAC-R28–R29 use the coprime legal-profile context of
[RR-C.1–C.6 and RR-R23](../../relative-response/results/relative-response-results.md):
$n=u+z$, $0<z<u$, $\gcd(u,z)=1$, $D=2^n-3^u>1$,
$U_t=\lfloor tz/u\rfloor$, $a_t=U_{t+1}-U_t$, and

```math
L_0=L_u=0,\quad L_t\ge0,\quad L_{t+1}\le L_t+a_t,\quad
j_t(L)=t+U_t-L_t,\quad
w(L)=\prod_{t=0}^{u-1}1\,0^{a_t+L_t-L_{t+1}}.
\tag{OAC-EF.1}
```

$I(L)$ is the semigroup predecessor ideal defined in RR-C.3, with a column
cell $(t,h)$ for $1\le t<u$, $1\le h\le L_t$ and weight
$2^{t+U_t-h-2}3^{u-1-t}$. Write its sum as $S_+$.
Containment $K\le L$ is equivalent to $I(K)\subseteq I(L)$, and

```math
\rho(K)-\rho(L)=4S_+(I(L)\setminus I(K)),\qquad
\rho(K)=\sum_t2^{j_t(K)}3^{u-1-t}.
\tag{OAC-EF.2}
```

These and fixed-row numerator injectivity are imported proved dictionary
facts. A legal prefix $P_b$ means a length-$b$ word that extends to some
legal $K\le L$; this definition includes nonemptiness of its completion family.
Physical integer iteration is $T(x)=(3x+1)/2$ for odd $x$ and $T(x)=x/2$
for even $x$.

## OAC-R27 — two-sided exact-mass propagation

**Status: proved.** For target $T_0>0$ in the finite weighted poset $P$, set

```math
E=\{c\in P:S(\uparrow_Pc)>T_0\},\quad P_1=P\setminus E,\quad
C=\{c\in P_1:S(P_1)-S(\downarrow_{P_1}c)<T_0\}.
\tag{OAC-R27.1}
```

Every upper filter of exact mass $T_0$ omits $E$ and contains $C$.
If $S(C)>T_0$ there is no solution; if $S(C)=T_0$, $C$ is the unique solution.
Otherwise put $P_2=P_1\setminus C$ and $T_2=T_0-S(C)$. Then

```math
\{F\in\mathcal U(P):S(F)=T_0\}
\longleftrightarrow
\{F_2\in\mathcal U(P_2):S(F_2)=T_2\},\qquad F=C\cup F_2.
\tag{OAC-R27.2}
```

**Bound Result.** Iteration has at most $|P|$ changing steps. Reject a target
outside $[0,S(P)]$; target zero forces the empty residual filter. At any
nontrivial stable residual $(P_*,T_*)$,

```math
0<T_*<S(P_*),\qquad
S(\uparrow_{P_*}c)\le T_*,\quad
S(P_*)-S(\downarrow_{P_*}c)\ge T_*\quad(c\in P_*).
\tag{OAC-R27.3}
```

**Proof.** Containing $c$ forces $\uparrow c$, establishing absence of $E$.
$E$ is a downset, so $P_1$ is upper in $P$. A filter omitting $c$ omits
$\downarrow c$; if its complement mass is too small it cannot reach $T_0$.
Thus every solution contains $C$. The set $C$ is upper in $P_1$ and hence
in $P$, and adjoining it to an upper filter of the induced $P_2$ preserves
upper closure. This proves the bijection and mass subtraction. Positivity
proves the empty/unique cases. Each changing step fixes at least one new cell;
at a stable step both forcing tests fail, giving OAC-R27.3. $\square$

**Scope.** Logical-step count is not a bit-complexity estimate. At a stable
residual, each cell has a containing filter of mass at most the target and an
omitting filter of mass at least the target. These witnesses need not have
exact target mass. Joint arithmetic can still reject the target; stability
does not prove attainment. The lower-threshold core alone does not exhaust
exact-target propagation.

## OAC-R28 — exact prefix-forced filter and completion spectrum

**Status: proved.** Let $P_b$ be a legal prefix, $2\le b\le n$, with $q$
ones at $p_0<\cdots<p_{q-1}<b$. Set $J_t=p_t$ for $t<q$ and, if $q<u$,

```math
J_q=\max\{b,j_q(L)\},\qquad
J_t=\max\{j_t(L),J_{t-1}+1\}\quad(q<t<u),\qquad
K_t^{\max}=t+U_t-J_t,\quad K_u^{\max}=0.
\tag{OAC-R28.1}
```

If $q=u$, the observed positions already determine the unique completion.
In either case $K^{\max}$ is legal, completes $P_b$, and dominates every
legal completion coordinatewise. Consequently

```math
F_L^*(P_b):=I(L)\setminus I(K^{\max})
=\bigcap_{\substack{K\le L\text{ legal}\\w(K)[0:b]=P_b}}
\bigl(I(L)\setminus I(K)\bigr).
\tag{OAC-R28.2}
```

For a legal extension $P_b\prec P_{b'}$, the forced filters are nested.
At $b<n$, intersecting $F_L^*(P_b\varepsilon)$ over all legal next bits
$\varepsilon$ gives $F_L^*(P_b)$. There is no next-bit recursion at $b=n$.

Now additionally suppose $I(L)\ne\varnothing$, $x=\rho(L)/D$ is an ordinary
positive integer, $m\in\mathbb Z$, and $x+4m>0$ has prefix $P_b$. Let
$H\subseteq I(L)$ be a separately imposed upper-filter core;
consider only completions whose removal filter contains $H$. Define

```math
R_b=2^{b-2},\quad B=S_+(H\cup F_L^*(P_b)),\quad
E_L=S_+(I(L))-\min_{c\in\operatorname{Min}I(L)}w(c),\quad
W_K=S_+(I(L)\setminus I(K)).
\tag{OAC-R28.3}
```

**Bound Result.** For nonzero children $K\ne0$,

```math
W_K\in[B,E_L]\cap(Dm+R_b\mathbb Z).
\tag{OAC-R28.4}
```

If $B>E_L$ there are none. Otherwise the number of such completion filters
is at most $1+\lfloor(E_L-B)/R_b\rfloor$; in particular $E_L-B<R_b$
gives at most one. The mechanical child $K=0$ is a separate exact candidate.
The arithmetic progression in OAC-R28.4 is an upper envelope, not a claim
that every listed mass is attained.

**Proof.** In any completion, the next unobserved one is at least $b$ and
at least its parent position; subsequent ones are strictly increasing.
Thus its positions dominate the recursive $J_t$. Existence of one legal
completion ensures $J_t\le t+U_t$. The constructed positions therefore give
a legal contained completion, proving maximality and the exact intersection.
The tree formulas follow by partitioning completions by their next bit.

If $p=q$ and $\rho(P_b)$ is the finite-prefix numerator, parity coding and
full-word composition give

```math
x+4m\equiv-3^{-p}\rho(P_b)\pmod{2^b},\qquad
\rho(K)\equiv3^{u-p}\rho(P_b)\pmod{2^b}.
\tag{OAC-R28.5}
```

Since $D\equiv-3^u\pmod{2^b}$ and $\rho(L)=Dx$, subtraction and division
by four yield $W_K\equiv Dm\pmod{R_b}$. Every completion removes the union
in $B$. A nonempty remaining ideal contains a minimal parent cell, giving
$W_K\le E_L$. Progression counting and fixed-parent mass injectivity prove
the filter bound. All sources with this prefix have the same $m\bmod R_b$
by RR-R23, so source multiplicity does not create new mass classes. $\square$

**Scope.** The exact forced filter sharpens the observed-one subset in HERON
MS11 by using trailing zeros too. A unique abstract completion need not be
followed by the actual integer source. No noncoprime prefix/filter extension
is asserted.

## OAC-R29 — node occupancy without a completing source

**Status: proved conditional boundary. Bound Result.** Retain the positive
integer zero parent of OAC-R28. Let $m_*\ge8$ be an integer and $c\bmod8$
a residue such that every source $x+4d$, $1\le d\le m_*$, $d\equiv c\pmod8$,
fails to follow any full length-$n$ legal contained word. Their first five bits
are a common word $Q_c$. If $Q_c$ is legal, then for every

```math
5\le b<n,\qquad 2^{b-2}\le m_*,
\tag{OAC-R29.1}
```

every legal length-$b$ descendant prefix extending $Q_c$ has an actual source
in that same forbidden class. Each such source follows that prefix and fails
later, before completing the period. Thus the legal subtree is occupied
node by node through depth at most
$\min\{n-1,\lfloor\log_2m_*\rfloor+2\}$, despite having no completing
source from this class.

**Proof.** RR-R23 assigns each legal prefix one multiplier residue modulo
$2^{b-2}$. A consecutive interval of $m_*\ge2^{b-2}$ multipliers contains
a representative. Reduction modulo eight recovers $c$, because $b\ge5$
and the prefix extends $Q_c$. The assumed forbidden class gives later failure.
Different nodes may require different representatives. $\square$

**Scope.** The forbidden class is a hypothesis, supplied on the exact
[RR-R61](../../relative-response/results/relative-response-results.md) domain
used by WOLF CF18. If $Q_c$ is illegal, the class already fails by depth five.
This excludes inference from node-wise occupancy to one persistent source;
it does not exclude children outside the selected class or prove a cycle exists.

## Source map and open boundary

- OAC-R27 merges KITE FC's lower-threshold core into TC1's exact two-sided
  reduction; IBEX10/14 independently accepts the scoped statements.
- OAC-R28 merges WOLF CF16 and HERON MS10/MS12; KITE10/18 and WOLF10/12
  independently accept the respective components and the merged interface.
- OAC-R29 is the supplied-forbidden-class form of WOLF CF18, independently
  accepted by KITE10/18. CF15/CF17 retain useful finer-prefix/reuse counts
  in coordination and are not discarded.

The remaining distinction is between exact abstract completions and one
integer source realizing a complete word. Source/review pins, supporting
controls and pruning are in the [CR10 integration receipt](../../../coordination/rounds/cr10/2026-10-03-cr10-LOP8-13-int.md).
