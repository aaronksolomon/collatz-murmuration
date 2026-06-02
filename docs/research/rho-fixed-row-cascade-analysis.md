# Rho Fixed-Row Cascade Analysis

Date: 2026-05-30

This note holds the active recurrence-side analysis split out from
`rho-dyadic-affine-cascade.md`.  The cascade note now gives the compact
definition and orientation; this file is for tail estimates, fixed-row
conditioning, and Collatz-facing interpretation.

The reusable exact helpers are in `collatz.rho_cascade`.  The profiling command
for the tables below is:

```bash
uv run python tools/profile_rho_fixed_row_cascade.py --max-enum-count 1000000
```

For larger-row sampled diagnostics:

```bash
uv run python tools/profile_rho_fixed_row_cascade.py \
  --row 100,63 --row 200,126 --row 500,315 \
  --max-enum-count 0 --samples 30000
```

## Setup

For a leading-one word in row $(n,u)$, define

```math
F(b)=\frac{2^{n+3}-\rho(b)}{3^u}.
```

In dyadic construction-address coordinates,

```math
F(\emptyset)=5,
```

and

```math
T_0(x)=2x+\frac13,\qquad T_1(x)=\frac{2x-1}{3}.
```

The mean-normalized variable is

```math
G_k=\frac{F_k}{(4/3)^k}.
```

Its children are

```math
G_{k+1,0}=\frac32G_k+c_k,
\qquad
G_{k+1,1}=\frac12G_k-c_k,
```

where

```math
c_k=\frac{1}{3(4/3)^{k+1}}.
```

Under fair dyadic branching, $G_k$ is a martingale.  The random multiplier is

```math
A\in\left\{\frac32,\frac12\right\},
\qquad E[A]=1,\qquad E[\log A]=\frac12\log\frac34<0.
```

Thus typical branches shrink while rare zero-heavy histories carry the mean
and high moments.

## Product Tail Approximation

Ignoring the decaying affine correction, a depth-$k$ path with $z$ zero
branches has normalized multiplicative value

```math
M_k(z)=5\frac{3^z}{2^k}.
```

The product-only event $M_k(z)\ge t$ is the binomial upper tail

```math
2^{-k}\sum_{z\ge z_t}{k\choose z},
```

with

```math
z_t
=
\left\lceil
\frac{\log(t/5)+k\log 2}{\log 3}
\right\rceil.
```

Exact finite-layer comparisons show that this product-only tail is often
nearly exact for the right tail of $G_k$:

```text
depth 12, t=20:  exact P(G>=t)=297/4096,     product=299/4096
depth 16, t=20:  exact P(G>=t)=2517/65536,   product=2517/65536
depth 20, t=20:  exact P(G>=t)=14323/262144, product=15115/262144
depth 20, t=100: exact P(G>=t)=1549/262144,  product=1549/262144
```

Current interpretation:

```text
global right tails are controlled first by zero count;
the affine additive term mainly decides cutoff-boundary membership.
```

A useful next theorem would be a deterministic sandwich

```math
\Pr(M_k\ge t+\epsilon_k)
\le
\Pr(G_k\ge t)
\le
\Pr(M_k\ge t-\epsilon_k),
```

or a sharper bounded-boundary-layer version.  This would separate the main
binomial large-deviation cost from the lower-order affine correction.

## Fixed-Row Conditioning

The global fair cascade is not the fixed-row Collatz distribution.  In a fixed
row $(n,u)$, the construction address has

```math
k=n-1,\qquad r=u-1
```

one branches and

```math
z=n-u
```

zero branches.  Therefore the product-only multiplier

```math
5\frac{3^z}{2^k}
```

is constant across the row.  Fixed-row variation is caused by branch order and
the accumulated affine correction, not by binomial zero-count fluctuations.

This is the main clarification from the tail comparison.  The fair cascade
explains the global numerator landscape.  Fixed Collatz rows require a
conditional law.

## Fixed-Row Moment Dynamic Program

Let

```math
S_{k,r}^{(p)}
=
\sum_{\substack{a\in\{0,1\}^k\\ \sum a_i=r}}
F(a)^p.
```

The branch maps give the exact dynamic program

```math
S_{k+1,r}^{(p)}
\mathrel{+}=
\sum_{j=0}^p {p\choose j}2^j\left(\frac13\right)^{p-j}
S_{k,r}^{(j)}
```

for a zero branch, and

```math
S_{k+1,r+1}^{(p)}
\mathrel{+}=
\sum_{j=0}^p {p\choose j}\left(\frac23\right)^j
\left(-\frac13\right)^{p-j}S_{k,r}^{(j)}
```

for a one branch.  For fixed row $(n,u)$,

```math
E[F^p\mid n,u]
=
\frac{S_{n-1,u-1}^{(p)}}{\binom{n-1}{u-1}}.
```

The helper `fixed_row_f_moments` implements this recurrence exactly.  Since

```math
\rho=2^{n+3}-3^uF,
```

these row moments transfer directly to rooted $\rho$ moments by affine
expansion.

Sample row values:

```text
row (8,5):    E[F] ≈ 6.44009,   Var(F) ≈ 0.689835
row (12,7):   E[F] ≈ 10.7836,   Var(F) ≈ 6.69325
row (20,12):  E[F] ≈ 6.58992,   Var(F) ≈ 65.1890
row (65,41):  E[F] ≈ -63.7765,  Var(F) ≈ 65335.6
```

In normalized coordinates:

```text
row (8,5):    zero density 0.4286, product G 1.05469,  E[G] 0.859649
row (12,7):   zero density 0.4545, product G 0.593262, E[G] 0.455446
row (20,12):  zero density 0.4211, product G 0.062571, E[G] 0.027864
row (65,41):  zero density 0.3750, product G 7.66e-08, E[G] -6.44e-07
```

Near-critical Collatz rows have zero density around

```math
1-\log_3 2\approx0.3691,
```

far below the global right-tail threshold.  In those rows, high rooted
$\rho$ corresponds to low $F$.  Therefore boundedness and cycle-admissibility
questions should not be read from the fair right tail alone.

## Near-Critical Row Scan

For rows with $u\approx n\log_3 2$, exact second-moment DP gives:

```text
n=20,  u=13: E[F] -0.156,  sd(F) 4.33,     E[G] -6.58e-04, sd(G) 1.83e-02
n=30,  u=19: E[F] -4.82,   sd(F) 14.79,    E[G] -1.15e-03, sd(G) 3.52e-03
n=40,  u=25: E[F] -14.92,  sd(F) 42.89,    E[G] -2.00e-04, sd(G) 5.75e-04
n=65,  u=41: E[F] -63.78,  sd(F) 255.61,   E[G] -6.44e-07, sd(G) 2.58e-06
n=100, u=63: E[F] -314.04, sd(F) 3215.43,  E[G] -1.34e-10, sd(G) 1.38e-09
```

The exact fourth-moment DP shows that ordinary variance normalization is not
settling toward a Gaussian fixed-row law.  The standardized skew is strongly
negative and grows in magnitude, while kurtosis grows rapidly:

```text
row (12,8):   skew -1.73,    kurtosis 7.39
row (20,13):  skew -3.22,    kurtosis 22.42
row (40,25):  skew -11.56,   kurtosis 451.02
row (65,41):  skew -66.89,   kurtosis 39229.41
row (100,63): skew -1056.45, kurtosis 3.85e7
```

This suggests that the normalized fixed-row law collapses rapidly in
near-critical rows, even though the unnormalized $F$ scale spreads.  The
important Collatz-side information is therefore in the affine pullback

```math
\rho=2^{n+3}-3^uF
```

and in lower-tail/order statistics inside the fixed row, not in the fair
global right tail.

Small exact enumeration of near-critical rows makes the asymmetry visible:

```text
row (12,8), count 330:
  F q00 -5.38,  q01 -2.42,  q05 -0.36, median 2.64, q95 3.77, max 4.03
  G q00 -0.227, q01 -0.102, q05 -0.015, median 0.112, q95 0.159, max 0.170

row (16,10), count 5005:
  F q00 -33.01, q01 -9.37,  q05 -2.76, median 4.88, q95 7.24, max 7.90
  G q00 -0.441, q01 -0.125, q05 -0.037, median 0.065, q95 0.097, max 0.106

row (20,13), count 50388:
  F q00 -79.75, q01 -17.06, q05 -8.14, median 1.11, q95 3.60, max 4.27
  G q00 -0.337, q01 -0.072, q05 -0.034, median 0.0047, q95 0.015, max 0.018

row (24,15), count 817190:
  F q00 -331.14, q01 -37.18, q05 -16.40, median 2.72, q95 7.17, max 8.36
  G q00 -0.443,  q01 -0.050, q05 -0.022, median 0.0036, q95 0.0096, max 0.011
```

So the fixed-row distribution is not symmetric.  The upper $F$ side compresses
rapidly in normalized coordinates, while the lower $F$ side carries the
high-$\rho$ frontier.  This matches the fixed-row identity:

```text
high rooted rho = low F.
```

The next fixed-row analysis should therefore focus on lower-tail quantiles and
extrema of $F$, not on the global fair right tail of $G$.

The helper `fixed_row_f_extrema` computes the rooted extrema without
enumerating the row:

```math
\rho_{\min}=3^u-2^u,
```

and

```math
\rho_{\max}
=3^{u-1}+2^{n-u+1}\left(3^{u-1}-2^{u-1}\right),
```

then

```math
F_{\min}=\frac{2^{n+3}-\rho_{\max}}{3^u},
\qquad
F_{\max}=\frac{2^{n+3}-\rho_{\min}}{3^u}.
```

For near-critical rows, $F_{\max}$ stays small while $F_{\min}$ becomes very
negative:

```text
row (20,13):  F_min -79.75,     F_max 4.27
row (40,25):  F_min -2.18e4,    F_max 9.38
row (65,41):  F_min -1.12e7,    F_max 7.09
row (100,63): F_min -9.16e10,   F_max 7.86
```

This is a concrete fixed-row statement about the shape of rooted $\rho$:
the high-$\rho$ side is an extreme lower-$F$ spike, not a broad upper-tail
phenomenon.

## Negative Characterization

The larger-row sampling pushes the fixed-row picture toward a negative result:
there is no evident simple one-scalar tail law analogous to the fair cascade's
zero-count binomial tail.

Sampled near-critical rows:

```text
row (100,63), 30000 samples:
  F q001 -2.64e4, q01 -4513, q05 -1071, median -41.2, q95 3.11

row (200,126), 30000 samples:
  F q001 -9.89e5, q01 -1.37e5, q05 -1.74e4, median -200, q95 -0.184

row (500,315), 30000 samples:
  F q001 -8.23e9, q01 -1.47e8, q05 -4.99e6, median -3327, q95 -12.6
```

The lower tail deepens quickly, while the upper side stays small.  But the
closed-form minimum is far below even the sampled `0.1%` quantile:

```text
row (100,63): F_min -9.16e10, sampled q001 -2.64e4
row (200,126): F_min -1.26e22, sampled q001 -9.89e5
row (500,315): F_min -3.27e55, sampled q001 -8.23e9
```

So the extremal high-$\rho$ word is not representative of an ordinary fixed
positive-density tail.  It is a rare ordered-history spike.

A first order statistic confirms only a weak version of this.  Let
`inversion_fraction` be the fraction of construction-address pairs with a one
branch before a zero branch; the exact lower-$F$ endpoint has value `1`, and a
typical random fixed row has value about `0.5`.  In sampled rows, the lower
`1%` of $F$ has elevated inversion fraction, but not close to the endpoint:

```text
row (100,63): low 1% mean inversion fraction 0.651, median-window 0.500
row (200,126): low 1% mean inversion fraction 0.603, median-window 0.500
row (500,315): low 1% mean inversion fraction 0.564, median-window 0.500
```

This is structural but not decisive.  It says the fixed-row lower tail is
order-biased, but not controlled by a single obvious order statistic.  The
current negative characterization is therefore:

```text
global cascade tail: mostly zero count;
fixed-row high-rho tail: rare branch-order histories, not explained by
zero count and not collapsed by the first simple inversion statistic.
```

That makes this channel useful as numerator geometry, but currently weak as a
direct route to divisibility, integer admissibility, or boundedness.  A future
positive direction would need a sharper multi-scale order statistic, likely
related to recursive balancedness / Christoffel distance rather than a single
linear inversion count.

## Exact Multi-Scale Order Statistic

There is, however, a useful exact statistic hiding directly in the recurrence.
Write each branch as

```math
T_b(x)=m_bx+c_b,
```

with

```math
m_0=2,\quad c_0=\frac13,
\qquad
m_1=\frac23,\quad c_1=-\frac13.
```

For an address $a=(a_1,\ldots,a_k)$,

```math
F(a)
=
5\prod_{j=1}^k m_{a_j}
+
\sum_{j=1}^k c_{a_j}\prod_{\ell=j+1}^k m_{a_\ell}.
```

On a fixed row, the product term is constant because the zero and one counts
are fixed.  Therefore all row variation is exactly the offset sum

```math
\Omega(a)
=
\sum_{j=1}^k c_{a_j}\prod_{\ell=j+1}^k m_{a_\ell}.
```

This is the natural multi-scale order statistic.  A bit's contribution is
weighted by the full multiplicative suffix after it, so the statistic is not a
simple inversion count, run count, or prefix discrepancy.  It is an
exponentially weighted suffix-order functional.

The helper `f_affine_decomposition` returns the constant product part and this
offset part exactly.  Sampled rows show the offset part is essentially the
fixed-row tail:

```text
row (65,41):  product 7.59, offset q01 -785,    q50 -23.4, q99 -1.86
row (100,63): product 8.31, offset q01 -4795,   q50 -50.5, q99 -2.47
row (200,126): product 9.20, offset q01 -1.73e5, q50 -219, q99 -3.54
```

This reframes the channel.  The fixed-row problem is not "find a statistic"
from scratch; $\Omega(a)$ is the exact statistic.  The open question is whether
$\Omega$ has useful concentration, extremal, or multi-scale comparison
theorems under fixed one count.  That is likely the only fixed-row direction
still worth pushing, because it is exact rather than heuristic.

There is an even cleaner prefix-walk normalization.  Let

```math
B(a)=\prod_{j=1}^k m_{a_j}.
```

Then

```math
F(a)=B(a)(5+H(a)),
```

where

```math
H(a)=\frac{\Omega(a)}{B(a)}.
```

If $p_j=\sum_{\ell\le j}a_\ell$ is the prefix one-count after step $j$, then

```math
H(a)
=
\frac13\sum_{j=1}^k (1-2a_j)\frac{3^{p_j}}{2^j}.
```

On a fixed row, $B(a)$ is constant.  Thus $H$ is an exact exponential
functional of a fixed-endpoint prefix walk with steps `0` and `1`.  Near the
Collatz critical slope, the factor $3^{p_j}/2^j$ is large exactly when the
prefix walk has a positive excursion above the line $j\log_3 2$.

This explains why the first inversion statistic was weak.  The tail is not
controlled by the count of order inversions, but by the largest exponential
prefix weights and their signed accumulation.  In sampled rows, the maximum
absolute term in $H$ separates the lower tail far more clearly than inversion
fraction:

```text
row (100,63), 10000 samples:
  low 1% mean max |H term| 1375, median-window 5.55

row (200,126), 10000 samples:
  low 1% mean max |H term| 1.59e5, median-window 17.1

row (500,315), 10000 samples:
  low 1% mean max |H term| 3.31e8, median-window 198
```

This suggests a sharper possible theorem:

```text
fixed-row high-rho events are exponential-prefix-excursion events.
```

In probabilistic language, this is close to an exponential functional of a
conditioned Bernoulli bridge.  That is now the most natural literature bucket
for the fixed-row tail, more precise than generic multiplicative cascades.

## Literature Alignment

The closest known buckets are now sharper:

- **Exponential functionals of random walks.**  Xu's "Asymptotics for
  Exponential Functionals of Random Walks" studies sums of exponentials of
  random-walk paths and emphasizes the role of path extrema and endpoint/local
  minimum structure.  Our object is finite, signed, and conditioned on a fixed
  endpoint, but the vocabulary is right:
  <https://arxiv.org/abs/2201.02975>.
- **Sampling without replacement / hypergeometric concentration.**  A fixed row
  is a uniformly shuffled word with fixed one count, so every prefix count is
  hypergeometric.  Hoeffding's original inequalities include sampling without
  replacement, and Serfling-type improvements are the standard finite-population
  concentration tools.  Useful references:
  <https://repository.lib.ncsu.edu/items/3f47dae6-2e27-4cae-9c6d-bbcbbaaf>
  and <https://arxiv.org/abs/1309.4029>.
- **Hypergeometric tail bounds.**  Chvatal's "The tail of the hypergeometric
  distribution" is the classical short reference for Chernoff-style bounds in
  this setting:
  <https://doi.org/10.1016/0012-365X(79)90084-0>.
- **Bridge / boundary-crossing limits.**  After centering and scaling, fixed-row
  prefix counts are discrete Bernoulli bridges, with Brownian-bridge limits.
  But our exponential functional is sensitive to large prefix excursions, so
  plain Brownian-bridge convergence is likely useful only for moderate
  deviations.
- **Rational Catalan / ballot paths.**  Exact counts of paths constrained below
  a rational line are the combinatorial endpoint of the bridge maximum problem.
  This connects to Christoffel/mechanical paths and rational Catalan
  combinatorics:
  <https://www.aimath.org/WWN/rationalcatalan/rationalcatalan.pdf>.

This suggests that the fixed-row $\rho$ tail is not a new standalone
probability object.  It is a Collatz-specific signed exponential functional of
a fixed-endpoint Bernoulli path, with known surrounding tools: hypergeometric
tails, boundary crossing, rational ballot/Catalan structure, and exponential
random-walk functionals.

## Theorem Target

Let $k=n-1$, $r=u-1$, and sample an address uniformly from all binary words of
length $k$ with $r$ ones.  Define

```math
p_j=\sum_{\ell\le j}a_\ell,
\qquad
E_j=p_j-j\log_3 2.
```

Then

```math
H(a)
=
\frac13\sum_{j=1}^k (1-2a_j)3^{E_j}.
```

Equivalently, writing

```math
P(a)=\sum_{j:a_j=0}3^{E_j},
\qquad
N(a)=\sum_{j:a_j=1}3^{E_j},
```

we have the exact decomposition

```math
H(a)=\frac{P(a)-N(a)}{3}.
```

Thus high rooted $\rho$ in a fixed row means $H$ is very negative, i.e. the
exponentially weighted one-occupation dominates the zero-occupation.

Let

```math
M(a)=\max_{1\le j\le k}E_j.
```

The immediate deterministic bound is

```math
|H(a)|\le\frac{k}{3}3^{M(a)}.
```

Therefore

```math
H(a)\le -T
\quad\Longrightarrow\quad
M(a)\ge \log_3\frac{3T}{k}.
```

Since $p_j$ is hypergeometric with parameters $(k,r,j)$,

```math
\Pr(H\le -T)
\le
\Pr\left(M\ge \log_3\frac{3T}{k}\right)
\le
\sum_{j=1}^k
\Pr\left(
\operatorname{Hyp}(k,r,j)
\ge
j\log_3 2+\log_3\frac{3T}{k}
\right).
```

This is a first rigorous but probably crude theorem.  Plugging in
Chvatal/Hoeffding/Serfling hypergeometric tails gives explicit upper bounds
for fixed-row high-$\rho$ lower-tail mass.  It will not explain divisibility,
but it can quantify rarity of high numerator geometry inside one row.

The sharper conjectural version should replace the union bound by a boundary
crossing estimate for the hypergeometric bridge:

```text
large negative H is governed by positive excursions of E_j above a line,
weighted by the one-occupation inside those excursions.
```

This would connect the fixed-row tail to rational ballot / Catalan path counts
and explains why the Christoffel endpoint sits at the extreme frontier.  The
next useful experiment is to compare the crude hypergeometric-union bound with
sampled lower-tail frequencies and with exact small-row enumeration.

The first exact small-row comparison confirms that the maximum-excursion
necessary condition is very loose:

```text
row (16,10), T=10:  P(H<=-T)=0.0124, necessary M-event=0.5750
row (20,13), T=10:  P(H<=-T)=0.1007, necessary M-event=0.8403
row (24,15), T=100: P(H<=-T)=3.67e-5, necessary M-event=0.0503
```

So the usable theorem cannot stop at "large prefix maximum is necessary."
It must include signed occupation inside the high excursion:

```math
H=\frac13(P-N).
```

Large positive prefix excursions are common compared with truly negative $H$.
The rare event is a positive prefix excursion whose exponentially weighted
one-occupation is not cancelled by nearby zero-occupation.  This is the refined
theorem target.

## Bridge-Frontier Probe

The first Hercher-facing probe is now:

```bash
uv run python tools/probe_rho_bridge_frontier.py --row 24,15 --top 10
uv run python tools/probe_rho_bridge_frontier.py --row 65,41 --samples 5000 --top 20
```

It ranks fixed-row necklaces by cyclic $\rho_{\min}$ and computes the bridge
metrics on active roots attaining $\rho_{\min}$.

The separation is strong in exact small rows:

```text
row (20,12), exact 6310 necklaces:
  all:       rho_min/AB median 0.486, H median -0.40, log2 max wt median -2.42
  top 10:    rho_min/AB median 0.899, H median -1.03, log2 max wt median -1.92
  bottom 10: rho_min/AB median 0.226, H median -0.01, log2 max wt median -2.58

row (24,15), exact 54484 necklaces:
  all:       rho_min/AB median 0.493, H median -0.83, log2 max wt median -2.00
  top 10:    rho_min/AB median 0.933, H median -1.88, log2 max wt median -1.66
  bottom 10: rho_min/AB median 0.242, H median -0.24, log2 max wt median -2.40
```

And it persists in sampled larger rows:

```text
row (65,41), 5000 sampled necklaces:
  all:    rho_min/AB median 0.282, H median -1.53, log2 max wt median -2.00
  top 20: rho_min/AB median 0.604, H median -3.64, log2 max wt median -1.65
```

The Hercher-facing block metrics also compress in the high-$\rho_{\min}$
frontier.  In row `(65,41)`, the sampled top 20 have local-minimum count
`14/18/21`, max one-run `4/5/8`, max zero-run `2/3/5`, and largest block-term
share `0.105/0.131/0.157`.  The bottom 20 have largest block-term share
`0.753/0.841/0.959` and much longer runs.

This is the strongest current experimental signal:

```text
high rho_min => active-root bridge H is strongly negative
             => max exponential prefix weight is elevated
             => cyclic block structure is distributed rather than concentrated
```

So the plausible exclusion route has sharpened.  The high frontier appears to
force many distributed local blocks and suppress dominant run-block terms.  A
Hercher/Simons contradiction would likely come from showing that an integer
$m$-cycle in the same row needs a block concentration, spacing, or local-minimum
profile incompatible with this distributed bridge frontier.

The theorem shape to pursue is now:

```text
If rho_min is within theta of the Christoffel/Knight high-cycle frontier, then
every active root has H below a threshold and max exponential prefix weight
above a threshold; consequently the cyclic run-pair profile has many
distributed local-minimum blocks and bounded largest block contribution.
```

This is still a numerator-geometry theorem.  The integer-cycle payoff would be
conditional on a separate admissibility theorem that says positive integer
$m$-cycles of a given row require block concentration or run profiles outside
that high-frontier class.

## Current Status

The broad fixed-row signal search is no longer the right framing.  The useful
object is the exact bridge functional

```math
H(a)
=
\frac13\sum_{j=1}^k (1-2a_j)3^{p_j-j\log_3 2}.
```

The current structure map is:

```text
global fair cascade:
  right tail mostly zero-count large deviations

fixed row:
  zero count fixed;
  high rooted/cyclic rho = negative active-root H;
  negative H = signed exponential-prefix occupation event;
  high rho_min frontier = distributed cyclic run-pair structure
```

The active question is now anomaly-resistant implication, not another average
cohort comparison:

```text
high rho_min
  => active-root H strongly negative
  => elevated exponential prefix weights
  => many distributed local blocks / bounded largest block contribution
```

The next experiments should search for counterexamples to each arrow:

- high $\rho_{\min}$ words with weakly negative $H$;
- high $\rho_{\min}$ words with ordinary max exponential prefix weight;
- high $\rho_{\min}$ words with low local-minimum count or dominant block-term
  concentration;
- low or medium $\rho_{\min}$ words that mimic all bridge-frontier metrics.

If those anomalies are absent or rare under targeted sampling, the theorem
target becomes a high-frontier structural theorem.  If they are common, the
bridge functional remains useful $\rho$ theory but is probably too weak for
Hercher/integer-cycle pressure.

First targeted anomaly scan:

```text
rows: (65,41), (100,63), (149,94)
sample: 1500 necklaces per row
frontier: top 1% by rho_min/AB
```

Results:

```text
row (65,41):
  all med rho/H/share/m = 0.282 / -1.53 / 0.293 / 15
  top med rho/H/share/m = 0.559 / -3.35 / 0.138 / 17
  top high-share anomalies: 0
  top low-m anomalies: 3
  below-median-rho bridge mimics: 0

row (100,63):
  all med rho/H/share/m = 0.198 / -1.58 / 0.268 / 23
  top med rho/H/share/m = 0.441 / -3.92 / 0.115 / 25
  top high-share anomalies: 0
  top low-m anomalies: 2
  below-median-rho bridge mimics: 0

row (149,94):
  all med rho/H/share/m = 0.146 / -1.86 / 0.252 / 35
  top med rho/H/share/m = 0.356 / -5.02 / 0.105 / 36
  top high-share anomalies: 0
  top low-m anomalies: 2
  below-median-rho bridge mimics: 0
```

This refines the structure map:

- **Strong signal:** high $\rho_{\min}$ requires very negative active-root $H$.
- **Strong signal:** high $\rho_{\min}$ suppresses largest block-term share.
- **Stronger dispersion signal:** high $\rho_{\min}$ raises the effective
  number of block contributions and suppresses the top-two block share.
- **Weaker signal:** high $\rho_{\min}$ tends to have many local minima, but
  top-frontier words can sit below the row median local-minimum count.
- **Useful negative:** in these samples, below-median $\rho_{\min}$ words do not
  mimic the top-frontier active-root $H$ threshold.

So the sharpest experimental implication is not "high frontier forces many
local minima."  It is:

```text
high rho_min forces distributed block contribution and negative active-root
exponential bridge H.
```

That is a better Hercher-facing target because largest-block contribution is a
weighted structural constraint, whereas local-minimum count alone is too crude.

The richer block-dispersion metrics make this sharper.  In row `(24,15)`:

```text
all 54484 necklaces:
  top share median 0.405
  top-two share median 0.652
  effective block terms median 3.7

top 8 rho_min:
  top share 0.148/0.171/0.205
  top-two share 0.289/0.329/0.363
  effective block terms 6.7/7.2/8.3

bottom 8 rho_min:
  top share 0.987/0.993/1.000
  top-two share 0.995/1.000/1.000
  effective block terms 1.0/1.0/1.0
```

So "distributed block contribution" should probably be formalized through an
effective-number or top-$k$ share bound, not only through the maximum share.

## Candidate Theorem v0

The strongest simple statement suggested by exact small positive rows is a
high-frontier implication at about the `0.9` level of the AB/Christoffel
frontier.

Let

```math
R(b)=\frac{\rho_{\min}(b)}{\rho_{\min}(b_{\text{AB}})}
```

in a fixed positive row, and let $S(b)$ be the largest Hercher run-block
contribution as a share of the total cyclic numerator.  Let $H_*(b)$ be the
minimum active-root bridge value among roots attaining $\rho_{\min}(b)$.

**Candidate v0.**  In near-critical positive rows, if

```math
R(b)\ge 0.9,
```

then

```math
S(b)\le\frac13
```

and

```math
H_*(b)\le -1.
```

This is intentionally not yet stated as a universal theorem.  It is a
calibrated high-frontier test.

Exact checked rows:

```text
row (16,10), 504 necklaces:
  R>=0.9 count 5
  max S 0.328
  max H_* -1.130
  min local minima 5

row (20,12), 6310 necklaces:
  R>=0.9 count 4
  max S 0.240
  max H_* -1.036
  min local minima 6

row (24,15), 54484 necklaces:
  R>=0.9 count 20
  max S 0.213
  max H_* -1.799
  min local minima 7
```

Moderate thresholds show why the theorem should start near the high frontier,
not across the whole upper half of the row:

```text
row (16,10), R>=0.8: max S 0.386
row (20,12), R>=0.8: max S 0.321
row (24,15), R>=0.8: max S 0.268
```

So the `$S\le1/3$` block-dispersion statement is false at `R>=0.8` in the
smallest checked row, but survives at `R>=0.9` in all checked rows.

This candidate has the right shape for a proof program:

```text
near-Christoffel rho_min frontier
  => active-root bridge occupation imbalance
  => no dominant Hercher block contribution
```

The local-minimum count trend is real but weaker.  The exact rows show
increasing minimum local-minimum counts in the `R>=0.9` cohort, but the
targeted larger-row samples already found top-frontier words with
local-minimum count below the row median.  Therefore local-minimum count should
be treated as a corollary or heuristic, not the main theorem variable.

The next computational step should optimize exact high-frontier testing for
larger rows.  The naive exact row `(28,17)` scan is too slow with current
rotation-level numerator evaluation.  A better probe should generate only the
near-Christoffel neighborhood or use fast rotation recurrences, then test
whether the `R>=0.9 => S<=1/3, H_*<=-1` thresholds survive.

## Higher-Row Sampling Update

A follow-up sampled scan pushed the same diagnostics into larger
near-critical rows.  The command is:

```bash
uv run python tools/probe_rho_bridge_frontier.py \
  --row 100,63 --samples 1500 --top 10 --anomaly-report
```

Representative results:

```text
row (65,41), 1500 samples:
  all med rho/H/share/top2/eff/m = 0.285 / -1.54 / 0.292 / 0.478 / 6.1 / 15
  top 1% med rho/H/share/top2/eff/m = 0.599 / -3.61 / 0.133 / 0.244 / 12.9 / 18
  top high-share anomalies: 0
  top low-m anomalies: 1
  below-median-rho bridge mimics: 0

row (100,63), 1500 samples:
  all med rho/H/share/top2/eff/m = 0.203 / -1.62 / 0.268 / 0.433 / 7.1 / 24
  top 1% med rho/H/share/top2/eff/m = 0.456 / -4.06 / 0.119 / 0.217 / 14.3 / 26
  top high-share anomalies: 0
  top low-m anomalies: 1
  below-median-rho bridge mimics: 0

row (149,94), 1200 samples:
  all med rho/H/share/top2/eff/m = 0.147 / -1.88 / 0.250 / 0.409 / 7.9 / 35
  top 1% med rho/H/share/top2/eff/m = 0.368 / -5.20 / 0.101 / 0.178 / 20.7 / 38.5
  top high-share anomalies: 0
  top low-m anomalies: 2
  below-median-rho bridge mimics: 0

row (233,147), 800 samples:
  all med rho/H/share/top2/eff/m = 0.104 / -2.12 / 0.229 / 0.374 / 9.1 / 54.5
  top 1% med rho/H/share/top2/eff/m = 0.246 / -5.45 / 0.093 / 0.175 / 23.2 / 57
  top high-share anomalies: 0
  top low-m anomalies: 3
  below-median-rho bridge mimics: 0
```

An independent open-ended sampling pass reached the same conclusion at a
coarser top-5% level.  Its strongest non-tautological separator was Hercher
term diffuseness:

```text
median largest block share in top/middle/bottom 5%:
  row (40,25):   0.193 / 0.337 / 0.711
  row (65,41):   0.159 / 0.318 / 0.666
  row (100,63):  0.137 / 0.264 / 0.643
  row (160,101): 0.118 / 0.261 / 0.600
```

The same pass found many top-5% words with local-minimum count at or below the
row median, but no top-5% words with above-median largest block share in those
samples.  That strengthens the current working conclusion:

```text
block diffuseness is the candidate structural feature;
local-minimum count, max runs, and inversion fraction are useful but lossy
proxies.
```

This does not yet give a divisibility or cycle-exclusion theorem.  It gives a
more precise structural target: high cyclic $\rho_{\min}$ appears to require a
distributed Hercher block mass profile together with a very negative active
exponential-bridge coordinate.  The next useful computation is not larger
blind sampling, but a faster frontier-focused search for counterexamples to
top-share and effective-term thresholds.

## Frontier-Focused Shell Search

The random scan is not the right adversary for a high-frontier theorem.  A more
focused counterexample search samples or enumerates swap shells around the
AB/Christoffel word:

```bash
uv run python tools/probe_rho_bridge_frontier.py \
  --row 65,41 --ab-shell-radius 3 --samples 5000 \
  --threshold 0.9 --anomaly-report
```

Here the radius is the number of one/zero swaps away from the AB word before
canonicalizing the necklace.  This searches the local high-frontier
neighborhood much more efficiently than blind fixed-row sampling.

The first shell results strengthen the block-diffuseness picture and suggest a
better scale-invariant feature:

```text
row (28,17), exact radius <= 2 shell, 5240 necklaces:
  R >= 0.9 count 111
  top share range 0.133/0.171/0.224
  m*top-share range 1.37/1.68/2.20
  eff/m range 0.77/0.87/0.93
  weakest H -1.41

row (28,17), exact radius <= 3 shell, 61800 necklaces:
  R >= 0.9 count 173
  top share range 0.133/0.174/0.227
  m*top-share range 1.37/1.71/2.20
  eff/m range 0.77/0.86/0.93
  weakest H -1.41

row (40,25), exact radius <= 2 shell, 6376 necklaces:
  R >= 0.9 count 95
  top share range 0.094/0.104/0.131
  m*top-share range 1.30/1.47/1.82
  eff/m range 0.85/0.90/0.94
  weakest H -3.05

row (65,41), sampled radius <= 3 shell, 5000 necklaces:
  R >= 0.9 count 182
  top share range 0.056/0.070/0.096
  m*top-share range 1.30/1.60/2.21
  eff/m range 0.84/0.90/0.93
  weakest H -5.60

row (100,63), sampled radius <= 3 shell, 3000 necklaces:
  R >= 0.9 count 171
  top share range 0.037/0.043/0.059
  m*top-share range 1.34/1.55/2.09
  eff/m range 0.85/0.90/0.93
  weakest H -8.35
```

The useful refinement is that largest block share should be normalized by the
number of local block terms $m$.  The high frontier is not merely low-share
because rows are longer; it is close to uniformly distributed over the
available block terms:

```text
high frontier: largest block term is about <= 2.2 / m,
               effective term count is about >= 0.77 m in these checks.
```

This gives a sharper working theorem than the earlier `$S\le1/3$` statement.
For near-critical positive rows and near the AB/Christoffel frontier, test:

```text
R(b) >= 0.9
  => m(b) S(b) <= C
  and effective_terms(b) >= c m(b),
```

with experimental constants around $C=2.25$ and $c=0.75$ in the current shell
checks.  This is still empirical and local to the tested frontier shells, but
it is more structural than a raw share bound.  It says high $\rho_{\min}$
requires an almost-equidistributed Hercher block contribution profile.

The best next probe is adversarial: search for high-`R` words maximizing
`m * top_share` and minimizing `effective_terms / m`, rather than merely
ranking by $\rho_{\min}$.  A counterexample there would be genuinely
informative; another failure to find one would make the equidistribution
formulation the main theorem candidate.

## Adversarial Diffuseness Search

The adversarial report now separates the high frontier from the near-miss band:

```bash
uv run python tools/probe_rho_bridge_frontier.py \
  --row 100,63 --ab-shell-radius 5 --samples 6000 \
  --threshold 0.9 --near-threshold 0.8 --adversarial-report
```

The important point is not just that high-$R$ words are diffuse.  The
concentration worsens almost immediately below the high-frontier threshold.

```text
row (28,17), exact radius <= 3 shell:
  R >= 0.9:
    m*top-share range 1.34/1.70/2.27
    eff/m range 0.75/0.87/0.94
  0.8 <= R < 0.9:
    m*top-share range 1.22/1.70/2.58
    eff/m range 0.67/0.84/0.95

row (40,25), exact radius <= 2 shell:
  R >= 0.9:
    m*top-share range 1.30/1.47/1.82
    eff/m range 0.85/0.90/0.94
  0.8 <= R < 0.9:
    m*top-share range 1.28/1.59/2.19
    eff/m range 0.76/0.86/0.94

row (65,41), sampled radius <= 5 shell:
  R >= 0.9:
    m*top-share range 1.26/1.62/2.21
    eff/m range 0.83/0.90/0.94
  0.8 <= R < 0.9:
    m*top-share range 1.39/1.91/2.46
    eff/m range 0.74/0.83/0.92

row (100,63), sampled radius <= 5 shell:
  R >= 0.9:
    m*top-share range 1.34/1.58/2.10
    eff/m range 0.85/0.89/0.93
  0.8 <= R < 0.9:
    m*top-share range 1.43/1.87/2.46
    eff/m range 0.75/0.83/0.93
```

This suggests a transition rather than a smooth monotone trend: near-frontier
words are already diffuse, but the `R >= 0.9` band appears to impose a tighter
quasi-equidistribution constraint on Hercher block contributions.

## Possible Orderings of $R$

There is an exact but partly tautological ordering.  In a fixed row, after
choosing an active root attaining cyclic $\rho_{\min}$, the recurrence gives

```math
F(a)=B(5+H(a)),
```

where $B$ is constant on the row.  Since

```math
\rho=2^{n+3}-3^uF,
```

ordering by $R=\rho_{\min}/\rho_{\min,\text{AB}}$ is exactly the reverse order
of the active-root bridge coordinate $H_*$.  Thus:

```text
higher R  <=>  more negative active H_*
```

This is useful for analysis but not yet a structural explanation, because
$H_*$ is just the recurrence coordinate for the same numerator.

The non-tautological candidate is a partial order built from local moves and
block diffuseness:

1. **Local-ladder order.**  If the local-ladder conjecture is true, adjacent
   balancing transfers define a directed graph on fixed-row necklaces, and
   every directed edge increases $R$.  The AB/Christoffel word is the terminal
   maximum.  This is the cleanest possible structural order, but it still rests
   on the unfinished local-ladder theorem.
2. **Shell order.**  Swap distance from the AB word is a coarse rank proxy.
   Smaller shell radius tends to support larger $R$, but it is not a total
   order: words in the same shell vary widely, and shell distance alone cannot
   explain the adversarial concentration bands.
3. **Block-majorization order.**  Sort the Hercher block contribution shares.
   A more concentrated share vector, in the majorization sense, appears to push
   away from the high frontier.  The data supports this only as a filtered
   statement near the AB shell, not as a global theorem yet.
4. **Lexicographic working order.**  For experiments, the most useful ranking
   currently looks like:

```text
primary:   active H_* more negative
secondary: lower m*top-share
tertiary:  higher effective_terms/m
quaternary: smaller local perturbation/shell distance from AB
```

The promising theorem shape is therefore an order-filter statement rather than
a pure scalar monotonicity theorem:

```text
High-R upper filter near the Christoffel endpoint
  is contained in a block-diffuse cone:
    m S <= C,  effective_terms/m >= c.
```

This is weaker than proving block-majorization monotonically orders $R$, but it
matches the evidence and is plausibly provable from the recurrence plus
near-Christoffel structure.

## Majorization Probe

A direct test of the strongest possible block-share ordering is negative.  Sort
the Hercher block contribution shares for two words.  If one sorted share vector
majorizes the other, it is more concentrated.  The hoped-for monotonicity would
be:

```text
more concentrated block shares => lower R.
```

This is directionally true but false as a theorem-level order.  Sampled pair
comparisons inside the `R >= 0.8` shell cohorts found:

```text
row (28,17), exact radius <= 3 shell:
  cohort records 1890
  sampled pairs 20000
  strict comparable pairs 11801
  majorization agrees with lower/equal R: 69.5%
  violations: 3594

row (40,25), exact radius <= 2 shell:
  cohort records 507
  sampled pairs 20000
  strict comparable pairs 12505
  majorization agrees with lower/equal R: 75.4%
  violations: 3074

row (65,41), sampled radius <= 5 shell:
  cohort records 507
  sampled pairs 25000
  strict comparable pairs 14466
  majorization agrees with lower/equal R: 86.6%
  violations: 1932

row (100,63), sampled radius <= 5 shell:
  cohort records 459
  sampled pairs 25000
  strict comparable pairs 12694
  majorization agrees with lower/equal R: 89.7%
  violations: 1311
```

The trend improves with row size, but the violations are real.  Therefore the
correct theorem shape is not:

```text
block-share majorization orders R.
```

The surviving target is a one-sided filter:

```text
if R is very high, then the block-share profile must lie inside a diffuse cone.
```

This distinction matters.  A monotone majorization theorem would classify the
whole row.  The data only supports a high-frontier exclusion theorem: high
$R$ forbids strongly concentrated block mass, while moderate $R$ can have many
incomparable and locally reversed block profiles.

## Existing Theory With Current Use

The outside theory gives tools, but not a plug-in Collatz theorem.

1. **Balanced words and majorization.**  Jenkinson's "Balanced Words and
   Majorization" proves that for fixed-slope binary word orbits, the balanced
   orbit is extremal in a majorization poset and minimizes several dispersion
   measures.  This is directly relevant vocabulary: our AB/Christoffel endpoint
   is balanced, and the local-ladder direction is a Collatz-specific analogue of
   ascent toward that balanced orbit.  But our majorization probe shows the
   Hercher block-share vector is not itself a monotone order for $R$.
   <https://webspace.maths.qmul.ac.uk/o.m.jenkinson/bal3.pdf>

2. **Sampling without replacement / multislice concentration.**  A fixed row is
   exactly a two-slice of the hypercube.  Sambale and Sinulis give
   concentration inequalities on the multislice, including bounded-difference
   and higher-order polynomial inequalities.  This may help bound ordinary
   fixed-row fluctuations or prefix-excursion events, especially for random
   row samples.  It is less likely to explain the extremal Christoffel
   neighborhood by itself.
   <https://link.springer.com/article/10.1007/s10959-021-01139-9>

3. **Weighted sampling without replacement.**  Ben-Hamou, Peres, and Salez
   transfer Chernoff-type bounds to sampling without replacement and give
   sub-Gaussian concentration for weighted sums.  This is relevant because our
   recurrence coordinate is a signed exponentially weighted fixed-row sum.
   The obstacle is that the weights are path-dependent through the prefix
   itself, not fixed external weights.
   <https://arxiv.org/abs/1603.06556>

4. **Exponential functionals of random walks.**  Xu's work on exponential
   functionals of random walks emphasizes that tails are governed by path
   extrema, local minima, and endpoint interaction.  That aligns strongly with
   the recurrence form of $H$.  The difference is that our object is finite,
   signed, cyclically minimized, and conditioned to a fixed endpoint.
   <https://arxiv.org/abs/2201.02975>

Current practical takeaway:

```text
Use balanced-word/majorization theory for the endpoint and local order.
Use multislice / sampling-without-replacement concentration for random fixed-row
tail bounds.
Use exponential-functional theory to frame why extrema and prefix excursions
control H.
Do not expect any of these to directly prove the block-diffuse frontier theorem
without a Collatz-specific bridge through Hercher block terms.
```

The best proof route currently looks like:

```text
local-ladder / near-Christoffel structure
  => controlled prefix-excursion envelope
  => Hercher block terms cannot concentrate
  => high-R diffuse-cone theorem.
```

## Refined Coordinate and Possible Limiting Order

The current $R$ coordinate is useful, but it is worth asking whether it should
be replaced by a sharper frontier coordinate.  Three candidates were compared:

```text
R = rho_min / rho_min_AB
-log10(1 - R)
H_* / H_{*,AB}
```

On fixed rows, $R$ and normalized active bridge score $H_* / H_{*,AB}$ carry
the same rank information because $\rho$ and $H$ are affinely related after
fixing the row.  The logarithmic defect has the same Spearman correlations but
poor Pearson correlations in shell data because the AB endpoint is singular.
So the current practical conclusion is:

```text
Use R for reporting and thresholds.
Use H_* / H_{*,AB} when proving from the recurrence.
Do not use -log(1-R) as the main coordinate except for endpoint asymptotics.
```

Score correlations in AB-shell data:

```text
row (40,25), exact radius <= 2:
  R vs m*share Spearman -0.915
  R vs m*top2 Spearman -0.901
  R vs eff/m Spearman  0.911

row (65,41), sampled radius <= 5:
  R vs m*share Spearman -0.927
  R vs m*top2 Spearman -0.935
  R vs eff/m Spearman  0.937

row (100,63), sampled radius <= 5:
  R vs m*share Spearman -0.948
  R vs m*top2 Spearman -0.959
  R vs eff/m Spearman  0.924
```

This supports the idea that block diffuseness becomes a better ordering proxy
as rows grow.

The high-frontier majorization probe gives the same message.  Restricting to
`R >= 0.9`:

```text
row (40,25):
  strict comparable pairs 2928
  majorization agrees with lower/equal R: 78.3%
  violations: 636

row (65,41):
  strict comparable pairs 9267
  majorization agrees with lower/equal R: 84.3%
  violations: 1456

row (100,63):
  strict comparable pairs 10156
  majorization agrees with lower/equal R: 85.7%
  violations: 1451
```

There may therefore be a limiting majorization phenomenon:

```text
as row size grows near the Christoffel frontier,
block-share majorization becomes increasingly aligned with R.
```

But the finite data still rules out a clean finite monotonicity theorem.  The
best current statement is:

```text
finite theorem target:
  high R implies membership in a diffuse cone;

possible asymptotic theorem target:
  within near-frontier shells, the probability/rate of majorization inversions
  decays with row size or shell scale.
```

This latter statement would be genuinely interesting if it holds.  It would
say that the Hercher block-share geometry does not fully order finite rows, but
does become an asymptotic order parameter for the high-$\rho$ frontier.

## Proof Readiness and Local-Move Probe

We are not yet ready for a direct proof attempt of the diffuse-cone lemma in
its current form.  We are ready to formalize the proof architecture and isolate
the missing bridge.

The tempting finite lemma would be local:

```text
every adjacent move that increases R also improves block diffuseness.
```

That is false.  A local adjacent-swap probe inside AB shells found that most
strictly $R$-increasing edges improve both $mS$ and effective-term ratio, but
there are explicit exceptions:

```text
row (24,15), radius <= 2 shell:
  strict R-increasing edges: 1971
  improving both diffuseness metrics: 1437 (72.9%)
  delta m*share range -1.224 / -0.091 / 0.832

row (40,25), radius <= 2 shell:
  strict R-increasing edges: 6904
  improving both diffuseness metrics: 5717 (82.8%)
  delta m*share range -1.747 / -0.063 / 0.553

row (65,41), sampled radius <= 4 shell:
  strict R-increasing edges: 1325
  improving both diffuseness metrics: 973 (73.4%)
  delta m*share range -1.764 / -0.032 / 0.823
```

So the local monotonicity proof route is blocked.  This is useful: it means the
right statement is not an edge theorem but an upper-filter or barrier theorem.

Current proof architecture:

```text
1. Fixed row converts rho-ordering to active H-ordering.
   This part is exact.

2. Local-ladder / Christoffel structure should identify the high-R shell as a
   near-balanced upper filter.
   This still depends on the unfinished local-ladder theorem or a weaker
   near-frontier substitute.

3. Near-balanced upper filters appear to force Hercher block contributions to
   be distributed:
       mS <= C,  effective_terms/m >= c.
   This is the missing diffuse-cone lemma.

4. Edge-level monotonicity is false, so the diffuse-cone lemma must use a
   global obstruction: a word with dominant block mass cannot remain in the
   high-R upper filter after all rotations/active roots are considered.
```

A plausible formal lemma target is therefore:

```text
Diffuse-Cone Lemma, finite-filter version.
Fix a near-critical positive row.  For words in a controlled AB/Christoffel
neighborhood, if H_* <= theta H_{*,AB} (equivalently R >= theta_R),
then the sorted Hercher block-share vector lies in a diffuse cone:
    mS <= C(theta),  effective_terms/m >= c(theta).
```

The possible asymptotic strengthening is:

```text
As n -> infinity along near-critical rows and fixed shell scale,
the constants C(theta) and c(theta) stabilize, and majorization inversions
inside the high-R filter have vanishing frequency.
```

This is now the cleanest route.  More probing should focus on the global
barrier:

```text
Can a word with mS above the observed high-frontier ceiling ever satisfy
R >= 0.9?
```

If counterexamples do not appear under adversarial generation, this becomes
the lemma to attempt.

## Neighborhood Hypothesis Probe

The refined diffuse-cone statement needs a neighborhood hypothesis.  Three
candidates were tested:

1. **AB shell distance:** minimum cyclic Hamming distance from the AB word,
   divided by two.
2. **Local ascent depth:** exact shortest monotone $\rho_{\min}$-increasing
   adjacent-swap distance to the top, where exact enumeration is feasible.
3. **Near-Christoffel proxy:** cyclic interval discrepancy, with max run
   lengths as weaker companion proxies.

The probe uses a base diffuse gate

```text
effective_terms/m > 0.85
and top2_scaled <= 3.4
```

then asks which neighborhood condition best improves precision/recall for
`R >= 0.9`.

```text
row (20,12), exact full row:
  base diffuse gate: precision 0.005, recall 1.000
  AB shell distance <= 1.5: precision 0.375, recall 0.750, F1 0.500
  discrepancy <= 1.5:       precision 1.000, recall 0.250, F1 0.400
  local ascent <= 1.5:      precision 0.750, recall 0.750, F1 0.750

row (24,15), exact full row:
  base diffuse gate: precision 0.007, recall 0.950
  AB shell distance <= 1.5: precision 0.538, recall 0.350, F1 0.424
  discrepancy <= 2.5:       precision 0.061, recall 0.800, F1 0.113
  local ascent <= 2.5:      precision 0.459, recall 0.850, F1 0.596

row (40,25), exact radius <= 2 shell:
  base diffuse gate: precision 0.232, recall 1.000
  AB shell distance <= 1.5: precision 0.588, recall 0.105, F1 0.179
  discrepancy <= 2.5:       precision 0.463, recall 0.463, F1 0.463
  max zero-run <= 2.5:      precision 0.301, recall 0.884, F1 0.449

row (65,41), sampled radius <= 5 shell:
  base diffuse gate: precision 0.630, recall 0.896
  AB shell distance <= 2.5: precision 0.716, recall 0.873, F1 0.786
  discrepancy <= 3.5:       precision 0.651, recall 0.884, F1 0.750

row (100,63), sampled radius <= 5 shell:
  base diffuse gate: precision 0.786, recall 0.882
  AB shell distance <= 2.5: precision 0.812, recall 0.877, F1 0.843
  discrepancy <= 4.5:       precision 0.793, recall 0.882, F1 0.835
```

Interpretation:

```text
best conceptual hypothesis:
  local ascent depth to the Christoffel/top word.

best practical large-row proxy:
  AB shell distance, with cyclic discrepancy close behind.

too weak alone:
  run-length proxies.
```

So the current best theorem statement should use local-ladder/ascent depth if
we are willing to assume or prove local-ladder structure.  For computational
and asymptotic probes, AB shell distance is the sharper operational
neighborhood.  Cyclic discrepancy is attractive because it is more canonical
and Christoffel-theoretic, but in small exact rows it is too broad unless
combined with the diffuse gate.

Refined theorem target:

```text
For near-critical positive rows, inside a bounded local-ladder depth
neighborhood of the Christoffel/AB word, high R is equivalent up to constants
to a diffuse Hercher block profile:
  effective_terms/m high,
  entropy high,
  top2_scaled bounded.
```

A weaker probe-level version replaces local-ladder depth by AB shell distance
or cyclic discrepancy.

## Target Hierarchy

"Assume or prove local ladder" should not mean the whole project is blocked on
the full local-ladder theorem.  There are three levels:

1. **Full local-ladder theorem.**  Every non-Christoffel fixed-row necklace has
   a monotone adjacent move that increases $\rho_{\min}$, with the
   Christoffel/AB word as the endpoint.  This is the strongest structural
   theorem and would give the cleanest neighborhood coordinate, but it remains
   the hardest proof target.
2. **Near-frontier substitute.**  Only prove that high-$R$ words lie within a
   bounded local-ascent depth or bounded defect neighborhood of the
   Christoffel/AB word.  This is much weaker than full local ladder and is more
   directly aligned with high-cycle applications.
3. **Finite-defect/shell theorem.**  Fix a small AB swap-shell radius or
   local-defect family and prove the diffuse-cone implication inside that
   family.  This is the most tractable current proof target because it turns
   the problem into perturbation analysis around the known Christoffel
   endpoint.

The best current target is level 3, with level 2 as the next bridge:

```text
Finite-shell diffuse-cone theorem.
Fix a near-critical row and a fixed defect radius s.  For words in the
radius-s AB shell, if R >= theta then:
  effective_terms/m >= c_s(theta),
  block entropy >= h_s(theta),
  top2_scaled <= C_s(theta).
```

Why this target is the best tradeoff:

- **Maximal enough:** it captures the experimentally relevant high-frontier
  region around the Christoffel endpoint.
- **Testable:** shell generation is cheap compared with full-row enumeration,
  and adversarial searches can try to violate the constants.
- **More provable:** fixed-radius defects can be classified by finite local
  patterns and analyzed as perturbations of the balanced word, avoiding the
  global local-ladder crux at first.

The next refinement tests should focus on:

```text
1. Fixed shell radius s, increasing rows:
   do c_s(theta), h_s(theta), and C_s(theta) stabilize?

2. Fixed row, increasing shell radius:
   at what radius do counterexamples to the current constants first appear?

3. Defect-pattern classes:
   group shell words by the relative locations of moved 1s and 0s from AB;
   identify which defect classes produce the worst high-R diffuse constants.

4. Near-frontier bridge:
   test whether R >= theta implies bounded shell radius/ascent depth for
   theta close enough to 1, or whether shell radius must grow slowly with row
   size.
```

If these tests show stable finite-defect constants, the proof program becomes:

```text
Christoffel endpoint formula
  + finite defect expansion
  + Hercher block-share perturbation bounds
  => finite-shell diffuse-cone theorem.
```

That would not finish the global high-cycle problem, but it would give a real,
provable neighborhood theorem and a platform for later extending from fixed
defect shells to broader local-ladder upper filters.

## Assuming Local Ladder

For the current thread, we now operate as if the local-ladder theorem is true.
That changes the role of the neighborhood hypothesis:

```text
local ascent depth is the conceptual coordinate;
AB shell distance and cyclic discrepancy are computational proxies.
```

Local ladder, if true, supports the present work in three ways:

1. It makes the Christoffel/AB word the ordered top endpoint of the row.
2. It turns "near the high frontier" into "small local-ascent depth from the
   endpoint" rather than an ad hoc shell condition.
3. It lets finite AB shell/defect theorems be interpreted as first layers of a
   larger ascent filtration.

It does **not** by itself prove block diffuseness.  The new crux remains:

```text
small ascent depth + high R
  => diffuse Hercher block contribution profile.
```

So if local ladder is assumed true, the best target is:

```text
Local-Ladder Filter Theorem, finite-depth version.
In a near-critical positive row, among words of ascent depth <= d from the
Christoffel/AB endpoint, R >= theta forces:
  effective_terms/m >= c_d(theta),
  entropy >= h_d(theta),
  top2_scaled <= C_d(theta).
```

The shell probes are evidence for the `d=small` layers of this theorem.

## Four-Step Probe, First Pass

The first bounded pass of the four-step program gives:

1. **Fixed shell radius, increasing row.**  In sampled radius-5 shells, the
   high-$R$ constants are stable:

```text
row (65,41), threshold R >= 0.9:
  high-R eff/m 0.838/0.896/0.932
  high-R entropy 0.968/0.980/0.987
  high-R top1 scaled 1.30/1.61/2.21
  high-R top2 scaled 2.58/2.97/3.60

row (100,63), threshold R >= 0.9:
  high-R eff/m 0.850/0.890/0.927
  high-R entropy 0.973/0.981/0.988
  high-R top1 scaled 1.34/1.57/2.10
  high-R top2 scaled 2.65/3.00/4.00
```

2. **Increasing shell radius.**  In both sampled rows, high-$R$ words are
   already captured by very small observed AB distance:

```text
row (65,41), 4000 sampled radius<=5 shell:
  distance<=1: 86 high-R
  distance<=2: 99 high-R
  distance<=3: 101 high-R
  distance<=5: 101 high-R

row (100,63), 3000 sampled radius<=5 shell:
  distance<=1: 85 high-R
  distance<=2: 106 high-R
  distance<=5: 106 high-R
```

Adding farther shell samples mostly adds non-high words; it does not materially
change the high-frontier constants.

3. **Defect classes.**  The worst high-$R$ top2-scaled constants in row
   `(65,41)` come from sparse one- or two-swap defects with long cyclic gaps
   between moved sites:

```text
signature (swaps,min gap,max gap), worst high-R top2_scaled:
  (2,1,37): 3.858
  (2,1,47): 3.785
  (1,9,56): 3.598
  (1,7,58): 3.431
  (1,4,61): 3.410
```

This suggests the hard finite-defect cases are long-range separated defects
around the balanced word, not arbitrary local clumps.

4. **Near-frontier bridge.**  Under the local-ladder assumption, the empirical
   bridge is:

```text
R >= 0.9 appears to live in very small ascent/shell layers.
```

The next sharper test should replace raw AB shell distance by actual ascent
depth in exact rows and by a sampled/greedy ascent approximation in larger
rows.

## Greedy Ascent Approximation

Under the local-ladder assumption, a practical large-row approximation is:

```text
from a sampled word, repeatedly take the adjacent swap with largest rho_min
increase until no increase is available or a step cap is hit.
```

This is not a proof substitute for local ladder.  It is a way to estimate the
ascent coordinate in rows too large for full exact enumeration.

A small exact sanity check agrees with the local-ascent coordinate:

```text
row (16,10), threshold R >= 0.9:
  exact ascent gate:  precision 1.000, recall 0.600, F1 0.750
  greedy ascent gate: precision 1.000, recall 0.600, F1 0.750
  high-R greedy terminal AB: 5/5
```

A capped sampled check near the high frontier gives the same qualitative
picture:

```text
row (40,25), radius<=3 AB shell sample, threshold R >= 0.9:
  base diffuse gate: precision 0.353, recall 0.857
  AB shell gate: precision 0.556, recall 0.714, F1 0.625
  greedy ascent gate: precision 0.750, recall 0.857, F1 0.800
  high-R greedy terminal AB: 7/7
  high-R greedy depth: 0/4/4
```

This supports the working formulation:

```text
near-frontier high-R words are not merely close to AB in swap distance;
they lie shallow in the local-ladder ascent filtration.
```

The limitation is computational: naive greedy ascent becomes expensive quickly,
because each sampled word evaluates many adjacent neighbors across several
steps.  For larger rows, either keep the ascent cap small, use it only on
already-filtered high-$R$ candidates, or add a more specialized neighbor-value
cache before using it as a broad sampling statistic.

## Finite-Depth Filter Candidate

Working assumption:

```text
local ladder is true.
```

Then the natural theorem target is not merely an AB-shell statement.  It is a
finite-depth ascent filter:

```text
Fix theta < 1 and finite depth d.  In near-critical positive rows,
if a word has ascent depth <= d from the Christoffel/AB endpoint and
R >= theta, then its Hercher block profile is diffuse:

  effective_terms/m >= c_d(theta),
  entropy >= h_d(theta),
  top2_scaled <= C_d(theta).
```

The exact small-row evidence is:

```text
row (16,10), theta=0.9:
  all high-R words captured by depth 2
  high-R constants from depth 2 onward:
    min eff/m = 0.836
    min entropy = 0.944
    max top2_scaled = 3.036

row (20,12), theta=0.9:
  all high-R words captured by depth 2
  high-R constants from depth 2 onward:
    min eff/m = 0.871
    min entropy = 0.966
    max top2_scaled = 3.188

row (24,15), theta=0.9:
  18/20 high-R words captured by depth 2
  all high-R words captured by depth 3
  high-R constants from depth 3 onward:
    min eff/m = 0.807
    min entropy = 0.946
    max top2_scaled = 3.379
```

This suggests a concrete exploratory statement:

```text
For theta=0.9 and shallow local-ladder depth, the high-R frontier
appears to force bounded diffuse block profiles:

  exact rows through (24,15): top2_scaled <= 3.4, effective_terms/m >= 0.8
  sampled larger shells:     top2_scaled < 3.8, effective_terms/m >= 0.84
```

These constants should not be treated as theorem constants yet.  They are
working numerical targets for the next proof attempt or anomaly search.

High-$R$-only greedy ascent gives a cheaper larger-row check:

```text
row (65,41), radius<=5 shell sample, theta=0.9:
  high-R records: 39
  terminal AB within 12 greedy steps: 39/39
  depth range: 0/5/9
  top2_scaled range among high-R: 2.62/2.98/3.54

row (100,63), radius<=5 shell sample, theta=0.9:
  high-R records: 39
  terminal AB within 14 greedy steps: 36/39
  possibly capped away from AB: 2/39
  terminal R range: 0.991/1.000/1.000
  depth range: 0/9/14
  top2_scaled range among high-R: 2.70/2.98/3.73
```

Interpretation: high-$R$ words in sampled larger rows remain close to the top
under greedy ascent, but greedy ascent is not the theorem.  It can cap out, and
it may terminate at a non-AB top/near-top depending on path choices and the
exact local move graph.  The theorem target should therefore use the
local-ladder ascent filtration itself, with greedy ascent only as an
experimental proxy.

## Adversarial Counterexample Search

Broad sampling is too weak for theorem shaping.  The better stress test is:

```text
search directly for high-R words with bad Hercher block diffuseness.
```

The tool `tools/search_rho_filter_counterexamples.py` does this with a
frontier-constrained mutation beam.  It keeps `R >= theta` candidates ahead of
low-$R$ concentrated words, then checks the worst retained words by greedy
ascent.

First result: a fixed small `top2_scaled` bound is false.  The earlier
`top2_scaled <= 3.4` and even `top2_scaled < 3.8` hopes were artifacts of
limited sampling.

```text
row (65,41), theta=0.9, objective=top2:
  high-R retained: 45
  R range: 0.900/0.930/0.986
  eff/m range: 0.838/0.890/0.910
  top2_scaled range: 2.934/3.209/3.650
  worst candidates terminal AB: yes

row (100,63), theta=0.9, objective=top2:
  high-R retained: 100
  R range: 0.900/0.911/0.943
  eff/m range: 0.817/0.861/0.884
  top2_scaled range: 3.571/3.717/4.148
  worst candidates terminal AB: yes

row (120,76), theta=0.9, objective=top2:
  high-R retained: 100
  R range: 0.900/0.921/0.972
  eff/m range: 0.829/0.860/0.886
  top2_scaled range: 3.839/4.020/4.790
  worst candidates terminal AB: yes

row (160,101), theta=0.9, objective=top2:
  high-R retained: 90
  R range: 0.900/0.918/0.975
  eff/m range: 0.832/0.864/0.896
  top2_scaled range: 3.755/3.907/4.379
  worst candidates mostly terminal AB; one capped at terminal R=0.994
```

Second result: minimizing `effective_terms/m` gives the more stable theorem
candidate.  On row `(120,76)`, switching the objective to `min-eff` still did
not push below `0.826` while preserving `R >= 0.9`:

```text
row (120,76), theta=0.9, objective=min-eff:
  high-R retained: 100
  R range: 0.900/0.910/0.959
  eff/m range: 0.826/0.859/0.871
  top2_scaled range: 3.355/3.988/4.792
  worst candidates terminal AB: yes
```

Revised theorem target:

```text
For theta=0.9 and shallow local-ladder/high-frontier words,
effective_terms/m is bounded below by a positive constant,
empirically near 0.8 in the tested rows.

The top-k concentration constants are not small fixed constants;
they can grow at least through the tested range.  They may need
row-, depth-, or k-dependent normalization.
```

This is a better candidate because it states genuine many-block diffuseness
instead of trying to bound the two largest blocks too tightly.  In Hercher-facing
work, `effective_terms/m >= c` is also more naturally reusable than a sharp
constant on `top2_scaled`: it says the relevant high-$\rho$ words cannot place
most numerator mass in a vanishingly small number of Hercher blocks.

## Conservative Constants

The adversarial searches suggest the useful theorem should be stated with
conservative constants, not fitted constants.

Current strict working form:

```text
Let p_i be the normalized Hercher block contribution shares for a fixed-row
word, and let m be the number of boundary run blocks.  Define

  E = 1 / sum_i p_i^2

so that E/m is the normalized effective number of contributing blocks.

Assume local ladder.  In near-critical positive rows, for high-frontier words
with R = rho_min/rho_min,AB >= theta, the following conservative lower bounds
should hold:

  theta >= 0.85  =>  E/m >= 0.75
  theta >= 0.90  =>  E/m >= 0.80
  theta >= 0.95  =>  E/m >= 0.85
```

Evidence behind these constants:

```text
theta=0.90, objective=min-eff:
  row (65,41):   min observed E/m = 0.818
  row (80,50):   min observed E/m = 0.832
  row (100,63):  min observed E/m = 0.829
  row (120,76):  min observed E/m = 0.826
  row (160,101): min observed E/m = 0.844
  row (200,126): min observed E/m = 0.851
  row (240,151): min observed E/m = 0.843

theta=0.85, row (120,76), objective=min-eff:
  min observed E/m = 0.786

theta=0.95, row (120,76), objective=min-eff:
  min observed E/m = 0.868
```

Equivalent square-mass form:

```math
E/m \ge c
\quad\Longleftrightarrow\quad
\sum_i p_i^2 \le \frac{1}{c m}.
```

So the three conservative constants become:

```text
theta >= 0.85:  sum_i p_i^2 <= 4/(3m)
theta >= 0.90:  sum_i p_i^2 <= 5/(4m)
theta >= 0.95:  sum_i p_i^2 <= 20/(17m)
```

The $\theta=0.90$ version is the best current target:

```text
High-Frontier Effective Diffuseness Theorem, target version.
Assume local ladder.  For near-critical positive rows, every word with
R >= 0.90 has normalized Hercher effective block count E/m >= 0.80.
Equivalently, sum_i p_i^2 <= 5/(4m).
```

The confidence is higher for the qualitative statement than for the universal
numerical constant:

```text
positive lower bound E/m >= c(theta): high confidence
theta=0.90 with c=0.80 in tested near-critical rows: moderate-high confidence
theta=0.90 with c meaningfully above 0.80: low confidence
fixed top-k concentration bound: rejected
```

Best counterexample test suite:

1. Exact rows through the feasible boundary, currently `(16,10)`, `(20,12)`,
   `(24,15)`, with exact local-ladder depth and high-$R$ layer tables.
2. Frontier-constrained beam search with `objective=min-eff` on rows
   `(65,41)`, `(80,50)`, `(100,63)`, `(120,76)`, `(160,101)`, `(200,126)`,
   `(240,151)`, and larger rows as runtime allows.
3. Threshold sweep at $\theta=0.85,0.90,0.95$ to verify monotonic improvement of
   the lower bound.
4. Companion `objective=top2` search to ensure the theorem is not accidentally
   depending on a false top-two concentration bound.
5. Greedy ascent diagnostics on worst candidates to check that the found words
   remain in the AB/high-frontier local-ladder basin.

Possible proof mechanism:

```text
contrapositive:
  if E/m is small, then the Hercher block mass has a high second moment;
  high second moment requires clustered or strongly uneven run-block geometry;
  such geometry creates a rho loss relative to the balanced AB word;
  for the conservative constants, that loss should force R < theta.
```

In this form, the proof target is a quantitative stability theorem for the AB
maximizer: near-maximal $\rho_{\min}$ should force a small second moment for the
Hercher block share distribution.  Local ladder supplies the ordering and
frontier geometry; the remaining proof work is the stability estimate from
block concentration to $\rho$ loss.

The higher-row tests used `--skip-greedy` where needed to keep runtime low.  This
means the larger rows test the effective-diffuseness invariant directly, while
the lower and medium rows also test that worst retained candidates remain in the
AB/high-frontier basin under greedy ascent.

## Proof Roadmap And Known Support

Likely proof avenues:

1. **AB stability / deficit inequality.**  Prove a quantitative version of the
   AB maximizer theorem: if a word has a high second moment in Hercher block
   shares, then its $\rho_{\min}$ deficit from AB is at least a controlled
   amount.  This is the most direct path to
   $R\ge 0.90 \Rightarrow E/m\ge 0.80$.
2. **Local-ladder filtration.**  Use local ladder to reduce the proof to
   monotone ascent layers near the AB endpoint.  Then show that large block
   second moment cannot persist through enough $\rho$-increasing local transfers
   while remaining above the $R=0.90$ frontier.
3. **Balanced-word discrepancy.**  Translate low $E/m$ into a bounded-interval
   imbalance or long defect against the Christoffel/AB word.  Existing
   balanced-word and Christoffel/Sturmian machinery is most likely to help here:
   near-balanced words should have spread block contributions, while strong
   concentration should imply a detectable balance defect.
4. **Weighted-energy comparison.**  Express both $\rho_{\min}$ deficit and
   $\sum_i p_i^2$ as weighted sums over the same run-pair/block data, then prove
   an energy comparison.  This would be the cleanest Hercher-facing proof if the
   weights align.
5. **Finite-depth theorem first.**  Prove the result first for fixed local
   ascent depth or fixed AB defect shell.  That would be weaker but more
   accessible, and might be enough for high-cycle filtering.

Known support:

- Knight's high-cycle theorem supports the AB/Christoffel high-frontier
  framing: the balanced high-rational-cycle layer is real and already known to
  be integer-hostile.  Our statement is not the high-cycle theorem; it is a
  proposed stability property around that frontier.
- Hercher / Simons cycle work supports the relevance of local-minimum and
  rise/fall block coordinates, but does not appear to include this
  inverse-Simpson effective block statistic.
- Christoffel/Sturmian/balanced-word theory is the natural external toolkit for
  proving that near-AB words have controlled imbalance.  It may supply the
  missing discrepancy-to-deficit estimate.
- The dyadic $\rho$ recurrence and local-ladder work supply project-local
  numerator geometry, including the ordering and root-switch behavior that make
  an AB stability theorem plausible.

Likely challenges:

- The statistic that survives is global second moment, not a local top-$k$
  bound.  Fixed small top-$k$ concentration bounds are false, so any proof must
  control aggregate mass distribution rather than the largest few blocks.
- The Hercher block decomposition and cyclic $\rho_{\min}$ roots are not the
  same coordinate system.  The proof must bridge run-pair block shares to the
  active cyclic root where $\rho_{\min}$ is attained.
- Integer admissibility is not part of the theorem.  The result can constrain
  high-frontier rational words but cannot by itself predict $D\mid\rho$.
- Constants are delicate.  The data supports $0.80$ at $\theta=0.90$, but a
  proof may naturally deliver a weaker constant unless the stability estimate is
  sharp.

Novelty read:

```text
surrounding ingredients: known or strongly supported;
exact bridge R >= theta => E/m >= c(theta): likely project-novel;
main hurdle: quantitative AB stability in Hercher block second moment.
```

## Assuming The Theorem Is True

If the effective-diffuseness theorem is true, the next application targets are:

1. **Hercher inequality refinement.**  Revisit the Hercher local-minimum affine
   program and replace worst-case concentration estimates with
   $E/m\ge 0.80$ on high-$R$ candidate rows.  The goal is to see whether any
   existing block inequality improves when the numerator mass must be spread
   across at least $0.8m$ effective blocks.
2. **High-cycle neighborhood exclusion.**  Combine Knight's identification of
   the balanced high-cycle word with the diffuseness theorem to classify words
   close to the high-rational frontier.  This would not rule out all cycles, but
   it may exclude integer candidates that are simultaneously high-frontier and
   too block-concentrated.
3. **Admissible-word prefilter.**  In searches for $D\mid\rho$ or near-integer
   returns, use $E/m\ge 0.80$ as a structural precondition for high-$R$ words.
   This can separate "rational high frontier but block-diffuse" candidates from
   lower-$R$ residue accidents.
4. **Cycle-row stratification.**  For rows near known Hercher/Simons length
   constraints, split candidate words into high-$R$ and low-$R$ regimes.  The
   theorem only touches the former; the latter must be handled by a different
   floor/height loss.
5. **Generalized `mx+d` controls.**  Test whether the same effective-diffuseness
   phenomenon appears in generalized maps.  If it is generic to affine
   numerator frontiers, it is structural; if it is Collatz-specific, that may
   expose usable arithmetic.

Best immediate application experiment:

```text
Take Hercher-facing near-return / local-minimum rows.
For each candidate word, record:
  R, E/m, Hercher affine residual, reciprocal-load pressure,
  D | rho or gcd(D,rho), and integer near-return status.

Ask whether high-R + E/m >= 0.80 improves any Hercher residual inequality
or simply confirms that high-frontier words remain residue-random.
```

Expected payoff is modest but concrete: either a sharper high-frontier
Hercher-side inequality, or a clean negative result saying the new theorem is
structural for $\rho$ but still not enough to condition integer admissibility.

## First Hercher Application Test

The first application panel uses `tools/apply_rho_diffuseness_hercher.py`.
It compares:

```text
random fixed-row words;
high-R words found by adversarial min-eff search;
the worst retained high-R words by E/m.
```

It then reports Hercher-facing metrics:

```text
R, E/m, normalized odd reciprocal load, residual density bits,
floor ratio, missing denominator bits, local minima m, largest block share.
```

Positive-denominator near-critical rows:

```text
row (65,41):
  random sample:
    R = 0.108/0.278/0.681
    E/m = 0.080/0.394/0.815
    load = 0.079/0.202/0.495
    residual bits = 47.670/57.543/58.544
  beam min-eff high-R:
    R = 0.901/0.915/0.972
    E/m = 0.829/0.868/0.884
    load = 0.655/0.666/0.707
    residual bits = 51.144/57.264/58.525
  beam worst 20 E/m:
    R = 0.901/0.907/0.933
    E/m = 0.829/0.844/0.853
    load = 0.655/0.660/0.679
    residual bits = 54.038/57.327/58.495

row (100,63):
  random sample:
    R = 0.070/0.204/0.484
    E/m = 0.054/0.307/0.694
    load = 0.051/0.149/0.351
    residual bits = 87.032/95.558/96.635
  beam min-eff high-R:
    R = 0.900/0.912/0.959
    E/m = 0.823/0.872/0.888
    load = 0.653/0.661/0.695
    residual bits = 89.359/95.510/96.608
  beam worst 20 E/m:
    R = 0.900/0.907/0.933
    E/m = 0.823/0.857/0.861
    load = 0.653/0.658/0.677
    residual bits = 92.593/95.273/96.484

row (149,94):
  random sample:
    R = 0.045/0.148/0.429
    E/m = 0.036/0.230/0.614
    load = 0.033/0.107/0.311
    residual bits = 132.083/141.254/142.256
  beam min-eff high-R:
    R = 0.900/0.920/0.959
    E/m = 0.848/0.876/0.893
    load = 0.652/0.666/0.694
    residual bits = 135.305/141.152/142.213
  beam worst 20 E/m:
    R = 0.900/0.909/0.926
    E/m = 0.848/0.858/0.869
    load = 0.652/0.658/0.670
    residual bits = 138.014/140.617/142.192
```

Read:

```text
confirmed: high-R + effective diffuseness strongly separates block spread
and reciprocal load from random fixed-row words;

not confirmed: any improvement in residual density, missing denominator bits,
or denominator absorption;

current application value: structural Hercher-side regularity for high-rho
frontier words, but no direct integer-admissibility leverage yet.
```

This is close to the expected outcome.  The theorem would give a real bridge
from $\rho$ to Hercher block geometry, but the first application does not show a
new cycle obstruction by itself.  The next useful test, if this is reopened,
should be narrower: plug $E/m\ge 0.80$ into a specific Hercher/Simons inequality
and ask whether any numerical constant improves.

## What This Would Buy

If the finite-depth filter theorem holds, it gives a bridge:

```text
large cyclic numerator relative to AB
  => shallow local-ladder position
  => diffuse Hercher block structure.
```

That is meaningful because $\rho$ is the numerator object in the integer-cycle
condition, while Hercher-style arguments organize cycle obstruction through
block/run structure.  The bridge would not prove integer admissibility or
divisibility; it would constrain the geometry of words that can be both
high-$\rho$ and near the cyclic frontier.

The possible uses are:

1. **Sharper high-cycle bounds.**  If a Hercher/Knight high-cycle argument
   forces candidate words into the high-$R$ near-frontier regime, then the
   diffuse block constraint can replace a crude worst-case block bound.  That
   may improve constants or exclude a subclass of high cycles.

2. **Admissible-word filtering.**  For an integer cycle, the denominator must
   divide the cyclic numerator.  The filter does not predict divisibility, but
   it can say that any divisible word in the high-$R$ shallow-ascent region must
   have a diffuse block profile.  That narrows the structural form of possible
   words before doing divisibility tests.

3. **Finite-$m$ cycle pressure.**  Since `top2_scaled` and
   `effective_terms/m` are $m$-normalized block statistics, a theorem with
   explicit constants could give row- and $m$-dependent exclusions when
   combined with existing Hercher inequalities.

The caveat is central: if a possible integer cycle can live at lower $R$ or far
down the ascent filtration, this theorem may not touch it.  Its likely value is
as a high-frontier/high-cycle constraint, not a global boundedness argument.
