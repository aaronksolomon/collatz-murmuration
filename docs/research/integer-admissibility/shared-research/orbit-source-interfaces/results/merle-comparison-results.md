# Transfer divisors, balanced prefixes and mechanical numerator bounds

Date: 2026-11-13. Status: adopted attributed intake; see the
[independent review/adoption record](../work/intake-work.md).
This file follows the [results standard](../../../../results-file-standard.md).
Sources: Merle–Macindoe, *One obstruction, three faces*, ledger L-A5/L-A11;
Merle's `ContentSeparation.lean` and `HH1997c_Demi_Preuves.lean`; Halbeisen
and Hungerbühler, *Acta Arithmetica* 78 (1997), 227–239, Lemmas 3, 5 and
Remark 1. [Bibliography, exact revisions and scope](../references/sources.md#verified-merle-intake--2026-11-13).
The arguments below are independently checkable mathematical rederivations.
No local Lean compilation, new priority claim or cycle exclusion is asserted.

## Common Result Context

Use chronological shortcut words with $T_0(x)=x/2$ and
$T_1(x)=(3x+1)/2$. For a word $w$ of length $n$ and weight $u$,

```math
T_w(x)=\frac{3^ux+\rho(w)}{2^n},\qquad
\rho(w)=\sum_{j:w_j=1}2^j3^{\#\{i>j:w_i=1\}},\qquad D=2^n-3^u.
\tag{OSI-C.C}
```

The empty word has numerator zero. Unless specified otherwise $n,u\ge1$;
then $D\ne0$ and $\gcd(D,6)=1$. Natural logarithms are written $\log$;
$\lambda_3=\log_2 3$ is irrational. Each result declares its own object:
binary word, homogeneous prefix, actual odd prefix, or mechanical numerator.
They are not interchangeable.

## OSI-C1 — Adjacent block transfers in the closure numerator

**Status: Proved.** For a finite list $P=((m_i,s_i))$ of pairs of
nonnegative integers, set $w(P)=1^{m_0}0^{s_0}1^{m_1}0^{s_1}\cdots$,
$u(P)=\sum m_i$ and $n(P)=\sum(m_i+s_i)$. Define the auxiliary fold

```math
W(\varnothing)=0,\qquad
W((m,s)Q)=3^{u(Q)}2^m(2^s-1)+2^{m+s}W(Q).
\tag{OSI-C1.1}
```

Then, including empty or zero-length blocks,

```math
W(P)=D(P)+\rho(w(P)).
\tag{OSI-C1.2}
```

For arbitrary prefix/suffix lists $A,B$ and nonnegative $m_1,s_1,m_2,c,s_2$,
the following pairs have equal $(n,u)$ and satisfy

```math
\begin{aligned}
P_+&=A((m_1,s_1+1),(m_2,c))B,&
P_-&=A((m_1,s_1),(m_2,c+1))B,\\
\rho(w(P_+))-\rho(w(P_-))
 &=2^{n(A)+m_1+s_1}3^{u(B)}(3^{m_2}-2^{m_2});\\[2mm]
Q_+&=A((m_1+1,s_1),(m_2,s_2))B,&
Q_-&=A((m_1,s_1),(m_2+1,s_2))B,\\
\rho(w(Q_+))-\rho(w(Q_-))
 &=-2^{n(A)+m_1}3^{u(B)+m_2}(2^{s_1}-1).
\end{aligned}
\tag{OSI-C1.3}
```

**Proof.** Concatenation gives
$\rho(ab)=3^{u(b)}\rho(a)+2^{n(a)}\rho(b)$ by splitting the sum in
OSI-C.C. The same identity holds for $D$ by adding and subtracting
$2^{n(a)}3^{u(b)}$. For one block,
$\rho(1^m0^s)=3^m-2^m$, so $D+\rho=2^m(2^s-1)$; concatenation
proves OSI-C1.2 by induction. Equal-weight tails have equal contributions
from the prefix, so a prefix multiplies their difference by $2^{n(A)}$.
For T1, expanding the two blocks in OSI-C1.1 and cancelling the suffix
term gives
$3^{u(B)}2^{m_1+s_1}(3^{m_2}-2^{m_2})$.
For T2 it gives
$-3^{u(B)+m_2}2^{m_1}(2^{s_1}-1)$.
The determinant cancels in each pair, proving OSI-C1.3.

**Discussion.** This is Merle's T1/T2 with an exact chronological bridge.
It does not depend on the source header's numerically checked identification
with its differently rooted $R_0$. When $D\ne0$, for a rational fixed point $x=\rho/D$,
the auxiliary fold equals $D(x+1)$. Blocks need not be maximal runs.

## OSI-C2 — Common-divisor restriction for a transfer pair

**Status: Proved.** For a pair in OSI-C1 with $n,u\ge1$, let $S$ be its
letter-scale factor: $3^{m_2}-2^{m_2}$ for T1 or $2^{s_1}-1$ for T2.
Writing its two numerators as $\rho_+,\rho_-$ gives

```math
\gcd(|D|,\rho_+,\rho_-)=\gcd(|D|,\rho_-,S).
\tag{OSI-C2.1}
```

In particular, if $D\mid\rho_-$, then

```math
D\mid\rho_+\iff D\mid S.
\tag{OSI-C2.2}
```

**Proof.** Subtract the numerators inside the gcd and apply OSI-C1.3.
Its power-of-two and power-of-three prefactor is coprime to $D$, so it
can be removed. OSI-C2.2 follows. This proves the prime-power version too,
without replacing $D$ by a reduced denominator.

**Discussion.** If $S=1$ and $|D|>1$, both neighbors cannot be integral;
if $S=0$, the restriction is vacuous. In general an additional
$D\nmid S$ condition is essential. There is no blanket assertion that
every integral word is isolated under every such transfer, and no exclusion
of a primitive integral word that has no integral neighbor.

## OSI-C3 — Balanced homogeneous occupancy and native prefix limits

**Status: Proved.** **Bound Result.** For $k\ge1$, put

```math
p_j=\lceil j\lambda_3\rceil,\quad a_j=j\lambda_3-p_j\quad(0\le j\le k),
\qquad a_{\min,k}=\min_{0\le j<k}a_j,\qquad
\mathcal R_k=\sum_{j=0}^{k-1}2^{a_{\min,k}-a_j}.
\tag{OSI-C3.1}
```

Then the positive exponents $e_j=p_{j+1}-p_j$ belong to $\{1,2\}$, and

```math
\frac{k}{2}<\mathcal R_k\le k,
\qquad \lim_{k\to\infty}\frac{\mathcal R_k}{k}=\frac1{2\log2}.
\tag{OSI-C3.2}
```

For every fixed $k$, there are arbitrarily large positive odd integer
entrances $x_0$ whose first $k$ odd transitions have these exponents.
For their actual odd states $x_0,\ldots,x_k$, set
$m_k(x_0)=\min_{0\le j<k}x_j$. Along these entrances,

```math
\lim_{x_0\to\infty}
\sum_{j=0}^{k-1}\frac{m_k(x_0)}{x_j}=\mathcal R_k.
\tag{OSI-C3.3}
```

Consequently no constants $C>0,\beta<1$ bound the left-hand occupancy
by $Ck^\beta$ uniformly over all distinct positive odd prefixes of length
$k$, even when restricted to exponents in $\{1,2\}$.

**Proof.** For $j>0$, $a_j=\{j\lambda_3\}-1\in(-1,0)$ and $a_0=0$.
Thus every difference in OSI-C3.1 is greater than $-1$ and at most zero.
Irrational-rotation equidistribution implies $a_{\min,k}\to-1$ and
$k^{-1}\sum_{j<k}2^{-a_j}\to\int_{-1}^0 2^{-t}\,dt=1/\log2$.
Multiplication gives OSI-C3.2. Equidistribution here is the classical
irrational-rotation theorem; for this application its Weyl sums are finite
geometric sums, whose normalized values tend to zero for every nonzero
integer frequency. Approximation of the bounded Riemann-integrable
function gives the displayed integral.

The odd-terminal cylinder for the prescribed exponents is one residue class
modulo $2^{p_k+1}$. One direct existence argument runs the recurrence
backwards from an odd $x_k$: successively impose one congruence modulo
$3$ at each inverse step. This fixes one class of odd endpoints modulo
$2\cdot3^k$ and produces odd integral predecessors; sufficiently large
endpoints make them all positive. Increasing that endpoint by $2\cdot3^k$
increases $x_0$ by $2^{p_k+1}$. Exact affine composition gives

```math
x_j=2^{a_j}(x_0+S_j),\qquad
S_j=\sum_{i=0}^{j-1}\frac{2^{p_i}}{3^{i+1}},\qquad S_0=0.
\tag{OSI-C3.4}
```

For fixed $k$, all $S_j$ are fixed. Dividing by $x_0$ makes the finite
vector converge to $(2^{a_j})_{j<k}$; minima and ratios converge, proving
OSI-C3.3. The slopes $2^{a_j}$ are pairwise distinct, since equality for
two indices would make a nonzero integer multiple of $\lambda_3$ integral.
Hence sufficiently large lifts have distinct states. For each large $k$,
choose such a lift with occupancy greater than $k/2$; since
$k/2>Ck^\beta$ eventually, the proposed uniform bound fails.

**Discussion.** OSI-C3.2 is L-A11's homogeneous control. The finite
minimum is not $-1$. OSI-C3.3 spells out its open-prefix transfer using the
standard native-cylinder/affine formulas; it is not a rational fixed-cycle
identity, a closed integer cycle, or a precise-return family. The limit
fixes $k$ first and lets the entrance grow; no rate uniform in $k$ or
constraint on entrance size is asserted. Circular Christoffel words are
different objects and inherit no $1/(2\log2)$ limit from this statement.

## OSI-C4 — Residue injection and suffix majorization

**Status: Proved.** **Bound Result.** Let $n,u\ge1$, $d=\gcd(n,u)$,
$v=u/d$, $r_j=jn\bmod u$ for $0\le j<u$, and $B\ge1$. For every
integer $K\in\{0,\ldots,u\}$,

```math
\tau(j)=r_j+\lfloor j/v\rfloor
\quad\text{is a permutation of }\{0,\ldots,u-1\},
\qquad
\sum_{j=K}^{u-1}B^{-r_j}
\le\sum_{j=K}^{u-1}\frac{B^d}{B^{u-j}}.
\tag{OSI-C4.1}
```

For any nonnegative nondecreasing weights $f_0,\ldots,f_{u-1}$,

```math
\sum_{j=0}^{u-1}B^{-r_j}f_j
\le\sum_{j=0}^{u-1}\frac{B^d}{B^{u-j}}f_j.
\tag{OSI-C4.2}
```

**Proof.** Each $r_j$ is a multiple of $d$ and
$0\le\lfloor j/v\rfloor<d$, so equality of two $\tau$ values forces
equality of both parts. Equality of residues implies $j_1\equiv j_2\pmod v$
because $n/d$ and $v$ are coprime; the equal quotients then force equal
indices. Also $0\le\tau(j)<u$, proving the permutation assertion.
Define the nonincreasing sequence $b_h=B^d/B^{h+1}$. Since
$\lfloor j/v\rfloor+1\le d$, one has $B^{-r_j}\le b_{\tau(j)}$.
Any $u-K$ distinct indices have sum of their $b$ values at most that of
the first $u-K$ indices. Reversing this last sum gives OSI-C4.1.
For any sequence $c_j$,
$\sum c_jf_j=f_0\sum c_j+\sum_{K=1}^{u-1}(f_K-f_{K-1})\sum_{j=K}^{u-1}c_j$.
All coefficients are nonnegative; substitute the suffix inequalities to
obtain OSI-C4.2.

**Discussion.** This is Merle's `tau_inj`/`suffix_dom` and the suffix form
of Halbeisen–Hungerbühler Lemma 3. It explicitly covers noncoprime rows.
It is a weighted finite-sum inequality, not source equidistribution.

## OSI-C5 — Mechanical numerator estimate and the half-bound

**Status: Proved.** **Bound Result.** For $n,u\ge1$ with $3^u<2^n$, define

```math
C_{n,u}=\sum_{j=0}^{u-1}3^{u-1-j}2^{\lfloor nj/u\rfloor},
\qquad v=\frac{u}{\gcd(n,u)},\qquad t=\frac{2^{n+1}}{3^u}>2.
\tag{OSI-C5.1}
```

Then

```math
\frac{C_{n,u}}{u3^u}
\le\frac{2^{1/v}(t-1)}{6\log t}.
\tag{OSI-C5.2}
```

If in addition $2^n<3^{u+1}$ and $v\ge17$, then

```math
\frac{C_{n,u}}{u3^u}\le\frac12.
\tag{OSI-C5.3}
```

The hypotheses $n>1000$ and $3^u<2^n<3^{u+1}$ imply $v\ge17$,
so OSI-C5.3 includes the half-bound in HH1997 Remark 1, p. 234.

**Proof.** Put $d=\gcd(n,u)$, $B=2^{1/u}$, $y=2^{n/u}/3>1$ and $z=By$.
Since $\lfloor nj/u\rfloor=(nj-r_j)/u$,
$C_{n,u}=3^{u-1}\sum_{j<u}B^{-r_j}y^j$.
Applying OSI-C4.2 and summing a geometric series gives

```math
\frac{C_{n,u}}{u3^u}
\le\frac{B^d}{6u}\sum_{j=0}^{u-1}z^j
=\frac{2^{1/v}(t-1)}{6u(z-1)}
\le\frac{2^{1/v}(t-1)}{6\log t},\qquad z^u=t,
\tag{OSI-C5.4}
```

where the last step uses $\log z\le z-1$. For the half-bound, put
$q=5209/5000=1.0418$. Exact arithmetic gives $q^{17}>2$.
Thus $v\ge17$ implies $2^{1/v}<q$. On $[2,6]$, concavity of
$3\log t-q(t-1)$ reduces its nonnegativity to the endpoints.
Indeed $\log2>69/100$, from the first two terms $56/81$ of
$2\sum_{i\ge0}1/((2i+1)3^{2i+1})$; and $3^{12}>2^{19}$ implies
$3\log6>(31/4)\log2>2139/400>5q$. The endpoint at $2$ is immediate.
Since $2<t<6$, substitution in OSI-C5.2 proves OSI-C5.3.

It remains to justify the large-$n$ sufficient condition. For each
$1\le a\le16$, the least $b$ with $3^a<2^b$ is, in order,

```math
(2,4,5,7,8,10,12,13,15,16,18,20,21,23,24,26).
\tag{OSI-C5.5}
```

Direct integer comparison in these sixteen cases gives
$256\,3^a\le243\,2^b$; larger $b$ only strengthen it.
If $v\le16$, write $d=\gcd(n,u)$ and $b=n/d$. Then
$2^b/3^v\ge256/243$, so
$3>2^n/3^u\ge(256/243)^d$.
The exact inequality $256^{22}>3\cdot243^{22}$ forces $d\le21$,
hence $u=dv\le336$. But
$2^n<3^{u+1}\le3^{337}<2^{1001}$, also an exact integer comparison,
contradicts $n>1000$.

**Discussion.** To identify $C_{n,u}$ with HH's extremal numerator, use
the binary word whose prefix counts are $\lceil ju/n\rceil$. Its ones
sit at positions $\lfloor ni/u\rfloor$. Every word of these counts has
a rotation whose prefix counts are at least these values: cut where the
centered cumulative count is minimal. Earlier odd positions decrease the
corresponding terms in OSI-C.C, so that rotation's numerator is at most
$C_{n,u}$. Every rotation of the displayed mechanical word has prefix
counts at most $\lceil ju/n\rceil$, so its numerator is at least
$C_{n,u}$. This proves HH Lemma 5's max-min identity, including ties and
noncoprime rows. For a positive rational fixed cycle its minimum is
therefore at most $C_{n,u}/D$. The half-bound concerns the maximal odd
count $u=\max\{j:3^j<2^n\}$, or the explicit hypotheses above; it is
not asserted for every supercritical pair. The constants are classical,
and this source-derived proof supplies no integer exclusion or new record.

## Open boundary and source map

| Result | Source and verification route |
|---|---|
| OSI-C1–C2 | Merle `ContentSeparation.lean`, T1/T2 and separation lemmas; HH1997 equations (2), (4). The chronological $D+\rho$ bridge and gcd equality are proved here. |
| OSI-C3 | Merle–Macindoe ledger L-A11's homogeneous control; irrational-rotation equidistribution. The open native-prefix limit is derived explicitly from the standard affine cylinder identity. |
| OSI-C4 | Merle `HH1997c_Demi_Preuves.lean`, `tau_inj`, `suffix_dom`; HH Lemma 3 in suffix form. |
| OSI-C5 | Same source, `M_closed`, `half_core`, `nprime_ge`; HH Lemma 5 and Remark 1. Its finite arithmetic is displayed and independently checked. |

Brox's finiteness theorem is already available in
[NDC-R10](../../negative-determinant-cycles/results/negative-determinant-cycles-results.md#ndc-r10-descent-compressed-exact-closure).
This intake does not adopt Merle's separate $2^{1500}$ formal bound or
the entire `logs23`/Simons–de Weger dependency chain. No unrestricted cycle exclusion,
all-length inverse minimum, global rank bound, or staged-ranking barrier
follows from OSI-C1–C5.
