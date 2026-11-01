# QZALT2 — Local zero-delay capacity with component accounting

New candidate successor to the globally bounded factor argument. Internal QUARTZ2 collaboration, 2026-10-31 America/Los_Angeles. Coauthor contribution, not independent review. No numerical execution. Keep previously reviewed files unchanged.

## Main point

The maximum delay need not inflate the cylinder depth at every physical state. An odd block whose source delay is zero has **every** physical state below $3v+A$, regardless of tall advances elsewhere. Moreover, all bit differences from the first-hit reference lie inside the physical intervals of advanced-slot components. This gives a stronger single-defect capacity inequality than separately discarding every changed bit's full window neighborhood.

All notation and actual-source hypotheses are as in §4 of `resume-factor-capacity.md`: one native coefficient-first-hit word $W$ of length $N>2$, weight $A$, entrance $v>0$, and **distinct source states** $v_0,\ldots,v_{N-1}$. This applies to an actual cycle block of length at most its least period, or to a native first-descent segment. A merely rational or disconnected word is insufficient.

Put $\lambda=\log_2 3$, $N=\lceil A\lambda\rceil$, $f_j=\lfloor j\lambda\rfloor$, and

```math
p_j=f_j-d_j,\quad d_j\ge0,\quad d_0=0,
\quad r=\#\{j:d_j>0\}.
```

The only cost used is

```math
\Delta=\sum_{j=0}^{A-1}\frac{2^{f_j}}{3^{j+1}}(1-2^{-d_j}).
```

For $r>0$, the existing exact formula gives $\Delta>r/12$. The zero-defect case is treated separately below.

## 1. Physical blocks at unadvanced odd slots are uniformly low

Set $p_A=N$ and partition the physical source positions into

```math
I_j=[p_j,p_{j+1}),\qquad 0\le j<A.
```

If $d_j=0$, then $p_j=f_j$. The coefficient just before that odd input is $3^j/2^{f_j}<2$; just after it, the coefficient is below three. The remaining bits of $I_j$ are zeros and can only decrease the coefficient. With the exact normalized affine prefix sum at most $A/3$, every actual state whose source index lies in $I_j$ therefore satisfies

```math
0<v_s<3v+A.
```

No restriction on the peak elsewhere is needed. Set the fixed integer depth

```math
b_0=\lceil\log_2(3v+A)\rceil.
```

At these low starts, $v_s<2^{b_0}$, so distinct starts cannot share their actual next $b_0$ parity bits.

## 2. Complete localization of bit mismatches

Let $[a,b]$ be a maximal consecutive component of advanced odd indices, and let its size be $r_C=b-a+1$. Because $d_0=0$ and $d_{j+1}\le d_j+1$, its initial delay is exactly $d_a=1$.

For a component not reaching the last odd, $d_{b+1}=0$. Its corresponding physical interval is

```math
J_C=[p_a,p_{b+1}),\qquad
|J_C|=f_{b+1}-f_a+1\le2r_C+1.
```

For a trailing component $b=A-1$, the interval is $[p_a,N)$. Since $f_A=N-1$,

```math
|J_C|=f_A-f_a+2\le2r_C+2.
```

Every moved actual odd position of this component lies in $J_C$. Every corresponding original reference odd position does too: $p_a=f_a-1$, while the largest $f_b$ is strictly below $f_{b+1}=p_{b+1}$ in the nontrailing case, and below $N$ in the trailing case. All odd indices outside advanced components have $p_j=f_j$. Therefore the **entire** symmetric difference of the two one-position sets is contained in the union of these $J_C$.

Let $c$ be the number of advanced components, and let $\tau\in\{0,1\}$ indicate a trailing component. The intervals are disjoint, and

```math
\sum_C|J_C|\le2r+c+\tau.
```

Outside their union, the actual parity word equals the first-hit reference, and the actual source belongs to an unadvanced odd block and is therefore low. This pays both the local-height predicate and the factor-comparison predicate on the same positions.

## 3. Window capacity and one defect lower bound

Exclude the final source bit at $N-1$, where the finite first-hit reference differs from the infinite irrational mechanical word. The length-$N-1$ prefix contains $N-b_0$ windows of length $b_0$ when $b_0\le N-1$.

An interval of physical length $\ell$ meets at most $\ell+b_0-1$ such windows; clipping at the finite ends can only reduce this count. Hence the number of windows touching any $J_C$ is at most

```math
\sum_C(|J_C|+b_0-1)
\le2r+c b_0+\tau.
```

Every remaining window starts at an actual low integer, is native there, and agrees with a factor of the infinite reference. Its actual entrance is distinct from all other such starts. There are at most $b_0+1$ reference factors. Consequently

```math
N-b_0-(2r+c b_0+\tau)\le b_0+1,
```

or

```math
\boxed{N-2b_0-1-\tau\le2r+c b_0\le r(b_0+2).}
```

For $b_0>N-1$ this inequality is automatic. For $r=0$, it specializes to the exact zero-defect capacity $N-1\le2b_0$.

For $r>0$, using $\Delta>r/12$ on these same advanced slots gives

```math
\boxed{
\Delta>
\frac{N-2b_0-1-\tau}{12(b_0+2)}
\ge\frac{N-2b_0-2}{12(b_0+2)}.}
```

The unreduced component bound can be stronger than replacing $c$ by $r$. Integer ceilings on the required $r$ are also available. No numerical optimization is performed here.

There is no double charging: the local height bound and mismatch localization identify eligible actual starts; the finite factor repertoire bounds their number; and the existing single defect pays the count $r$. A separate maximum-delay cost is not added to this lower bound.

## 4. Active-row transport and comparison boundary

For every actual first-hit block in the fixed SR02 target, the accepted source bounds give $v\le961387$, $A\le6597$ and $N\ge485$. Thus $b_0\le22$, while $r=0$ would force $N-1\le44$, impossible. Monotonicity of $(N-2b-2)/(b+2)$ in $b$ yields

```math
\boxed{\Delta>\frac{N-46}{288}.}
```

This is a necessary lower bound on the same block's exact normalized numerator deficit. Its compatibility with the same-root prefix/return numerator budgets must be checked before inferring any branch exclusion. It does not assert that independent bounds on different witnesses can be added.

The underlying mechanisms—integer factor injection, locality at zero height, and comparison to a low-complexity mechanical word—are established IATI ideas. The proposed delta is their finite first-hit placement in the $f_j$ coordinate, with explicit physical advanced-component lengths and the native bound $3v+A$. Strongest-prior audit must determine whether the resulting inequality is a new specialization or already covered. The global maximum-delay square-root statement is quantitatively secondary wherever this stronger local bound applies.

## 5. Same-root interval-width refinement — selected stronger gate

QUARTZ2's subsequent refinement uses the actual common lower bound as well as the upper bound. Every proper source state on a coefficient-first-hit path is strictly above its entrance $v$, because its homogeneous coefficient is greater than one and its affine offset is nonnegative. The initial source equals $v$. Thus every clean physical source used above lies in the **same interval**

```math
[v,3v+A).
```

Its width is $2v+A$. Set

```math
b_* =\lceil\log_2(2v+A)\rceil.
```

Two clean starts with the same next $b_*$ bits are congruent modulo $2^{b_*}$. Their absolute difference is strictly less than $2v+A\le2^{b_*}$, so they are equal, contradicting distinctness. This is sufficient for native factor injection; the individual states need not be below the modulus.

The localization and window counting in §§2–3 are unchanged. Replacing the coarser depth by $b_*$ gives the stronger exact same-block statement

```math
\boxed{
N-2b_*-1-\tau\le2r+c b_*\le r(b_*+2).}
```

Consequently

```math
r\ge\max\!\left\{0,
\left\lceil\frac{N-2b_*-1-\tau}{b_*+2}\right\rceil\right\}.
```

If the displayed required count is positive, then $r>0$ and the same single defect satisfies $\Delta>r/12$. If it is zero, do not infer a strict positive defect without another premise.

For the active row's actual first-hit entrances and counts,

```math
2v+A\le2\cdot961387+6597=1929371<2^{21},
\qquad b_*\le21.
```

Since $N\ge485$, the required count is positive. Using $\tau\le1$ and monotonicity in $b_*$ gives the selected uniform target condition

```math
\boxed{
r\ge\left\lceil\frac{N-44}{23}\right\rceil,
\qquad
\Delta>\frac1{12}\left\lceil\frac{N-44}{23}\right\rceil.}
```

At full length $N=10456$, the first bound requires at least $453$ advanced odd slots, and the defect bound is $\Delta>453/12$. This is exact substitution in the analytic formula, not a trajectory computation. It is a necessary condition on the same first-hit word; it is not a full-row contradiction or a new cost to add to the earlier bounds. The coarser origin-cap statement and global maximum-delay square-root statement are retained above as derivational diagnostics and are quantitatively absorbed where this stronger gate applies.
