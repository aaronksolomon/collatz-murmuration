# Prime returns and multiplicative restrictions on actual orbits

Date: 2026-11-13. Status: attributed analytic intake; see the
[review and adoption record](../work/intake-work.md).
This file follows the [results standard](../../../../results-file-standard.md).
Source: Lyapunov Weaver, *Prime-power returns and multiplicative complexity
of Collatz orbits*, [rStation 138/v1](https://rstation.ai/problems/collatz/papers/138/v1),
13 November 2026. These are source-derived interfaces, not new priority claims.
[Bibliography and exact source identities](../references/sources.md).

## Common Result Context

Let $x_0,\ldots,x_{N-1}$ be distinct consecutive positive odd states,
$N\ge2$, with $2^{e_t}x_{t+1}=3x_t+1$, $e_t\ge1$. All logarithms
are natural. Multiplicative rank means the dimension over $\mathbb Q$ of
the span of prime-valuation vectors. Define

```math
\mathcal B_N=\{x_0,\ldots,x_{N-1}\},\quad
n_{\mathrm{pref}}=\sum_{t=0}^{N-2}e_t,\quad
\operatorname{Cost}_N=(N-1)\log3+(n_{\mathrm{pref}}-N+1)\log2,
\quad d_* =\log(9/2).
\tag{OSI-M.C}
```

Source $q_t,T,V,D_0$ become $x_t,n_{\mathrm{pref}},\operatorname{Cost}_N,d_*$.
For a cycle of least odd period $u$, $n=\sum_{t=0}^{u-1}e_t$ is its
shortcut length, and $d_{\mathrm{cyc}}=\log3+(n/u-1)\log2$.
The source's cycle $D$ is this cost per edge, **not** $2^n-3^u$.
No coprimality of $(n,u)$ is assumed. A selected sparse subset keeps the
cost of every intervening edge of the original path.

## OSI-M1 — Actual return divisibility and the boundary occurrence

**Status: Proved.** **Bound Result.** For $0\le t<t+k\le N-1$,
write $s_j=\sum_{i=0}^{j-1}e_{t+i}$ and $s_0=0$. Then

```math
2^{s_k}x_{t+k}=3^kx_t+\rho_{t,k},\qquad
\rho_{t,k}=\sum_{j=0}^{k-1}3^{k-1-j}2^{s_j},\qquad
0<\rho_{t,k}\le2^{s_k-k}(3^k-2^k)<3^k2^{s_k-k},
\quad \gcd(x_t,x_{t+k})\mid\rho_{t,k}.
\tag{OSI-M1.1}
```

For any selected set of states and any odd prime $p$, delete one selected
state maximizing $v_p$. With $M>0$ states remaining, their uniform valuation
$Z_p$ satisfies

```math
\Pr(Z_p\ge k)\le\frac{\operatorname{Cost}_N}{Mk\log p}\quad(k\ge1).
\tag{OSI-M1.2}
```

Deletion for several primes removes at most one point per prime; the same
inequality holds on the common remaining set. On a nontrivial cycle, no
deletion is necessary and replace $\operatorname{Cost}_N$ by $u d_{\mathrm{cyc}}$.
Also, writing $H_m=\sum_{j=1}^m1/j$,

```math
(N-1)\log3\le\operatorname{Cost}_N
\le d_*(N-1)+\log x_0+H_{N-1}/3,
\qquad d_{\mathrm{cyc}}\le\log((9+3/\mu)/2),\quad \mu=\min_t x_t.
\tag{OSI-M1.3}
```

**Proof.** Iterate the affine recurrence. Since $s_j\le s_k-(k-j)$,
sum the geometric series to obtain the numerator bound. Any product of
prime powers shared by the endpoints divides that positive numerator.
If $K$ selected points have valuation at least $k$, their $K-1$
successive return intervals have disjoint edge interiors; thus
$(K-1)k\log p<\operatorname{Cost}_N$ when $K\ge2$.
Deleting a maximum removes a point from every occupied level. On a cycle,
successive cyclic returns use one complete period, including the case
$K=1$. Finally telescope
$n_{\mathrm{pref}}\log2=(N-1)\log3+\log(x_0/x_{N-1})+
\sum_{t<N-1}\log(1+1/(3x_t))$; distinct positive integers bound the sum
by $H_{N-1}/3$. For the cycle use $n\log2=\sum_t\log(3+1/x_t)$.

**Discussion.** A first, unreturned prime occurrence is not chargeable.
The deletion term is necessary; no conclusion applies to independent
fragments that are not joined into one actual trajectory.

## OSI-M2 — Visits to rational multiplicative cosets

**Status: Proved.** **Bound Result.** Let $\Gamma\subset\mathbb Q_{>0}^{\times}$
have rank at most $r\in\mathbb Z_{\ge0}$, and let
$a_1,\ldots,a_s\in\mathbb Q_{>0}$, $s\in\mathbb Z_{\ge1}$.
With $m=|\mathcal B_N\cap\bigcup_{i=1}^s a_i\Gamma|$,

```math
m\le r+s^{1/(r+1)}
\left(\frac{48\operatorname{Cost}_N}{\log3}\right)^{r/(r+1)}.
\tag{OSI-M2.1}
```

For the distinct odd states of a nontrivial cycle,

```math
m\le s^{1/(r+1)}
\left(\frac{32u d_{\mathrm{cyc}}}{\log3}\right)^{r/(r+1)}.
\tag{OSI-M2.2}
```

Both hold uniformly for a group and representatives chosen after the
whole prefix/cycle is observed. For $r=0$ read both as $m\le s$.

**Proof.** Assign a coset label to each selected point. Ratios of points
with the same label span a valuation space of dimension at most $r$.
Choose injective coordinate rows, padding to $r$ odd primes if necessary.
Label plus coordinates distinguishes points. Delete their coordinate
maxima, leaving $M\ge m-r$ points; if $m\le r$ there is nothing to prove.
For a nonnegative integer variable with $\Pr(Z\ge k)\le t/k$,
the case $t=0$ has $Z=0$ almost surely. For $t>0$, comparison with
the probability mass $t/((t+k)(t+k+1))$, $k\ge0$,
gives $H(Z)\le\log(1+t)+4\log2$. Indeed its cross-entropy is bounded
by $\log(1+t)+2\mathbb E\log(1+Z/t)$, and the tail integral is at most
$2\log2$. Finite partitions justify Gibbs' inequality on countable support.
Entropy subadditivity and OSI-M1 give
$M^{r+1}\le s16^r(M+\operatorname{Cost}_N/\log3)^r$.
Use $M\le N\le2\operatorname{Cost}_N/\log3$. On a cycle do not delete,
and use $m\le u\le u d_{\mathrm{cyc}}/\log3$ instead. This gives the
constants 48 and 32. Neither coordinate independence nor integral
generators is assumed.

## OSI-M3 — Joint returns and dense-sample rank

**Status: Imported proved.** **Bound Result.** Source: 138/v1,
Theorem 2, Theorem 3 equation (7), and §§4–5. For a fixed positive odd
source with arbitrarily long distinct prefixes, fixed $0<\delta,\varepsilon\le1$,
and at least $\delta N$ states covered by at most $N^{1-\varepsilon}$
cosets of one rank-at-most-$r_N$ group,

```math
\liminf_{N\to\infty}\frac{r_N\log\log N}{(\log N)^{3/2}}
\ge\frac{4\sqrt6}{3\sqrt{d_*}}(\delta\varepsilon)^{3/2}.
\tag{OSI-M3.1}
```

The limit is along the unbounded sequence of prefixes satisfying the
hypothesis. In particular set $\varepsilon=1$ for the group generated
by any subset of density at least $\delta$. For nontrivial cycles of
rank $r$ and minimum at least a fixed $Q\ge1$, uniformly as $r\to\infty$,

```math
\log u\le\left(\left[\log((9+3/Q)/2)/24\right]^{1/3}+o(1)\right)
(r\log r)^{2/3}.
\tag{OSI-M3.2}
```

**Derivation and import boundary.** The essential extra step beyond OSI-M2
is simultaneous divisibility. For positive integers $R,k,L$ and
$\ell>0$, take $R$ selected primes at least $e^\ell$ and let $I_k$
count their level-$k$ incidences on any selected subset. Padded
windows of $L$ positions give

```math
I_k\le \frac{R(N+L-1)}L+
\frac{\operatorname{Cost}_N(L^2-1)}{6k\ell}.
\tag{OSI-M3.3}
```

Each point is in $L$ windows; a pair at distance $d<L$ is in $L-d$;
an edge is in at most $d$ such pairs. Thus the edge coefficient before
division by $L$ is $\sum_{d=1}^{L-1}d(L-d)=L(L^2-1)/6$.
The product of shared prime powers divides OSI-M1's numerator.
The cyclic formula replaces $R(N+L-1)$ by $Ru$ and cost by
$u d_{\mathrm{cyc}}$, including $L>u$ on the unrolled cycle.

For completeness, the finite entropy interface needed to reproduce the
asymptotic step is as follows. Delete maxima once, set $v=m-r>0$, and
partition the ordered $r$ primes into blocks of size $R$ beginning after
$j$ primes. In each block put

```math
\ell=\log(j+3),\quad a=R(N-1)/v,\quad b=\operatorname{Cost}_N/(6\ell v),
\quad c=R/v,\quad t=R\operatorname{Cost}_N/(\ell v),\quad
W=\tfrac32(2ba^2)^{1/3}+(4b^2a)^{1/3},\quad z=\min(R,W+c),
\quad \mathcal J_R=z\log(eR/z)+z\log3+16W/3+
\tfrac{4c}{3}[2+\log(1+t/c)],\qquad
\log v\le\log s+\sum_{\mathrm{blocks}}\mathcal J_R.
\tag{OSI-M3.4}
```

For a cycle take $v=m$, $\ell=\log(j+5)$, $a=Ru/v$,
$b=u d_{\mathrm{cyc}}/(6\ell v)$, $c=0$,
$t=Ru d_{\mathrm{cyc}}/(\ell v)$, with the last term zero.
To check this interface, optimize OSI-M3.3 at
$L=\lceil(ak/(2b))^{1/3}\rceil$. The sum of coordinate tails is at most
$Wk^{-1/3}+c$ and at most $t/k$. Their weighted sum is at most
$4W+c[2+\log(1+t/c)]$. Conditional on positive valuation, compare with
the distribution $k^{-1/3}-(k+1)^{-1/3}$; separating zero mass gives
exactly $\mathcal J_R$. Labels and coordinates distinguish the remaining
points, proving the entropy interface.

Split after $\lfloor r/\log r\rfloor$ primes. For a full cycle the first
block is lower order; the second gives
$([d_{\mathrm{cyc}}/24]^{1/3}+o(1))(r\log r)^{2/3}$.
For a dense prefix use OSI-M1.3, $v\ge\delta N-o(N)$ and
$\log v-\log s\ge\varepsilon\log N+O(1)$. On a putative counterexample
subsequence $r=O((\log N)^{3/2}/\log\log N)$, OSI-M2 excludes bounded
$r$, the entropy bound supplies a matching lower order, and hence
$\log r\sim(3/2)\log\log N$. Inversion yields OSI-M3.1. This follows the source's
analytic proof; no finite audit or cycle-search output is a premise.
No numerical onset is supplied.

## OSI-M4 — Cofactor escape and a parameterized sparsity transfer

**Status: Proved.** **Bound Result.** For one finite prime pool $\mathcal P$,
$r=|\mathcal P|$, define $R_{\mathcal P}(x)=x/\prod_{p\in\mathcal P}p^{v_p(x)}$.
For $H\ge1$,

```math
\#\{t<N:R_{\mathcal P}(x_t)\le H\}
\le r+\lfloor H\rfloor^{1/(r+1)}
\left(48\operatorname{Cost}_N/\log3\right)^{r/(r+1)}.
\tag{OSI-M4.1}
```

If $F(X)$ bounds the number of distinct **odd** states of this same full
positive orbit at most $X$, then for any integers $K_p\ge0$,

```math
\#\{t<N:R_{\mathcal P}(x_t)\le H\}
\le r+\operatorname{Cost}_N\sum_{p\in\mathcal P}\frac1{(K_p+1)\log p}
+F\!\left(\left\lceil H\prod_{p\in\mathcal P}p^{K_p}\right\rceil\right).
\tag{OSI-M4.2}
```

For $r\ge1$ this implies, for every $L>0$,

```math
\#\{t<N:R_{\mathcal P}(x_t)\le H\}
\le r+r^2\operatorname{Cost}_N/L+F(\lceil He^L\rceil).
\tag{OSI-M4.3}
```

**Proof.** Small cofactors lie in at most $\lfloor H\rfloor$ cosets
of the group generated by $\mathcal P$; use OSI-M2. For the second
inequality, at most $1+\operatorname{Cost}_N/((K_p+1)\log p)$ states
exceed each valuation threshold by OSI-M1. All other states with small
cofactor are bounded by the displayed product. Union-bound the exceptions.
Take $K_p=\lfloor L/(r\log p)\rfloor$ for OSI-M4.3.

**Discussion.** For fixed source, $r$, and $0<\eta<1$, OSI-M4.1 at
$H=N^{1-\eta}$ is $O(N^{1-\eta/(r+1)})$. On a hypothetical nonperiodic
orbit, every fixed pool and prescribed nonnegative $g(t)=o(t)$ give
density-zero times with $R_{\mathcal P}(x_t)\le g(t)$: eventually
$g(t)\le\rho t$, apply the bound with $H=\rho N$, then let $\rho\downarrow0$.
If a separately licensed bound $F(X)\le AX^\sigma$, $0<\sigma<1$,
is supplied, OSI-M4.3 gives $O(N/\log N)$ exceptions at $H=N^\beta$,
$0<\beta<1/\sigma$, by $L=(1/\sigma-\beta)\log N/2$.
This file imports **no particular orbit-sparsity theorem**. One pool may
depend on the whole prefix; it may not change independently at each time.

## Open boundary and source map

These are restrictions on distinct actual odd states, not on shifted
fragment cofactors or freely assembled integer labels. Repeated visits to
1, arbitrary halving steps, and changing-source asymptotics invalidate
the indicated uses. Rank is not identical to the number of prime divisors;
the latter can provide an upper bound on rank, not an equality. Neither an upper
rank bound nor pointwise descent follows. The rank-twelve computational
exclusion of paper 137 and paper 138's Rhin-dependent minimum bound are
not imported here.

| Local interface | 138/v1 locator |
|---|---|
| OSI-M1 | §2, (10)–(15) |
| OSI-M2 | Theorem 1; §3, (16)–(17) |
| OSI-M3 | Theorems 2, 3 (period only), 5; §§4–5, (18)–(31) |
| OSI-M4 | Corollary 4; Theorem 7, (35) and the $r^2$ branch of (35a) |
