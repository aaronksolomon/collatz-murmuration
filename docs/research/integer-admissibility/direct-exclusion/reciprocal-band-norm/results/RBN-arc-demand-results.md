# Fractional arc demands and simultaneous cofactor reuse

Date: 2026-10-03. Status: proved necessary inequalities; conditional scale consequence.
This file follows the [results standard](../../../../results-file-standard.md).
No computation or external numerical input is used.

## Common Result Context

One actual positive integer Collatz cycle in odd-step coordinates satisfies

```math
2^{e_i}X_{i+1}=3X_i+1,\quad e_i\in\mathbb Z_{\ge1},\quad X_i\in\mathbb Z_{>0}
\text{ odd},\quad X_u=X_0,\quad n=\sum_i e_i,\quad z=n-u,
\quad\Lambda=2^n/3^u>1,\quad\delta=\Lambda-1.
\tag{RBN-AD.C1}
```

The cycle may be taken at least period; none of the inequalities requires
coprimality of the row or of its determinant. All logarithms here are natural.
An arc $A$ follows between one and $u$ consecutive odd steps without traversing
any step twice. Its length is $\ell_A$, total exponent $E_A$, start $X_a$,
end $X_b$, endpoint gcd $g_A=\gcd(X_a,X_b)$, and reduced start cofactor
$a_A=X_a/g_A\ge1$. Its affine numerator is $C_A>0$:

```math
2^{E_A}X_b=3^{\ell_A}X_a+C_A.
\tag{RBN-AD.C2}
```

A finite indexed arc family may include overlaps or repetitions. Nonnegative
real weights $\omega_A$ are admissible if every odd step has load at most one:

```math
\omega_A\ge0,\qquad
\sum_{A\ni i}\omega_A\le1\quad(0\le i<u).
\tag{RBN-AD.C3}
```

## RBN-R14 — two fractional arithmetic budgets

**Status: Proved.**

**Bound Result.** For any admissible weights,

```math
\sum_A\omega_A\log g_A\le z\log2+u\log3,
\qquad
\sum_A\omega_A\log\left(1+\frac1{3^{\ell_A}a_A}\right)
\le\log\Lambda.
\tag{RBN-R14.A.1}
```

The two budgets have different underlying measures and cannot be added as
independent costs of one obstruction. Both use the same actual arc family.

**Proof.** Put $b_i=(e_i-1)\log2+\log3>0$ and
$c_i=\log(1+1/(3X_i))>0$.
The exact positive closure identity, RBN-R2 in natural-log units, is

```math
\sum_i c_i=\log\Lambda,\qquad
\log\frac{2^{E_A}X_b}{3^{\ell_A}X_a}=\sum_{i\in A}c_i.
\tag{RBN-R14.A.2}
```

Since $g_A\mid C_A$, $C_A\ge g_A$, hence
$\sum_{i\in A}c_i=\log(1+C_A/(3^{\ell_A}X_a))
\ge\log(1+1/(3^{\ell_A}a_A))$.
Also RBN-R13's elementary positive-exponent estimate gives
$g_A\le C_A<2^{E_A-\ell_A}3^{\ell_A}$, so
$\log g_A<\sum_{i\in A}b_i$.
Multiply by $\omega_A$, interchange the finite sums and apply RBN-AD.C3.
This proves both inequalities; the first is strict if some weight is positive.
The all-zero family obeys the displayed weak inequalities. No independent
charging of overlapping arcs occurs. $\square$

**General resource lemma.** The step used above is the elementary positive
measure statement: for a finite set $V$ with weights $m_i\ge0$, demands
$d_A\le\sum_{i\in A}m_i$ and loads $\sum_{A\ni i}\omega_A\le1$ imply
$\sum_A\omega_A d_A\le\sum_i m_i$. In a weighted cell poset this is the
same accounting behind OAC-R26's union bound. A specified forced union counts
each cell once and can be stronger than a supplied fractional packing.
This accounting equivalence does not identify closure weights with cell masses,
or prove the map carrying compulsory filters to actual orbit arcs.

### RBN-R14, partition consequence — whole-cycle cofactor demand

**Status: Proved.**

**Bound Result.** Partition the cycle into
$r\ge1$ nonempty consecutive arcs (one full-cycle arc is allowed). Let
$\bar a=(\prod_A a_A)^{1/r}$. Then

```math
\log\Lambda\ge
\sum_A\log\left(1+\frac1{3^{\ell_A}a_A}\right)
\ge r\log\left(1+\frac{3^{-u/r}}{\bar a}\right),
\qquad
\bar a\ge\frac{3^{-u/r}}{\Lambda^{1/r}-1}.
\tag{RBN-R14.B.1}
```

**Proof.** Apply RBN-R14.A with partition weights one. The function
$f(t)=\log(1+e^{-t})$ is convex, since
$f''(t)=e^t/(1+e^t)^2>0$. Apply the finite convexity inequality to
$t_A=\ell_A\log3+\log a_A$, whose mean is
$(u/r)\log3+\log\bar a$. Rearranging gives the final bound. $\square$

Unlike separate per-arc tests, RBN-R14.B spends the closure measure over all the
arcs simultaneously. Nonuniform reduced cofactors enter through their
geometric mean. Equality in the convexity step requires all $3^{\ell_A}a_A$
to agree; equality in the arithmetic step also requires $C_A=g_A$.

### RBN-R14, rough-carrier consequence — improved near-critical rough-carrier count

**Status: Proved conditional on the stated ceiling.**

**Bound Result.**
Let $X_i\le B$ be any licensed common odd-state ceiling, let $M\ge1$,
and let a prime $p>B/M$ occur in $r\ge1$ distinct odd states.
Partition at its consecutive carrier phases, with a full-cycle arc when $r=1$.
Then $a_A\le X_a/p<M$, so

```math
\log\Lambda>r\log\left(1+\frac{3^{-u/r}}M\right),
\qquad
\delta>\frac rM3^{-u/r}.
\tag{RBN-R14.C.1}
```

For the second inequality, define $t_*>0$ as the unique solution
$t_*e^{t_*}=u\log3/(M\delta)$. Monotonicity gives

```math
r<\frac{u\log3}{t_*}.
\tag{RBN-R14.C.2}
```

For fixed $M$ and $\alpha>0$, on any sequence with $u\to\infty$ and
$0<\delta\le u^{-\alpha}$,

```math
\limsup_{u\to\infty}\frac{r\log u}{u}
\le\frac{\log3}{\alpha+1}.
\tag{RBN-R14.C.3}
```

**Proof.** RBN-R14.B and $\bar a<M$ give the first inequality. Exponentiate and
use $(1+t)^r\ge1+rt$ to get the second. Set $t=u\log3/r$ and rearrange
to $te^t>u\log3/(M\delta)$ for RBN-R14.C.2. For RBN-R14.C.3, for every
$0<\epsilon<\alpha+1$, if
$r\ge[\log3/(\alpha+1-\epsilon)]u/\log u$, then
$3^{-u/r}\ge u^{-(\alpha+1-\epsilon)}$; hence
$M\delta>r3^{-u/r}\ge[\log3/(\alpha+1-\epsilon)]
u^{-\alpha+\epsilon}/\log u$, contradicting $M\delta\le M u^{-\alpha}$
eventually. No effective cutoff is claimed. $\square$

FT5's separate spacing tests yield the weaker asymptotic coefficient
$\log3/\alpha$. The $\alpha+1$ here comes from the number of arcs that
must share the closure budget. RBN-R14.C can be intersected with RBN-R13's
size-based prime-reuse bound; these remain different necessary inequalities,
not independently summable costs. No rough prime, shared carrier or child is
forced. An empty arc-demand list remains possible in a relaxed model.

## Source and novelty boundary

At the fixed-$M$ exponential orbit-ceiling scale, with $\Lambda\to1$,
RBN-R13 already gives eventually at most three carriers. RBN-R14.C is weaker in
that application and is supporting only. For other ceilings and moderate
primes, intersect RBN-R14.C with RBN-R13's $r<(z\log2+u\log3)/\log p$;
no general superiority is claimed. RBN-R14.B applies directly to variable or
composite endpoint cofactors without a specified prime.

Imports: RBN-R2 (exact positive closure measure), RBN-R13 (positive block
numerator envelope), PUMA10/15 FT4–FT5 (reduced-cofactor trap and separate
spacing test), OAC-R26 (positive weighted union accounting).
The fractional resource lemma and convexity step are elementary; external
novelty is not claimed. The proposed repository delta is simultaneous
cofactor demand and its improved $\alpha+1$ scale coefficient. Searches of
the owning RBN results and CR10 contributions found no existing statement of
that exact coefficient; prior comparison remains scoped to those sources.


## Source map

[RBN-R2](reciprocal-band-norm-results.md), [RBN-R13](RBN-carrier-budget-results.md),
[PUMA10/15 FT4–FT5](../../../coordination/rounds/cr10/2026-10-02-cr10-PUMA10-15-work.md),
and [OAC-R26](../../../descent-completion/order-apery-carry/results/order-apery-carry-results.md).
Developed in [LOP8/10](../../../coordination/rounds/cr10/2026-10-03-cr10-LOP8-10-work.md);
independently reviewed in PNRV1/03, linked by that work receipt.
