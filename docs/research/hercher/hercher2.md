# Extra-Zero Distance from the AB Boundary

## Purpose

This note records a second possible bridge between Hercher-style block
structure and the AB minimax theorem.  The useful statistic is

```math
L-m,
```

where $L$ is the number of zero bits and $m$ is the number of local minima.
It measures how far a word is from the AB boundary of isolated descents.

## Notation

Write a positive-denominator parity word by local-minimum blocks:

```math
1^{k_1}0^{\ell_1}
1^{k_2}0^{\ell_2}
\cdots
1^{k_m}0^{\ell_m},
```

with

```math
K=\sum_i k_i,
\qquad
L=\sum_i \ell_i,
\qquad
n=K+L.
```

Because every block has at least one odd and one even step,

```math
m\le K,
\qquad
m\le L.
```

Also,

```math
L-m
  =
\sum_i (\ell_i-1).
```

Thus:

- $L-m=0$ iff every zero-run has length $1$;
- $L-m=0$ iff the word has no `00`;
- $L-m\ge1$ iff the word has at least one `00`.

## Why AB Sits on the Boundary

In the AB framework,

```math
A=10,
\qquad
B=110.
```

Both blocks have exactly one zero.  Therefore every AB word has

```math
\ell_i=1
\quad\text{for all }i,
\qquad
m=L,
\qquad
L-m=0.
```

So the unrestricted AB extremizer lives exactly on the no-`00` boundary.

## Possible Theorem Targets

The clean first target would be:

```math
\text{No nontrivial positive integer cycle has }L-m=0.
```

Equivalent forms:

- every nontrivial positive integer cycle contains at least one `00`;
- every nontrivial positive integer cycle has some descent length
  $\ell_i\ge2$;
- no nontrivial positive integer cycle is built only from `10` and `110`
  blocks.

A stronger family of targets would be:

```math
L-m\ge r
```

for some $r\ge1$, or even a density estimate

```math
L-m\ge \theta L.
```

The density form is what would materially move admissible words away from the
AB boundary.

## Reduced AB-Only Dynamics

On the boundary $L-m=0$, each block is either

```math
A(x)=\frac{3x+1}{4}
```

or

```math
B(x)=\frac{9x+5}{8}.
```

For an integer transition, the local minimum must satisfy

```math
A:\ x\equiv1\pmod 4,
\qquad
B:\ x\equiv3\pmod 8.
```

Therefore an AB-only integer cycle is a cycle of just these two affine maps,
with congruence conditions at each block root.  Ruling out nontrivial cycles in
this reduced system would prove $L-m>0$ for every nontrivial integer cycle in
the AB strip.

This is mathematically attractive even if it is not yet numerically strong
enough for the current global bound.

## Constrained Minimax Family

Define

```math
M_r(n,K)
  =
\max_b \min_j x_j(b)
```

subject to

```math
|b|=n,
\qquad
|b|_1=K,
\qquad
L-m\ge r.
```

Then:

- $r=0$ is the unrestricted minimax problem, attained by balanced AB;
- $r=1$ forces at least one `00`;
- larger $r$ force more extra zeros beyond isolated descents.

The informative comparison is

```math
\frac{M_r(n,K)}{M_0(n,K)}.
```

## Quick Exact Results

Exhaustive top-row checks through $n=16$ show a stable first pattern:

- $M_1/M_0$ is typically only about $0.90$--$0.95$ once the rows are moderately
  sized;
- the $r=1$ maximizer is usually one localized `11100` defect followed by an
  otherwise AB-like tail;
- larger $r$ values create clearer floor loss, but one extra zero alone is not a
  large enough effect for the current continued-fraction target;
- the frontier tends to use a few orderly longer descents before collapsing
  toward a single long zero-run only near the far end.

Representative examples:

| $(n,K)$ | $M_1/M_0$ | best $r=1$ word |
|---|---:|---|
| $(8,5)$ | $0.8997$ | `11100110` |
| $(12,7)$ | $0.9364$ | `111001101010` |
| $(16,10)$ | $0.9485$ | `1110011011010110` |

This makes $L-m$ a good descriptive coordinate, but it also gives a warning:
proving only $m<L$ is likely too weak for the present numerical goal.  The next
dangerous continued-fraction row requires about a `21.6x` improvement over the
unrestricted AB envelope, far more than the small-row $r=1$ penalty suggests.

The density slices are more informative:

| extra-zero density | typical frontier ratio in rows $12\le n\le18$ |
|---:|---:|
| $25\%$ | about $0.86$--$0.91$ |
| $50\%$ | about $0.71$--$0.83$ |
| $75\%$ | about $0.27$--$0.43$ |

So the geometry begins to move only once $L-m$ is a positive fraction of $L$,
and even a very large extra-zero fraction is still not obviously enough by
itself.  The plausible theorem target is therefore closer to

```math
m\le (1-\theta)L
```

for some meaningful $\theta$, not merely $m<L$.

The zero-run *distribution* also matters.  For fixed small $r$, the best words
usually distribute the extra zeros rather than concentrating them:

- at $r=2$, profiles like $(2,2,1,\ldots)$ beat $(3,1,1,\ldots)$;
- at $r=3$, profiles like $(3,2,1,\ldots)$ or $(2,2,2,\ldots)$ beat
  $(4,1,1,\ldots)$.

So if an admissibility theorem can force not just large $L-m$ but many long
descent blocks, that is materially stronger than one long zero-run carrying the
same total excess.  It also hints at a broader balanced-word phenomenon beyond
the original AB class: once zeros must clump, the floor-maximizing survivor may
still try to distribute those clumps as evenly as possible.

The run-pair data sharpen that point.  The frontier winners do not become
structureless after leaving AB.  They often rebuild a new near-critical block
alphabet from pairs such as

```math
(3,2),\qquad (4,3),\qquad (5,3),
```

whose local odd/even ratios remain close to the global slope.  So AB may be the
first layer of a more general balanced-block hierarchy.  A theorem that merely
forces long zero-runs may move the optimizer from the `A/B` alphabet to a
larger-block analogue without creating the order-of-magnitude loss needed for
the $10^{12}$ target.

For example, when every zero-run is forced to have length at least $2$, the
small-row winners repeatedly use blocks near $(3,2)$; when the minimum zero-run
is $3$, the winners shift toward pairs such as $(4,3)$ and $(5,3)$.  This gives a
concrete next experiment: identify the extremal alphabet as the allowed
zero-run floor increases, and then ask which integer-cycle constraints can rule
out the whole hierarchy rather than only the first `A/B` layer.

There is a sharper distinction between **positive extra-zero density** and
**very small local-minimum count**.  Fixed-$m$ searches are much more favorable
for an order-of-magnitude reduction:

| row | best $m=1$ ratio | best $m=2$ ratio | best $m=3$ ratio |
|---|---:|---:|---:|
| $(20,12)$ | $0.2217$ | $0.4901$ | $0.6298$ |
| $(30,18)$ | $0.1226$ | $0.3185$ | $0.4901$ |
| $(40,25)$ | $0.1369$ | $0.2861$ | $0.4179$ |
| $(50,31)$ | $0.0981$ | $0.2265$ | $0.3457$ |
| $(60,37)$ | $0.0680$ | $0.1738$ | $0.2747$ |

This is still experimental and not monotone row-by-row because denominator
near-misses matter, but it shows the scale more clearly.  To approach the
$21.6\times$ reduction needed at the $10^{12}$ target, one likely needs a
theorem much closer to $m=o(L)$ or even fixed/small $m$ behavior than merely
$m\le (1-\theta)L$.  Of course Hercher already proves $m\ge92$ for a nontrivial
cycle, so the live regime would be a narrow one such as

```math
92\le m\ll L,
```

not genuinely tiny $m$.  The fixed-$m$ experiments are useful here only as a
scale probe: they show that order-of-magnitude loss begins when the number of
local minima is negligible compared with the row size.

## How this fits with the reciprocal-load direction

The extra-zero statistic and the reciprocal-load statistic are complementary:

- $L-m$ measures geometric distance from the no-`00` AB boundary;
- reciprocal load measures the floor-versus-Hercher tension that already shows
  up inside the $A/B$ family.

The second effect currently looks stronger.  In several small rows, the toy
reciprocal budget already displaces the balanced AB winner while still allowing
an unbalanced $A/B$ word.  So the most promising immediate order of attack is:

1. keep $L-m$ as a tracked coordinate;
2. first solve the reciprocal-load tradeoff inside the $A/B$ family;
3. then ask whether forcing $L-m>0$ adds a second penalty on top of that.

## Immediate Computations

Useful small exact tests:

1. compute $M_r(n,K)$ for $r=0,1,2,\ldots$ on manageable rows;
2. characterize the best $r=1$ and $r=2$ words;
3. search AB-only block words for nontrivial integer candidates;
4. compare reciprocal-load frontiers against $L-m$ frontiers.

In preliminary AB-only searches through small block counts, the only integral
candidate seen is the repeated trivial cycle `AAA = 101010`.

## The $10^{12}$ Target

For the current $2^{71}$ verification threshold, extending the conditional
cycle exclusion through $10^{12}$ does not require clearing many new
continued-fraction obstacles.  The decisive one is the upper convergent

```math
\frac{217{,}976{,}794{,}617}{137{,}528{,}045{,}312},
```

where the unrestricted AB envelope is approximately

```math
2^{75.43327}.
```

Thus any admissibility refinement meant to reach the $10^{12}$ range needs to
beat the unrestricted AB envelope there by a factor of roughly

```math
2^{75.43327-71}\approx 21.6.
```

This is the correct scale for judging the experiments above.  Small boundary
violations are not enough; the only promising constraints are those that create
an order-of-magnitude loss or that remove the dangerous continued-fraction rows
from the admissible integer-cycle class altogether.

## Assessment

This direction is worth keeping, but at present it looks secondary to the
reciprocal-load program:

- **high conceptual value:** it isolates the exact boundary occupied by AB;
- **good subproblem:** AB-only affine dynamics may admit a short exclusion
  theorem;
- **limited standalone leverage:** one forced `00` does not appear to lower the
  minimax enough by itself.

A separate empirical check on actual near-neutral integer trajectory windows is
recorded in `../surveys/near-neutral-trajectories.md`.  Its first conclusion points the
same way: marginal long-run frequencies are much weaker than a genuine theorem
about cumulative log-walk discrepancy.
