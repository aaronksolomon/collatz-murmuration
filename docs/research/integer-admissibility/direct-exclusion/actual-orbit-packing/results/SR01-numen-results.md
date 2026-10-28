# SR01 numen translation and application boundary

Date: 2026-10-28. Status: canonical theoretical results, **SRNU-R1–R4**.
The numen is attributed to Maxwell C. Siegel; the measure and inverse-address
constructions below are the SR01 team's independently reviewed domain tests.
No external-novelty claim is made.

## Common Result Context

Write $\mathbb Z_p$ for the $p$-adic integers, $\mathbb C_3$ for the
completion of an algebraic closure of $\mathbb Q_3$, and
$\mathbb N_0=\{0,1,\ldots\}$. For a binary address $z\in\mathbb Z_2$
whose one positions are $b_1<b_2<\cdots$, define Siegel's numen

```math
\chi(z)=\sum_{k\ge1}\frac{3^{k-1}}{2^{b_k+1}}\in\mathbb Z_3.
\tag{SRNU-C}
```

Finite addresses give finite sums. Infinite sums converge in $\mathbb Z_3$.
Chronological forward words use $T_0(x)=x/2,T_1(x)=(3x+1)/2$ and
$2^nF_w(x)=3^ux+\rho(w)$, with $u$ the weight.
No row, positivity, integrality or forward-return condition on a general
address is implicit.

**Sources and imports.** Siegel, *The Collatz Conjecture & Non-Archimedean
Spectral Theory*, Part I, arXiv:2007.15936v3, Definitions 9/14,
Proposition 12, Theorem 2 and Example 4
([versioned text](https://arxiv.org/html/2007.15936v3)); journal record,
*p-Adic Numbers, Ultrametric Analysis and Applications* 16 (2024), 143–199,
[DOI](https://doi.org/10.1134/S2070046624020055).
Part II, arXiv:2208.11082v2, Definition 14 and Theorems 2/3 (15/16),
provides the continuous-function/measure framework
([versioned text](https://arxiv.org/html/2208.11082v2)); journal record,
17 (2025), 187–232, [DOI](https://doi.org/10.1134/S2070046625020062).
The proofs here do not import either difficult Tauberian converse.
See the [source register](../references/sources.md#sr-s1--siegels-numen-and-spectral-framework)
for version limits; journal theorem text has not been verified.

<a id="srnu-r1"></a>
## SRNU-R1 — Reversed, fixed-width periodic dictionary

**Status: Proved (attributed affine translation).** For a word of length
$n$ and weight $u>0$, set

```math
J(w)=\sum_{r=0}^{n-1}w_r2^{n-1-r},\quad
Z_w=\frac{J(w)}{1-2^n},\qquad
\chi(J(w))=\frac{\rho(w)}{2^n},\quad
\chi(Z_w)=\frac{\rho(w)}{2^n-3^u}.
\tag{SRNU-R1}
```

**Proof.** Reversing the chronological digits places the outermost affine
map first in the low-digit address convention. Expanding the finite sum
then gives exactly $2^{-n}\rho(w)$. Repeated length-$n$ blocks contribute
successive factors $3^u/2^n$, which tend to zero 3-adically. Summing the
geometric series proves the second identity.

**Discussion.** The width $n$ is retained even if $J$ has leading zero digits.
For $w=10$, $J=2,n=2,Z=-2/3$ gives $\chi(Z)=1$.
For $w=01$, $J=1,n=2,Z=-1/3$ gives 2; incorrectly shortening to width 1
gives $\chi(-1)=-1$. For positive determinant, ordinary integer values at
these periodic addresses are exactly $D\mid\rho(w)$, the existing affine
criterion. A wrong branch from an integer creates an uncancellable dyadic
denominator, so an integral fixed point follows its native word.
This is no additional exclusion condition.

<a id="srnu-r2"></a>
## SRNU-R2 — Exact continuity locus

**Status: Proved.** For $0\le a<2^N$ let $s_N(a)$ count its one digits.
Then

```math
\chi(a+2^Nz)=\chi(a)+3^{s_N(a)}2^{-N}\chi(z),
\qquad\operatorname{Cont}(\chi)=\mathbb Z_2\setminus\mathbb N_0.
\tag{SRNU-R2}
```

**Proof.** Split the defining sum at digit $N$. The tail contributes the
stated factor and always has 3-adic norm at most $3^{-s_N(a)}$.
At an infinite address its prefix one count tends to infinity, proving
continuity. At a fixed finite address with $s$ ones and $N$ beyond its length,
$\chi(a+2^N)-\chi(a)=3^s/2^{N+1}$ has constant nonzero norm $3^{-s}$,
although $a+2^N\to a$ 2-adically. These exhaust all addresses.
Thus $\chi-m$ is not in $C(\mathbb Z_2,\mathbb C_3)$ for any constant $m$;
the continuous-function version of the cited framework does not directly
apply. Removing $\mathbb N_0$ does not retain its compact-group domain.

<a id="srnu-r3"></a>
## SRNU-R3 — Bounded measure with the prescribed derivative

**Status: Proved.** Let $B_{N,a}=a+2^N\mathbb Z_2$ and define

```math
f_N(a)=\chi(a)-\frac{N3^{s_N(a)}}{2^{N+2}},\qquad
\mu(B_{N,a})=2^{-N}f_N(a).
\tag{SRNU-R3a}
```

These cylinder values define a bounded linear functional on
$C(\mathbb Z_2,\mathbb C_3)$ of norm at most 1. Its pointwise cylinder
 derivative exists precisely on $\mathbb Z_2\setminus\mathbb N_0$, where

```math
\lim_{N\to\infty}2^N\mu(z+2^N\mathbb Z_2)=\chi(z).
\tag{SRNU-R3b}
```

**Proof.** The child one counts are $s,s+1$, and
$\chi(a+2^N)=\chi(a)+3^s/2^{N+1}$. Hence

```math
\frac{f_{N+1}(a)+f_{N+1}(a+2^N)}2
=\chi(a)+\frac{3^s}{2^{N+2}}
 -\frac{(N+1)(1+3)3^s}{2^{N+4}}=f_N(a).
\tag{SRNU-R3c}
```

Thus the cylinder masses are compatible. Their norms are at most 1, since
$|2|_3=1$, $|N|_3\le1$ and $|\chi(a)|_3\le1$.
Integration of a locally constant function is therefore independent of
partition and bounded by its supremum norm, by the ultrametric inequality.
Locally constant functions are uniformly dense, so completeness extends
this functional uniquely to continuous functions.
For an infinite address the one count tends to infinity: the correction
vanishes and the finite numen sums tend to $\chi(z)$.
For a finite address $a$, with eventually constant one count $s$,

```math
f_{N+1}(a)-f_N(a)=\frac{3^s(N-1)}{2^{N+3}}.
\tag{SRNU-R3d}
```

Infinitely many $N$ have $N\not\equiv1\pmod3$, so the differences do not
tend to zero. This proves the exact derivative domain. The functional is
not a positive real probability measure or an assumed discontinuous density.
If $\lambda(B_{N,a})=2^{-N}$ is the $\mathbb C_3$-valued Haar functional,
$\mu-m\lambda$ has derivative $\chi-m$ on that same domain.

<a id="srnu-r4"></a>
## SRNU-R4 — Every positive three-unit has an irrational address

**Status: Proved.**

```math
\forall m\in\mathbb Z_{>0},\quad 3\nmid m
\ \Longrightarrow
\exists z_m\in\mathbb Z_2\setminus\mathbb Q:\quad\chi(z_m)=m.
\tag{SRNU-R4}
```

**Proof.** Set $x_0=m$. Choose $e(x)$ for residues $1,2,4,5,7,8$ modulo 9
as $2,3,2,3,4,5$, respectively, except take $e(1)=4$.
Then $2^{e(x)}x$ is 4 or 7 modulo 9, and
$x_{k+1}=(2^{e(x_k)}x_k-1)/3$ is a positive integer prime to three.
For $x_k>1$, $e\ge2$ gives $x_{k+1}>x_k$; at 1 the successor is 5.
The shortcut word from $x_{k+1}$ to $x_k$ is exactly $10^{e(x_k)-1}$.
This is a backward construction, not the forward orbit of $m$.

Put $E_0=0$, $E_r=\sum_{k<r}e(x_k)$ and
$z_m=\sum_{k\ge0}2^{E_{k+1}-1}$. Telescoping gives

```math
m=\sum_{k=0}^{r-1}\frac{3^k}{2^{E_{k+1}}}
  +\frac{3^rx_r}{2^{E_r}}.
\tag{SRNU-R4a}
```

The last term has 3-adic valuation $r$, so the sum tends to $m$ and equals
$\chi(z_m)$. Applying the same identity from index $k$ shows that the tail
address shifted by $E_k$ has numen $x_k$.
If $z_m$ were rational its binary digits would be eventually periodic;
all sufficiently shifted tails would belong to a finite set. Their numen
values would also be finite in number, contrary to strict increase of $x_k$.
Thus $z_m$ is irrational.

**Discussion.** Global nonvanishing of $\chi-m$ on all infinite addresses is
false for every positive three-unit, including every SR candidate minimum.
SRNU-R3 fixes the measure regularity issue but cannot make that nonvanishing
premise true. This does not rule out row-selective spectral constructions.
At $m=1$ the construction gives an irrational address with integer value 1,
whose forward orbit is $1\mapsto2\mapsto1$. It is a counterexample to
**Part I arXiv:2007.15936v3 Theorem 3, printed page 40**, which asserts
forward divergence for an irrational address with ordinary integer value.
Existence of a rational address with the same value does not imply uniqueness
of the address. This verdict applies only to that inspected preprint theorem;
it is not extended to uninspected journal revisions, the periodic dictionary,
or Part II's Tauberian theorems.

## Open boundary and source map

No fixed-row nonvanishing estimate, inverse certificate, or cycle exclusion
is obtained. An address with integer numen value need not be a periodic
address of a specified length and weight. The separate proposed quantitative
spectral-distance strengthening is not promoted here.

The derivations follow [TOPAZ1/10 S10.1–S10.4](../../../coordination/rounds/sr01/2026-10-26-sr01-TOPAZ1-10-work.md),
independently accepted with exact-source inspection by
[QUARTZ1/03](../../../coordination/rounds/sr01/2026-10-26-sr01-QUARTZ1-03-files/topaz10-review.md).
Final selection is [QUARTZ1/07 P09-F](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-07-rev.md).
