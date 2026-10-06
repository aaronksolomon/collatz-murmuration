# Universal legal-preimage structure

Date: 2026-09-13. Status: proved symbolic results; conditional exclusion
transfer and scoped method limits, not row exclusion. This file follows the
[results-file standard](../../../../results-file-standard.md), including stable
labels, explicit status/scope, derivations and reusable named subresults.
[Work ledger](../work/DX-work-01.md); imports
[DX-R8–R10](DX-factor-results.md). The record-row specialization below
reformulates [CCA-R9](../../catalan-cofactor-avoidance/results/catalan-cofactor-avoidance-results.md#cca-r9-strict-record-height-lift-and-least-state-root),
rather than claiming a new minimum-root theorem.

## Common Result Context

```math
\begin{gathered}
T(x)=\begin{cases}x/2,&2\mid x,\\(3x+1)/2,&2\nmid x,\end{cases}
\quad x\in\mathbb Z_{>0},\quad
q_j(x)=\sum_{i=0}^{j-1}(T^i(x)\bmod2),\\
\lambda_3=\log_2 3,\quad n,u\in\mathbb Z_{>0},\quad
\tfrac12<\alpha:=u/n<1/\lambda_3\quad(D=2^n-3^u>0),\\
\operatorname{ZeroRoot}(n,u)=\{x\in\mathbb Z_{>0}:T^n(x)=x,\ q_n(x)=u,
\ nq_j(x)\ge uj\ (0\le j\le n)\},\\
F_{n,u}(x)=\inf\{j\ge1:nq_j(x)<uj\},\quad\inf\varnothing=\infty,\\
\mathscr X_{B,h}(n,u)=\{x\in\mathbb Z:0<x\le B,\ x\equiv3\pmod4,
\ F_{n,u}(x)>h\},\quad B,h\in\mathbb Z_{\ge1}.
\tag{DX-P.C1}
\end{gathered}
```
The lower barrier is defined for all depths, without a finite-weight cap.
A canonical periodic zero satisfies it at all depths by repeating its row,
so $F_{n,u}(x)<\infty$ excludes that root. An ancestral representative is not
asserted periodic. For a binary word $P$ of length $a$ and weight $q$, use
```math
T_P(y)=\frac{3^qy+\rho(P)}{2^a},\quad
\rho(P)=\sum_{i=0}^{q-1}2^{j_i}3^{q-1-i},\quad
r_P=\operatorname{ent}(P),\ e_P=\operatorname{end}(P),
\quad0\le e_P<3^q,
\tag{DX-P.C2}
```
where $j_i$ are its zero-based one-positions, $r_P\in\{0,\ldots,2^a-1\}$
is the unique least residue whose first $a$ parity bits are $P$, and
$e_P=T_P(r_P)$. The endpoint range is DX-R8.1.

## DX-R11 — Universal ancestry cylinders

**Status: proved.** Define the result-local word family
```math
\mathscr U_h=\{P:1\le |P|\le h,\ \forall b\in\{1,\ldots,|P|\},
\ 3^{|P[0:b]|_1}>2^b\},\qquad
\mathscr U=\bigcup_{h\ge1}\mathscr U_h.
\tag{DX-R11.1}
```
For $P\in\mathscr U$, with length $a$ and weight $q$,
```math
\begin{gathered}
0<r_P<e_P<3^q,\quad3\nmid e_P,\\
\operatorname{Dom}(P)=\{x\in\mathbb Z_{>0}:x\equiv e_P\pmod{3^q}\},\\
x\in\operatorname{Dom}(P)\Longrightarrow
\operatorname{Anc}_P(x):=
r_P+2^a\frac{x-e_P}{3^q}
=\frac{2^a x-\rho(P)}{3^q}\in\{1,\ldots,x-1\},\\
T^a(\operatorname{Anc}_P(x))=x,\qquad
x\equiv3\pmod4\Longrightarrow\operatorname{Anc}_P(x)\equiv3\pmod4.
\tag{DX-R11.2}
\end{gathered}
```

**Derivation.** The word begins $1$, and begins $11$ if $a\ge2$.
Its multiplier exceeds one and $\rho(P)>0$, so $e_P>r_P>0$.
The last odd step produces residue two modulo three; subsequent even steps
preserve nondivisibility by three. Since $0<e_P<3^q$, any positive member
of the target residue class is $e_P+3^qk$ with $k\ge0$; its ancestor is
$r_P+2^ak>0$. The multiplier inequality makes that ancestor strictly smaller.
The entrance is $3\bmod4$ for $a\ge2$. For $P=1$, the inverse is
$(2x-1)/3$, also $3\bmod4$ when the target is $3\bmod4$.

**Status: proved (maximal common lower-barrier language).** A finite nonempty
word belongs to $\mathscr U$ exactly when every one of its prefixes satisfies
the lower barrier for every integer row in DX-P.C1. For a fixed row and cutoff,
```math
\alpha>\max_{1\le b\le h}\frac{\lfloor b/\lambda_3\rfloor}{b}
\Longrightarrow
\mathscr U_h=\{P:1\le|P|\le h,\ \forall b\le|P|,
\ n|P[0:b]|_1\ge ub\}.
\tag{DX-R11.3}
```

**Derivation.** For all positive-$D$ rows, $\alpha<1/\lambda_3$.
Conversely, if $q/b<1/\lambda_3$, a rational row slope between
$\max(1/2,q/b)$ and $1/\lambda_3$ violates that prefix. Equality with
$1/\lambda_3$ is impossible for positive integer $b,q$, since $2^b\ne3^q$.
For the finite-cutoff statement, the displayed hypothesis makes
$\lceil\alpha b\rceil=\lceil b/\lambda_3\rceil$ at every tested depth.

**Discussion.** A particular row may admit additional lower-barrier ancestry
words. The universal intersection does not exhaust those row-specific routes.

**Bound Result.** **Status: proved (binary-prefix reformulation of CCA-R9.1
at upper-error records).** If
```math
n=\lceil\lambda_3u\rceil,\qquad
0<n-\lambda_3u<\lceil\lambda_3v\rceil-\lambda_3v
\quad(1\le v<u),
\tag{DX-R11.4}
```
then the two languages in DX-R11.3 coincide for every $h<n$ and first differ
at depth $n$.

**Derivation.** For $1\le b<n$, put $v=\lfloor b/\lambda_3\rfloor<u$.
If $v>0$, the record hypothesis gives
$b-\lambda_3v>n-\lambda_3u>0$. Hence
$nv-ub=v(n-\lambda_3u)-u(b-\lambda_3v)<0$; the same conclusion is immediate
when $v=0$. Thus $v/b<u/n$ and DX-R11.3 applies through $n-1$.
At depth $n$, $\lceil\alpha n\rceil=u$ whereas
$\lceil n/\lambda_3\rceil=u+1$. A weight-$u$ length-$n$ word with legal
lower-barrier prefixes exists by rotation at a cumulative minimum, so the
languages genuinely differ there.

**Bound Result.** **Status: proved (CCA-R9.4 minimum-root consequence,
restated at all physical phases; record rows only).** Under DX-R11.4,
```math
x\in\operatorname{ZeroRoot}(n,u)
\Longrightarrow\forall j\in\{1,\ldots,n-1\},\quad T^j(x)>x.
\tag{DX-R11.5}
```

**Derivation.** Each proper canonical prefix has multiplier
$3^{q_j}/2^j>1$ and a positive affine translation. Applied to $x>0$ this
gives strict growth above the canonical root at every proper phase.

**Discussion.** Generic canonical roots are not asserted orbit minima.
The record hypothesis supplies this extra conclusion. In this domain,
observing $T^j(x)<x$ at $j<n$ already entails a lower-barrier failure by $j$;
numeric descent is not stronger than that prefix test.

## DX-R12 — Ancestral primitive core and certificate transfer

**Status: proved.** Let $\mathscr A\subseteq\mathscr U$ be any library and
put $\mathscr X=\mathscr X_{B,h}(n,u)$. Then
```math
x\in\mathscr X\cap\operatorname{Dom}(P),\quad P\in\mathscr A
\Longrightarrow\operatorname{Anc}_P(x)\in\mathscr X,
\quad\operatorname{Anc}_P(x)<x.
\tag{DX-R12.1}
```
Define its primitive core
```math
\operatorname{Core}_{\mathscr A}(\mathscr X)=
\mathscr X\setminus\bigcup_{P\in\mathscr A}\operatorname{Dom}(P).
\tag{DX-R12.2}
```
Every maximal sequence of available ancestor reductions terminates in this core.
**Bound Result.** Let $\operatorname{Gen}_{\mathscr A}(\mathscr X)$ be the
minimum size of $S\subseteq\mathscr X$ such that every $x\in\mathscr X$
has an ancestry-reduction path to some $s\in S$ (a path of length zero is
allowed). Equivalently, reversing those paths generates **all** of
$\mathscr X$ from $S$. Then
```math
\operatorname{Gen}_{\mathscr A}(\mathscr X)
=\#\operatorname{Core}_{\mathscr A}(\mathscr X).
\tag{DX-R12.2a}
```

**Bound Result.** For one reduction $y=\operatorname{Anc}_P(x)$ of length $a$,
```math
F_{n,u}(y)\ge a+F_{n,u}(x).
\tag{DX-R12.3}
```
Thus finite actual failure certificates for every core representative reject
all roots in $\mathscr X$, and consequently all zero roots in that set.

**Derivation.** Every prefix of $P$ has positive lower-barrier slack. Before
the arrival at $x$ this proves legality. Afterwards, the source slack equals
the target's prefix slack plus $n|P|_1-ua>0$. Hence $x$ surviving $h$ steps
forces $y$ to survive $h$ steps, whether $a\ge h$ or $a<h$; no source failure
can precede depth $a+F_{n,u}(x)$. Strict decrease of positive integers forces
termination. Every core vertex must itself be supplied as a source because
it has no available smaller ancestor. Conversely any choice of available
edges generates the whole finite set from the core, proving optimality for
the stated graph. Concatenate the transfer inequalities along each chain.

**Discussion.** This does not minimize certificates for only the subset
$3\nmid x$, nor for another map library. Ancestral representatives may be
divisible by three. Fewer representatives can have longer failure trajectories;
nonperiodicity alone is not the failure certificate used here.

**Bound Result.** **Status: proved (target-only cover reduction).** For
$\mathscr Z\subseteq\mathscr X$, let
$\operatorname{Gen}_{\mathscr A}(\mathscr Z;\mathscr X)$ be the minimum number of sources in $\mathscr X$
reached by ancestry-reduction paths from every target in $\mathscr Z$.
Write $\mathscr C=\operatorname{Core}_{\mathscr A}(\mathscr X)$ and
```math
\Gamma_{\mathscr A}(x)=\{c\in\mathscr C:x\longrightarrow_{\mathscr A}^{*}c\}.
```
Here $\longrightarrow_{\mathscr A}^{*}$ allows finitely many reductions,
including zero. Then
```math
\begin{gathered}
\operatorname{Gen}_{\mathscr A}(\mathscr Z;\mathscr X)
=\min\{|S|:S\subseteq\mathscr C,\ \forall x\in\mathscr Z,
\ S\cap\Gamma_{\mathscr A}(x)\ne\varnothing\},\\
|\mathscr Z\cap\mathscr C|
\le\operatorname{Gen}_{\mathscr A}(\mathscr Z;\mathscr X)
\le\min(|\mathscr Z|,|\mathscr C|).
\tag{DX-R12.4}
\end{gathered}
```
Any explicitly chosen ancestry forest provides a further upper bound by
the number of its distinct core representatives for $\mathscr Z$.

**Derivation.** Replace each source $y$ by any core ancestor of $y$.
Concatenating paths preserves every target it covered, without increasing
source count. Thus sources can be restricted to $\mathscr C$, giving the
displayed finite hitting-set problem. Every target already in $\mathscr C$
has only itself in $\Gamma_{\mathscr A}(x)$ and must be supplied separately.
Choosing one core ancestor per target proves the upper bounds.

**Discussion.** Removing nested target cylinders preserves their union and
the whole-population core, but does not by itself preserve every ancestry
path or target-only optimum. A one-map-per-class forest and the full word
library therefore have distinct target-cover obligations.

## DX-R13 — All-depth ternary measure bound

Let $\mu$ be normalized Haar measure on $\mathbb Z_3$, so a residue class
modulo $3^q$ has measure $3^{-q}$. Define the result-local objects
```math
\begin{gathered}
\mathscr V_h=\bigcup_{P\in\mathscr U_h}(e_P+3^{|P|_1}\mathbb Z_3),\qquad
\mathscr V_\infty=\bigcup_{h\ge1}\mathscr V_h,\qquad\mu_h=\mu(\mathscr V_h),\\
a_b=\#\{R\in\{0,1\}^b:
3^{|R[0:j]|_1}\le2^j\ (0\le j<b),\quad3^{|R|_1}>2^b\},\\
s_b=\lceil b/\lambda_3\rceil,\qquad
\kappa=31/32.
\tag{DX-R13.1}
\end{gathered}
```

**Bound Result.** **Status: proved.** Distinct ternary cylinders are disjoint
or nested. If $\mathscr A_h$ retains one word for every class in a
non-nested representation of $\mathscr V_h$, then
```math
\begin{gathered}
\mu_h=\sum_{P\in\mathscr A_h}3^{-|P|_1},\qquad
\mathscr V_\infty\subseteq\mathbb Z_3^\times,\\
\forall H\ge h\ge1,\qquad
\mu_h\le\mu(\mathscr V_\infty)
\le\mu_h+\sum_{b=h+1}^{H}a_b3^{-s_b}+32\kappa^{H+1}.
\tag{DX-R13.2}
\end{gathered}
```
In particular, an upper bound $U<2/3$ in DX-R13.2 implies
```math
\mu(\mathbb Z_3^\times\setminus\mathscr V_\infty\mid\mathbb Z_3^\times)
\ge1-\tfrac32U>0.
\tag{DX-R13.3}
```

**Derivation.** Reverse an upward word and stop at the first prefix with
$3^q>2^b$. Reversing this stopped prefix gives an upward suffix of the
original word: its forward prefix multiplier is the stopped multiplier
divided by an earlier reverse multiplier, which is at most one. Its target
cylinder contains the original cylinder. Thus all image classes are covered
by first-crossing reversed words. First crossing at depth $b$ has weight
$s_b$. A union bound gives the sum in DX-R13.2.

For any length-$b$ binary word of weight $q$ with $3^q>2^b$,
$3^{-q}\le3^{-q}(3^q/2^b)^{3/2}$. Summing the latter expression over
all binary words gives
```math
a_b3^{-s_b}\le
\left(\frac{1+\sqrt3}{2\sqrt2}\right)^b<\kappa^b,
\qquad
\sum_{b>H}a_b3^{-s_b}\le32\kappa^{H+1}.
\tag{DX-R13.4}
```
Indeed the squared algebraic factor is $(2+\sqrt3)/4<15/16<(31/32)^2$.
Countable subadditivity, the exact finite union and DX-R11's unit condition
complete the proof.

**Discussion.** This is Haar measure of an all-depth ancestry language.
It does not alone give natural density for its positive-integer trace or
density conditional on forward lower-barrier survival. No row-zero exclusion
or unrestricted analytic-method limit follows from that measure bound.

## DX-R14 — Exponentially many backward-primitive barrier survivors

**Status: proved.** If $x>0$ and $3\mid x$, no smaller positive integer has
$x$ on its forward orbit. Such $x$ is primitive for every ancestry library,
even without a prefix-legality restriction.

**Derivation.** A path containing an odd step is nonzero modulo three after
its last odd step, and remains so through subsequent even steps. A path to
$3\mid x$ can therefore contain only even steps; its entrance is $2^a x>x$.

**Bound Result.** **Status: proved.** For $b\ge4$, put $q=\lceil\alpha b\rceil$
and assume $q\le b-2$. Then
```math
\#\bigl(\mathscr X_{2^b-1,b}(n,u)\cap3\mathbb Z\bigr)
\ge\frac1{b-2}\binom{b-2}{q}.
\tag{DX-R14.1}
```
Uniformly for $\alpha$ in a fixed compact subinterval of $(1/2,1)$,
with the row domain retained,
```math
\log_2\#\bigl(\mathscr X_{2^b-1,b}(n,u)\cap3\mathbb Z\bigr)
=b\operatorname{Ent}(\alpha)+O(\log b),
\quad
\operatorname{Ent}(s)=-s\log_2s-(1-s)\log_2(1-s).
\tag{DX-R14.2}
```

**Derivation.** Put $k=b-2$. Among the weight-$q$ length-$k$ words, at least
$\binom{k}{q}/k$ have every prefix above slope $q/k\ge\alpha$: rotate at
a minimum of the cumulative walk, and each rotation orbit has at most $k$
words. For each such word with entrance $r$, choose the unique
$t\in\{0,1,2\}$ for which $x=r+2^kt$ is divisible by three. The root is
positive, below $3\cdot2^k<2^b$, and keeps that legal length-$k$ prefix.
Even two further zero bits leave weight $q\ge\alpha b$, so the actual next
two bits cannot violate the barrier. Distinct prefixes give distinct roots;
their first two bits force $x\equiv3\pmod4$. This proves DX-R14.1.
The binomial entropy estimate gives its lower exponential rate because
$q/k=\alpha+O(1/b)$. The matching upper rate follows from the weight tail
$\sum_{j\ge\alpha b}\binom bj\le2^{b\operatorname{Ent}(\alpha)}$.

**Discussion.** This prohibits subexponential representative compression of
the **whole** dyadic lower-barrier survivor population by smaller-ancestor
transfer alone. The displayed primitive roots are themselves noncyclic
because they are divisible by three. The statement therefore does not give
the same lower bound for a zero-target-only cover; controlling which primitive
ancestors are needed by those targets is a separate question.

## DX-R15 — Finite source exhaustion and the integer residual

Define the result-local stopping time and ancestry graph by
```math
\begin{gathered}
\operatorname{Stop}_{\uparrow}(y)
=\inf\{j\ge1:3^{q_j(y)}\le2^j\},\qquad \inf\varnothing=\infty,\\
\mathscr X=\mathscr X_{B,h}(n,u),\qquad
\operatorname{Edge}_{\mathscr U}(\mathscr X)
=\{(y,x)\in\mathscr X^2:\exists P\in\mathscr U,\ y=\operatorname{Anc}_P(x)\}.
\tag{DX-R15.1}
\end{gathered}
```

**Bound Result.** **Status: proved conditional on the displayed finite
source-stopping hypothesis.** If $\mathscr X\ne\varnothing$ and
$K:=\max_{y\in\mathscr X}(\operatorname{Stop}_{\uparrow}(y)-1)<\infty$, then
```math
\begin{gathered}
\operatorname{Edge}_{\mathscr U}(\mathscr X)
=\{(y,T^a(y)):y\in\mathscr X,\ 1\le a<\operatorname{Stop}_{\uparrow}(y),
\ T^a(y)\in\mathscr X\},\\
\mathscr X\cap\mathscr V_\infty=\mathscr X\cap\mathscr V_K.
\tag{DX-R15.2}
\end{gathered}
```

**Derivation.** DX-R12.1 places every smaller universal ancestor of a target
in the same finite source bank. Its actual parity prefix is universal exactly
at lengths preceding its first stopping time. Conversely every recorded
visit before that time is a universal word and hence an ancestry edge.
No word beginning at that source can become universal after the first
prefix failure. Intermediate states need not remain below $B$.

**Status: proved.** For $h'\ge h$,
```math
\operatorname{Core}_{\mathscr U}(\mathscr X_{B,h'})
=\mathscr X_{B,h'}\cap\operatorname{Core}_{\mathscr U}(\mathscr X_{B,h}).
\tag{DX-R15.3}
```

**Derivation.** Any universal ancestor of a surviving target also survives
$h'$ by DX-R12.1. Thus increasing the survival depth removes neither an
available ancestry witness for a retained target nor the absence of one.

**Bound Result.** **Status: proved under the finite-stopping hypothesis of
DX-R15.2.** For integer $L\ge1$,
```math
\begin{aligned}
\#\bigl(\mathscr X\cap(\mathscr V_\infty\setminus\mathscr V_L)\bigr)
&\le\sum_{y\in\mathscr X}\#\{x\in\mathscr X:
L<a_{\min}(y,x)<\operatorname{Stop}_{\uparrow}(y)\}\\
&\le\sum_{y\in\mathscr X}\sum_{a=L+1}^{\operatorname{Stop}_{\uparrow}(y)-1}
\mathbf1_{\{T^a(y)\in\mathscr X\}}\\
&\le\sum_{y\in\mathscr X}
(\operatorname{Stop}_{\uparrow}(y)-L-1)_+,
\end{aligned}
\tag{DX-R15.4}
```
where $a_{\min}(y,x)$ is the first positive visit to $x$ before that source's
universal stopping time, and is $\infty$ if there is no such visit.

**Derivation.** A target outside the short image union has no visit from any
source at a universal length at most $L$. Choose one later visit, then bound
distinct targets by source/target pairs, pairs by visits, and visits by steps.

**Discussion.** This is a finite integer certificate connector, not a
uniform stopping-time bound or an efficient source-bank construction.
The return-to-window indicator is essential to the middle bound. Neither
an uncontrolled stopping-time tail nor a Haar bound alone supplies a uniform
integer-trace estimate. A source without a certified cutoff prevents absence
claims for potentially reachable larger targets.

## DX-R16 — Dense coverage and no primitive congruence cylinder

**Bound Result.** **Status: proved.** For result-local integers $k\ge1$ and
$v$ with $3\nmid v$, put
```math
m_k:=\min\{m\in\mathbb Z_{\ge0}:3^{k+m}>2^{4k-2+m}\}\le5k.
\tag{DX-R16.0}
```
There exist $P\in\mathscr U$ and a ternary cylinder $C$ such that
```math
\begin{gathered}
|P|\le4k-2+m_k\le9k-2,\qquad
C=c+3^\ell\mathbb Z_3,\quad k\le\ell\le k+m_k\le6k,\\
C\subseteq(v+3^k\mathbb Z_3)\cap
(e_P+3^{|P|_1}\mathbb Z_3).
\tag{DX-R16.1}
\end{gathered}
```
Consequently, in the unit subspace $\mathbb Z_3^\times$,
```math
\mathscr V_\infty\text{ is open and dense},\qquad
\mathscr R_\infty:=\mathbb Z_3^\times\setminus\mathscr V_\infty
\text{ is closed with empty interior}.
\tag{DX-R16.2}
```

**Derivation.** Work backwards from the prescribed unit address. An odd
predecessor reached after $a-1$ inverse even steps is
$y=(2^a x-1)/3$. Choose $a=1$ when $x\equiv2\pmod3$, and $a=2$ when
$x\equiv1\pmod3$. If another prescribed ternary digit remains and this
predecessor is $0\pmod3$, replace $a$ by $a+2$: its value becomes $4y+1$,
which is a unit. This consumes one prescribed digit per odd inverse step,
with at most four physical steps per digit and at most two on the last.

Stop if the reverse multiplier $3^q/2^j$, with $j$ the total reverse length,
first exceeds one. If this occurs
before all $k$ prescribed digits are consumed, the entire original cylinder
already satisfies that shorter image congruence. Otherwise the first $k$
odd inverse steps have total length at most $4k-2$ and leave a free ternary
coordinate. Appending $m$ odd inverse steps restricts that coordinate to a
nonempty cylinder and multiplies the reverse multiplier by $(3/2)^m$.
First crossing therefore occurs by $m=m_k$. The bound $m_k\le5k$ follows
from $3^{6k}>2^{9k-2}$.

Reverse the stopped word. Every forward prefix multiplier is the stopped
reverse multiplier divided by a previous reverse multiplier at most one;
thus the resulting word lies in $\mathscr U$. Its target congruence refines
the original address, or contains it in the early-crossing case. Their
intersection gives $C$ with the stated precision. Every unit cylinder
therefore meets the open union, proving density and the residual statement.

**Bound Result.** **Status: proved (mixed finite-address extension).** Let
$W$ be any lower-barrier-legal binary word of length $h\ge2$, and let
$r_W=\operatorname{ent}(W)$. For every unit address $v\bmod3^k$, there exist
positive integers $y<x$ and $P\in\mathscr U$ with
```math
\begin{gathered}
x\equiv r_W\pmod{2^h},\qquad x\equiv v\pmod{3^k},\qquad
y=\operatorname{Anc}_P(x),\\
x\le2^h3^{k+m_k}\le2^h3^{6k},\qquad
F_{n,u}(x)>h,\quad F_{n,u}(y)>h.
\tag{DX-R16.3}
\end{gathered}
```

**Derivation.** Apply CRT to the binary cylinder and the covered ternary
subcylinder from DX-R16.1. A positive representative exists no larger than
$2^h3^\ell$ and has the stated legal prefix. DX-R11.2 supplies its smaller
positive ancestor; DX-R12.1 transfers prefix survival.

**Discussion.** No nonempty fixed ternary unit cylinder, nor a compatible
fixed binary/ternary cylinder with a legal binary prefix, consists entirely
of universal-ancestry-primitive positive integers without an upper window.
The witnesses may lie outside a pinned finite window. Empty interior does
not imply zero Haar measure: it is compatible with DX-R13's positive-measure
residual when its upper bound is below $2/3$. No integer-density, zero-fiber,
or unrestricted analytic-description impossibility follows.
