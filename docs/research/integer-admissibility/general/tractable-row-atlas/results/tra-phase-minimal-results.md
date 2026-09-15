# Full Phase-Minimal Mechanical-Prefix Downsets

Date: 2026-09-11. Status: verified analytic results.

This file follows the [results-file standard](../../../../results-file-standard.md),
including stable labels, explicit status and scope, derivations, and reusable
named subresults. Source: the user-supplied theory return reviewed in
[the audit](../audits/TRA-phase-minimal-audit.md) and
[work Entry 29](../work/tractable-row-atlas-work-02.md#entry-29-full-phase-minimal-counterfamilies).
The numbered derivations below are the proof record. No computational
certificate or novelty/priority claim is used.

## Common Result Context

```math
\begin{gathered}
(n,u,z)\in\mathbb Z_{>0}^3,\quad n=u+z,\quad0<z<u,\quad
\gcd(u,z)=1,\quad D=2^n-3^u>1,\\
U_t=\lfloor tz/u\rfloor,\quad m_t=t+U_t,\quad
 a_t=U_{t+1}-U_t,\\
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:L_0=L_u=0,
\ L_{t+1}\le L_t+a_t\},\\
g_t(L)=a_t+L_t-L_{t+1},\quad j_t(L)=m_t-L_t,\quad
w(L)=\prod_{t=0}^{u-1}10^{g_t(L)},\\
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t},\quad
\omega_t=2^{m_t}3^{u-1-t},\quad
m_{\mathrm{mech}}(n,u)=\rho(w(0))/D.
\tag{TRA-PM.1}
\end{gathered}
```

Order and meet are coordinatewise; $K<L$ means $K\le L$, $K\ne L$.
The symbols $U_t,m_t$ are local mechanical coordinates, not sheet powers
or the mechanical minimax value. The raw phase definitions are

```math
\begin{gathered}
\operatorname{EndRes}_D(L)=[\rho(w(L))]_D,\\
\operatorname{PhaseFib}_a=\{L\in\mathcal L_{u,z}:\operatorname{EndRes}_D(L)=a\},\\
\operatorname{MinPhase}_a=\{L\in\operatorname{PhaseFib}_a:
\nexists K<L,\ K\in\operatorname{PhaseFib}_a\}.
\tag{TRA-PM.2}
\end{gathered}
```

Here $a$ in a fiber subscript is a scalar residue, distinct from the indexed
mechanical increments $a_t$. Rooting is the canonical maximum-walk root.
It is not assumed to minimize the rational orbit state.

Let $\Gamma=\langle u,z\rangle$, $P_{u,z}=\mathbb Z_{>0}\setminus\Gamma$,
ordered by $x\preceq y\iff y-x\in\Gamma$. The ideal corresponding to $L$ is

```math
I(L)=\{[zt]_u+(h-1)u:1\le t<u,\ 1\le h\le L_t\},\qquad
|I(L)|=\sum_{t=1}^{u-1}L_t.
\tag{TRA-PM.3}
```

The geometry and proper-filter exposure used below are

```math
\begin{gathered}
\sigma(L)=|\{t:L_t>0\}|,\quad \operatorname{ht}(L)=\max_tL_t,\quad
\operatorname{rise}(L)=\sum_{t=0}^{u-1}(L_{t+1}-L_t)_+,\\
b_{\min}(I)=|I\cap\{1,\ldots,z-1\}|,\quad
r_{\mathrm{def}}(L)=|\{t:g_t(L)>0\}|,\\
t(r)=[z^{-1}r]_u,\quad L_r^{\mathrm K}=L_{t(r)},\quad
\operatorname{plat}_{\mathrm K}(L)=1+\sum_{r=1}^{u-1}
\mathbf1_{\{L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}\}},\\
s_+([zt]_u+(h-1)u)=\omega_t2^{-h}/4,\quad S_+(F)=\sum_{x\in F}s_+(x),\\
E(I)=\max\{S_+(F):F\subsetneq I,\ F\text{ is an upper filter in }I\}
\quad(I\ne\varnothing).
\tag{TRA-PM.4}
\end{gathered}
```

**Imported proved.** Packet 14, `MW14.19b`, gives fixed-row numerator
injectivity and $\rho(w(0))-\rho(w(L))=4S_+(I(L))$.
Its legal ideal correspondence and coprime enumeration give
$|P_{u,z}|=(u-1)(z-1)/2$ and
$|\mathcal L_{u,z}|=\binom nu/n$.
Delta 03, `SP14D3.7a`–`.7b`, supplies the positive inverse and gauge for
$X^{\mathrm{odd}}(L)=(\mathsf A_L)^{-1}\mathbf1$, where
$(\mathsf A_Lf)_t=2^{1+g_t(L)}f_{t+1}-3f_t$.
The two record-row imports used only in S103 are identified there.
[Packet 14](../../../state-packets/current/ia-state-packet-14.md) and
[Delta 03](../../../state-packets/current/ia-state-delta-14-03.md) retain their
original scopes.

## TRA-S98 — Phase-Injective Principal Downset And Geometry

**Bound Result.** **Status: Proved.** For $c\in\mathbb Z$, $0\le c\le z-2$, define

```math
\begin{gathered}
\tau_c=\left\lceil\frac{(c+1)u}{z}\right\rceil,\quad b_c=\tau_c+c,\\
L^{\mathrm{cap},c}_t=(U_t-c)_+\ (0\le t<u),\quad L^{\mathrm{cap},c}_u=0,\\
\operatorname{PrefDown}_c=[0,L^{\mathrm{cap},c}]_{\mathcal L},\quad
P_c=w(0)[0:b_c].
\tag{TRA-S98.1}
\end{gathered}
```

Then

```math
\operatorname{PrefDown}_c
=\{L\in\mathcal L_{u,z}:L_t=0\ (0\le t<\tau_c)\}.
\tag{TRA-S98.2}
```

Under $2^{b_c}>m_{\mathrm{mech}}(n,u)$,

```math
\begin{gathered}
\forall a\in\mathbb Z/D\mathbb Z:\quad
\operatorname{PrefDown}_c\cap\operatorname{PhaseFib}_a
\subseteq\operatorname{MinPhase}_a,\qquad
|\operatorname{PrefDown}_c\cap\operatorname{PhaseFib}_a|\le1,\\
L\in\operatorname{PrefDown}_c,\ K\in\mathcal L_{u,z},\ K<L
\Longrightarrow\operatorname{EndRes}_D(K)\ne\operatorname{EndRes}_D(L).
\tag{TRA-S98.3}
\end{gathered}
```

For every allowed $c$, independently of this certificate,

```math
\begin{gathered}
\sigma(L^{\mathrm{cap},c})=u-\tau_c,\\
\operatorname{ht}(L^{\mathrm{cap},c})
=b_{\min}(I(L^{\mathrm{cap},c}))
=\operatorname{rise}(L^{\mathrm{cap},c})=z-c-1,\\
\operatorname{plat}_{\mathrm K}(L^{\mathrm{cap},c})\ge z-c,\\
|P_{u,z}|-|I(L^{\mathrm{cap},c})|
=\sum_{t=1}^{\tau_c-1}U_t+c(u-\tau_c),\\
\operatorname{Ret}_c(L):=L\wedge L^{\mathrm{cap},c},\quad
0\le L_t-\operatorname{Ret}_c(L)_t\le c\quad(0\le t\le u).
\tag{TRA-S98.4}
\end{gathered}
```

**Proof.**

1. Since $u/z>1$ and $\gcd(u,z)=1$,
   $U_{\tau_c-1}=c$, $U_{\tau_c}=c+1$, and $a_{\tau_c-1}=1$.
   The cap is legal, with positive support $[\tau_c,u-1]$.
   Any legal $L$ vanishing before $\tau_c$ satisfies
   $L_t\le\sum_{j=\tau_c-1}^{t-1}a_j=U_t-c$ for $t\ge\tau_c$.
   This proves (S98.2) and downward closure.
2. In this region $j_t(L)=m_t$ for $t<\tau_c$, with
   $m_{\tau_c-1}=b_c-1$. Later one positions satisfy $j_t(L)\ge t+c\ge b_c$.
   Thus every word shares precisely the asserted prefix of length $b_c$
   and weight $\tau_c$. For $L,K$ in the region,
   $2^{b_c}\mid\rho(w(L))-\rho(w(K))$. Positivity and monotonicity give
   $|\rho(w(L))-\rho(w(K))|<\rho(w(0))<2^{b_c}D$.
   Equal phases would make this difference divisible by $2^{b_c}D$, since
   $D$ is odd. It must vanish, and numerator injectivity gives $L=K$.
   Downward closure then proves full minimality, including arbitrary legal
   upper-filter removals.
3. The cap visits each height from $0$ through $z-c-1$. This proves the
   height, rise and plateau assertions. Minimal gaps are exactly
   $1,\ldots,z-1$: a gap $x\ge z$ has the positive gap predecessor $x-z$,
   while no smaller positive gap can be a predecessor below $z$.
   A bottom cell has $h=1$, $[zt]_u<z$, equivalently $a_{t-1}=1$.
   There are $U_{u-1}-U_{\tau_c-1}=z-1-c$ active such cells.
4. Subtract the cap from the maximal profile $U_t$ for $t<u$ to obtain the
   area formula. Coordinatewise minima preserve legality: use the increment
   inequality of whichever bridge attains the minimum at $t$.
   Since $U_t-(U_t-c)_+=\min(U_t,c)$, the meet has the asserted error and is
   the identity on the downset.

**Discussion.** A sharper sufficient certificate is
$\rho(w(0))-\rho(w(L^{\mathrm{cap},c}))<2^{b_c}D$; the proof uses that
exact span unchanged. Neither certificate is claimed necessary. The meet
retraction does not preserve phase. Injectivity is confined to the downset;
other incomparable minima may exist in the same phase outside it.

## TRA-S99 — Retained Population

**Bound Result.** **Status: Proved.** Put
$v=u-\tau_c\ge1$, $q=z-c-2\ge0$, $N'=v+q=n-b_c-2\ge1$. Then

```math
|\operatorname{PrefDown}_c|\ge\frac1{N'}\binom{N'}v,\qquad
b_c+2\le z/2\Longrightarrow
|\operatorname{PrefDown}_c|\ge8^{-(b_c+2)}|\mathcal L_{u,z}|.
\tag{TRA-S99.1}
```

**Proof.**

1. Partition length-$N'$, weight-$v$ words into necklaces. Root the walk
   $N'|W[0:k]|_1-vk$ at a minimum; it is nonnegative. Its zero-indexed one
   positions obey $p_j(W)\le\lfloor jN'/v\rfloor$ (apply nonnegativity at
   the prefix immediately before that one). Every necklace supplies a word,
   and each has at most $N'$ roots. This also covers $q=0$, $N'=1$, and
   noncoprime $(v,q)$.
2. Concatenate $P_cW00$. Since
   $q=z-c-2<(u-\tau_c)z/u=vz/u$, its later one positions satisfy
   $b_c+p_j(W)\le b_c+j+\lfloor jz/u\rfloor
   \le m_{\tau_c+j}-1$.
   Earlier positions are mechanical; total composition is $(n,u)$.
   Increasing one positions give legal nonnegative bridges, positive on
   $[\tau_c,u-1]$, in the required downset. The concatenation is injective.
3. Delete $\tau_c$ ones and $c+2$ zeros from the binomial parameters
   $(n,u,z)$. A deletion of one has ratio $u'/n'$ and a deletion of zero
   has ratio $z'/n'$ at that step. If $b_c+2\le z/2$, both remaining counts
   are at least $z/2$, and $n'\le n$. Positive $D$ implies $z>u/2$
   (otherwise $2^n\le2^{3u/2}<3^u$); also $n<2u$. Hence each ratio is
   at least $z/(2n)>1/8$.
   Thus $\binom{N'}v\ge8^{-(b_c+2)}\binom nu$; use $N'\le n$.

## TRA-S100 — Uniform Logarithmic Trimming

**Bound Result.** **Status: Proved using the imported logarithmic-form bound.**
There are absolute effective constants $C_1,C_2,C_3$ and an effective $u_0$
such that every row in the common context with $u\ge u_0$ admits an allowed
$c$ with

```math
\begin{gathered}
m_{\mathrm{mech}}(n,u)\le(2u)^{C_1},\quad
\max(c,\tau_c,b_c)\le C_3\log u,\quad 2^{b_c}>m_{\mathrm{mech}}(n,u),\\
\sigma(L^{\mathrm{cap},c})=u-O(\log u),\quad
\operatorname{ht}(L^{\mathrm{cap},c})=b_{\min}(I(L^{\mathrm{cap},c}))=z-O(\log u),\\
|I(L^{\mathrm{cap},c})|=|P_{u,z}|-O(u\log u),\quad
\operatorname{plat}_{\mathrm K}(L^{\mathrm{cap},c})\ge z-O(\log u),\\
|\operatorname{PrefDown}_c|\ge u^{-C_2}|\mathcal L_{u,z}|,\quad
\sup_{L\in\mathcal L_{u,z}}\|L-\operatorname{Ret}_c(L)\|_\infty=O(\log u).
\tag{TRA-S100.1}
\end{gathered}
```

**Imported proved.** Bugeaud, *B′*, arXiv:2209.00275v1 (2022), Theorem 1.1,
equation (1.2), printed p. 2, gives, for fixed algebraic numbers $2,3$ and
nonzero integer coefficients $(n,-u)$, an effective constant $C_0>0$ with
$|n\log2-u\log3|\ge(2u)^{-C_0}$ in $u<n<2u$.
The field degree is $1$, not the row determinant $D$; nonvanishing follows
from unique prime factorization. See the
[primary text](https://arxiv.org/pdf/2209.00275v1) and
[verified source translation](../references/sources.md#tra-pm-logarithmic-form-import).

**Proof.** Each mechanical weight is at most $2^n/3$, since
$m_t\le nt/u$ and $2^{n/u}/3>1$. Consequently
$m_{\mathrm{mech}}\le u/[3(1-\Lambda_{n,u}^{-1})]$, where
$\Lambda_{n,u}=2^n/3^u$. For $0<\log\Lambda_{n,u}\le1$, use
$1-e^{-x}\ge x/2$; for larger $x$ use $1-e^{-x}\ge1-e^{-1}$.
The imported bound gives the polynomial estimate after enlarging $C_1$.
Because $1<u/z<2$, $b_0=2$, $b_{z-2}=n-3$, and successive $b_c$ increments
are $2$ or $3$. The first $b_c$ exceeding $\log_2m_{\mathrm{mech}}$ is
$O(\log u)$ and exists for sufficiently large $u$.
Then $b_c+2\le z/2$ eventually. Apply S98–S99; the geometric error is
$O(u\log u)$ and $8^{-O(\log u)}$ is an inverse polynomial.

**Discussion.** The constants are effective existence constants; this
statement supplies no practical uniform cutoff. Support, height, bottom
count and area approach their legal maxima in relative terms, since
$z>u/2$ and $|P_{u,z}|=(u-1)(z-1)/2$. The plateau lower bound is linear;
no near-maximal plateau ratio is asserted. Population size alone implies
no computational hardness.

## TRA-S101 — Near-Critical Unbounded Exposure

**Bound Result.** **Status: Proved.** Along sufficiently large upper continued-
fraction convergents $n/u$ of $\lambda_3=\log_2 3$, choose $c$ as in S100.
Then $0<\varepsilon_{n,u}<1/u$ and

```math
\begin{gathered}
\frac{S_+(I(L^{\mathrm{cap},c}))}{D}\ge\frac{u(u-\tau_c)}{48},\\
\frac{E(I(L^{\mathrm{cap},c}))}{D}
\ge\frac{u(u-\tau_c-4)}{48}=\Omega(u^2).
\tag{TRA-S101.1}
\end{gathered}
```

**Proof.** Convergents are coprime and give infinitely many upper rows;
$0<z<u$ eventually. The logarithmic-form lower bound makes
$D=3^u(2^{\varepsilon_{n,u}}-1)>1$ eventually.
For $0\le t<u$, $m_t>nt/u-1$ gives
$\omega_t\ge3^{u-1}/2$. Each active height is at least one, so coarea gives
$S_+(I)\ge(u-\tau_c)3^u/48$. Convexity of $2^x$ on $[0,1]$ gives
$2^x-1\le x$, hence $D<3^u/u$.
The first active cell at $t=\tau_c,h=1$ is a global bottom cell.
Its singleton is an ideal, so removing its complement is an allowed proper
filter. That cell has mass $\omega_{\tau_c}/8\le2^n/24\le3^u/12$
for these sufficiently large rows. Subtract it and divide by $D$;
$u-\tau_c-4$ is eventually positive.

**Discussion.** This refutes the unrestricted implication from full
phase-minimality to $E(I)<D$. It does not refute a zero-restricted exposure
or neutral-removal hypothesis. No determinant factorization is used.

## TRA-S102 — Height-Two Cube And Rational-State Window

**Bound Result.** **Status: Proved.** For an allowed $c$ satisfying the S98
certificate, set $A_c=\{t:\tau_c<t<u,\ a_{t-1}=1\}$. Let $k_t\in\{0,1\}$
be independent at $t\in A_c$ and zero elsewhere, and define

```math
L^{\mathrm{cube},\mathbf k}_t=
\begin{cases}0,&t<\tau_c,\\1+k_t,&\tau_c\le t<u,\end{cases}
\qquad L^{\mathrm{cube},\mathbf k}_u=0.
\tag{TRA-S102.1}
```

These $2^{z-c-2}$ bridges occupy distinct raw phases and are fully
phase-minimal. Every member satisfies

```math
\begin{gathered}
\sigma=u-\tau_c,\quad b_{\min}=z-c-1,\quad
\operatorname{ht}\le2,\quad g_t\le3,\quad r_{\mathrm{def}}\ge\lceil z/3\rceil,\\
k_t=\mathbf1_{\{[zt]_u\text{ even}\}}\ (t\in A_c)
\Longrightarrow\operatorname{plat}_{\mathrm K}(L^{\mathrm{cube},\mathbf k})\ge z-2c-3.
\tag{TRA-S102.2}
\end{gathered}
```

Along the upper-convergent rows of S101, every cube member satisfies

```math
\begin{gathered}
X_t^{\mathrm{odd}}(L^{\mathrm{cube},\mathbf k})>u^2/24\quad(0\le t<u),\qquad
X_0^{\mathrm{odd}}(L^{\mathrm{cube},\mathbf k})\le m_{\mathrm{mech}}(n,u),\\
u^2\ge24\cdot2^{71}\Longrightarrow
\text{every rational physical orbit state}>2^{71},\\
0<\varepsilon_{n,u}\le z/2^{71}\quad\text{for sufficiently large }u.
\tag{TRA-S102.3}
\end{gathered}
```

**Proof.**

1. A rise to height two is allowed only when $a_{t-1}=1$; all other
   changes are flat or downward except the permitted first rise at $\tau_c$.
   At these later rise sites $U_t-c\ge2$, so each bridge is below the cap.
   There are $z-c-2$ sites. S98 gives full minimality and distinct phases.
   The support contains the same bottom cells as the cap. Since
   $0\le L_t\le2$ and $a_t\le1$, $g_t\le3$ and
   $z=\sum_tg_t\le3r_{\mathrm{def}}$.
2. For ranks $1,\ldots,z-1$, the corresponding phases are exactly mechanical
   rise sites. Apart from the $c+1$ excluded early sites (including
   $\tau_c$), their heights alternate between one and two by rank parity.
   Of $z-2$ interior adjacent comparisons at most $2(c+1)$ are spoiled.
   Adding one for the plateau count yields $z-2c-3$; if this is negative
   the lower bound is simply vacuous.
3. A cyclic mechanical arc of $\ell$ odd steps has physical length
   $\lfloor(t+\ell)n/u\rfloor-\lfloor tn/u\rfloor$ using the extended
   mechanical positions; it differs from $\ell n/u$ by less than one.
   Each term in the positive inverse formula is therefore at least
   $3^{u-1}/2$ on a positive row. Thus
   $X_t^{\mathrm{odd}}(0)\ge u3^{u-1}/(2D)>u^2/6$ on the convergents.
4. The gauge identity is
   $X^{\mathrm{odd}}(L)=\operatorname{diag}(2^L)\mathsf A_0^{-1}2^{-L}$.
   Entrywise positivity and $0\le L_t\le2$ imply
   $X_t^{\mathrm{odd}}(L)\ge X_t^{\mathrm{odd}}(0)/4$.
   The intermediate physical states after an odd departure are positive
   powers of two times the following odd state, so satisfy its lower bound.
   At the canonical root use $X_0=\rho(w(L))/D\le m_{\mathrm{mech}}$.
   Finally $\varepsilon<1/u\le z/2^{71}$ eventually.

**Discussion.** These are rational states along the prescribed binary word;
no integral parity genealogy is established. At most one cube member has
zero phase, leaving at least $2^{z-c-2}-1$ nonzero-phase controls. Large
exposure is proved for the tall cap, not asserted here for every cube member.

## TRA-S103 — Strict-Record Row Specialization

**Bound Result.** **Status: Proved using the stated packet imports.** On

```math
(n,u,z)=(217976794617,137528045312,80448749305),\quad
c=27,\quad \tau_c=48,\quad b_c=75,
\tag{TRA-S103.1}
```

Packet 14 `MW14.XRS30.3` supplies $m_{\mathrm{mech}}(n,u)<2^{75}$.
Thus the full downset $L_1=\cdots=L_{47}=0$ is phase-injective, and

```math
\begin{gathered}
\sigma(L^{\mathrm{cap},27})=137528045264,\quad
\operatorname{ht}(L^{\mathrm{cap},27})=b_{\min}(I(L^{\mathrm{cap},27}))=80448749277,\\
\sup_L\|L-\operatorname{Ret}_{27}(L)\|_\infty\le27,\quad
|A_{27}|=80448749276,\quad
\operatorname{plat}_{\mathrm K}(L^{\mathrm{cube},\mathbf k_{\mathrm{alt}}})\ge80448749248,\\
w(L^{\mathrm{cap},27})=P_{27}1^{u-48}0^{z-27},\quad
r_{\mathrm{def}}(L^{\mathrm{cap},27})=28,\\
\operatorname{EndRes}_D(L^{\mathrm{cap},27})=
[3^{u-48}\rho(P_{27})+2^{75}(3^{u-48}-2^{u-48})]_D\ne0.
\tag{TRA-S103.2}
\end{gathered}
```

**Proof.** The exact inequalities $27u<47z<28u<48z<29u$ give
$U_{47}=27$, $U_{48}=28$. The displayed row is coprime and positive as
in the packet. S98 and S102 give the geometry. After the fixed prefix,
the cap places all remaining ones consecutively; $\rho(1^v)=3^v-2^v$
and numerator concatenation give the phase formula.
There are $27$ prefix zeros, each in a distinct positive gap, and one
terminal positive gap, giving defect $28$.
If the phase were zero, the standard integer-admissibility correspondence
would give a positive integral cycle. Any shorter word period would divide
both $n$ and $u$, impossible on the coprime row. This is not the trivial
cycle, whose composition ratio is $2$. The retained nontrivial least-period
positive-cycle floor $r_{\mathrm{def}}\ge92$ (`MW14.AOP2`) contradicts $28$.
This is a symbolic specialization of imported bounds, not a new large-row
computation or a computed decimal residue.

## TRA-S104 — Remaining Zero Compatibility

**Bound Result.** **Status: Proved.** Under the S98 certificate set

```math
x_c=\operatorname{PrefState}_{b_c}(P_c)
=[-3^{-\tau_c}\rho(P_c)]_{2^{b_c}}.
\tag{TRA-S104.1}
```

Then

```math
\begin{gathered}
L\in\operatorname{PrefDown}_c,\ \operatorname{EndRes}_D(L)=0
\Longrightarrow \rho(w(L))/D=x_c,\\
\operatorname{PrefDown}_c\cap\operatorname{PhaseFib}_0\ne\varnothing
\iff x_cD\in\{\rho(w(L)):L\in\operatorname{PrefDown}_c\},\\
\text{the intersection has at most one member},\\
x_c<2^{71}\ \text{or}\ x_c>\lfloor m_{\mathrm{mech}}(n,u)\rfloor
\Longrightarrow
\nexists L\in\operatorname{PrefDown}_c\cap\operatorname{PhaseFib}_0
\text{ satisfying the retained cycle window}.
\tag{TRA-S104.2}
\end{gathered}
```

**Proof.** Write $w=P_cV$; modulo $2^{b_c}$,
$\rho(w)\equiv3^{u-\tau_c}\rho(P_c)$ and $D\equiv-3^u$.
For an integral root $x=\rho(w)/D$, this gives
$x\equiv-3^{-\tau_c}\rho(P_c)$.
Since $1\le x\le m_{\mathrm{mech}}<2^{b_c}$, $x=x_c$.
The converse in the membership equivalence is exact divisibility; uniqueness
is S98. The two window rejections follow by comparison of the root bounds.

**Discussion.** Membership is an exact numerator-decoding boundary, not an
exclusion theorem. Full minimality permits nearly maximal geometry and the
specified near-critical controls; it supplies neither zero coverage by a
selected terminal class nor rejection of that class.

## Source Map

S98–S99 use the existing legal lattice, numerator injectivity and coprime
count, with new downset and counting derivations above. S100 additionally
uses Bugeaud Theorem 1.1 (1.2); S101–S102 use S100 and the existing coarea
and positive-gauge imports. S103 specializes S98/S102 and the packet's
strict-record ceiling and positive-cycle defect floor. S104 specializes
the existing prefix-state congruence to this downset. The received $Q$, $H$,
$\mu$, $\Lambda$, $\delta$ and $\xi_c$ are translated in the audit; no new
persistent symbol is introduced.
