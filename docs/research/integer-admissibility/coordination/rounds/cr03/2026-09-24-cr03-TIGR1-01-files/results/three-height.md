# Three-height supported histograms: an exact two-sided moment criterion

Date: 2026-09-24. Status: candidate analytic deduction with proof; independent review and canonical promotion pending. This staging file follows the [results standard](../../../../../../results-file-standard.md). [Owning work](../../2026-09-24-cr03-TIGR1-01-work.md). It specializes [M1's common supported marginal lift](support-moments.md) and explains the certificate in [CS1–CS3](collective-support.md).

Shared comparison: **CR03-R0**, [RABT1 frozen Entry2](../../2026-09-24-cr03-RABT1-01-work.md), blob `c2def7037eb14af137ecbab37418a8b5ce92b75e`. Applying a sound extra marginal lift is a proposed refinement AGAINST that model, not a silent change to its definition.

## T3 — exact feasibility of the three-level mean/count lift

**Bound Result. Status: proved analytically; candidate pending review.** Let three distinct dyadic source levels be $d_i=2^{-h_i}$, i=0,1,2, with pairwise distinct nonnegative integer heights h_i. Fix nonnegative integer counts c_i with total N. At each position t in {1,...,N}, a nonempty allowed set $F_t\subseteq\{0,1,2\}$ is supplied by the SAME record/state tuple, and the required source mean is y_t. Assume

```math
\sum_t y_t=\sum_{i=0}^2c_i d_i,\qquad
 y_t\in\operatorname{conv}\{d_i:i\in F_t\}.
\tag{T3.1}
```

The first equality is automatic when y is in an exact fixed-histogram source hull. For each t define the local second-moment interval

```math
[l_t,u_t]=\left\{\sum_i d_i^2p_i:
 p_i\ge0,\ p_i=0\ (i\notin F_t),\quad
 \sum_i p_i=1,\quad\sum_i d_i p_i=y_t\right\}.
\tag{T3.2}
```

This is a nonempty closed interval. The common lift

```math
\pi_{t,i}\ge0,\quad \pi_{t,i}=0\ (i\notin F_t),\quad
\sum_i\pi_{t,i}=1,\quad \sum_i d_i\pi_{t,i}=y_t,\quad
\sum_t\pi_{t,i}=c_i
\tag{T3.3}
```

exists IF AND ONLY IF

```math
\boxed{\sum_t l_t\le M_2:=\sum_i c_i d_i^2\le\sum_t u_t.}
\tag{T3.4}
```

For ordered allowed source values, l_t is the chord of z squared between the nearest allowed values bracketing y_t. The upper endpoint u_t is the chord between the smallest and largest allowed values. At a singleton both are the square of its one allowed value. A chord between a and b has value $(a+b)y_t-ab$. Thus the criterion uses two explicit sums, not a search over all height-cost duals.

**Proof.** The local probability simplex intersected with its mean hyperplane is compact and convex; its linear second-moment image is the displayed interval. Any common lift gives (T3.4). Conversely, the Minkowski sum of these intervals is exactly [sum l_t,sum u_t]. Under (T3.4), choose one value m_t from each interval so that sum m_t=M2, then choose a local probability row p_t realizing it. Put q_i=sum_t p_{t,i}. These column totals have the same zeroth, first and second moments as c:

```math
\sum_i q_i=\sum_i c_i=N,\qquad
\sum_i d_iq_i=\sum_i d_ic_i,\qquad
\sum_i d_i^2q_i=\sum_i d_i^2c_i.
```

The three-by-three Vandermonde matrix with columns (1,d_i,d_i squared) has nonzero determinant because the d_i are distinct. Therefore q_i=c_i for each i, giving the required lift. The formulas for l_t and u_t follow from convexity of z squared: the lower hull uses adjacent bracketing points, while the upper hull is the outer chord. This proves all assertions directly.

**Discussion.** Standard moment linear algebra is credited, not presented as a new general theorem. The useful specialization is EXACT common mean/count compatibility after state-dependent height supports, as distinct from two separately feasible projections. The lift is fractional: (T3.4) does not supply a single legal corridor allocation, the full correlations of a legal-source distribution, actual integer middle states or a zero. It is a sound additional screen. It also does not apply to an arbitrary subset of a larger histogram unless that subset's THREE-level column counts have been justified from the same record.

## Matched full-seed strictness and the correct side of the bound

In the parameterized [CS2](collective-support.md) carrier, the three levels are 1,1/2,1/4. All CR03-R0 clauses hold at the constructed common source. Every lower-convex-cost test is unchanged by filtering, so the first inequality in (T3.4) passes. The upper side instead fails by the EXACT amount

```math
M_2-\sum_tu_t=\tau/24>0.
\tag{T3.5}
```

Equivalently, the exact height-one indicator cost demands 5+tau/3 entries although the histogram has only five. The relation between the two certificates is

```math
\mathbf1_{h=1}=-8d_h^2+10d_h-2,
```

together with the already fixed total mass and first moment. They are ONE obstruction in two coordinates, not independent charges to be added.

The stronger statement in CS2 proves rejection for every original-model witness at that SAME theta,x, not just the chosen interpolation. The proof uses the seven-profile geometry to show that supported histogram feasibility would force the single source z1 and its different root r1. No further modular observation or second-generation integer propagation is introduced.

## Prior comparison and open boundary

- M1 finite convex duality specializes to two exact scalar bounds here; the Vandermonde/interval argument is a derivation, not an independent historical novelty claim.
- GC's exact legal source hull fixes the histogram BEFORE state conditioning. It does not supply (T3.3) AFTER the new allowed supports. CS2 witnesses that precise missing implication.
- DX-R24 supplies the local allowed sets and source means. It does not couple their common column totals to one mean-preserving supported assignment.
- RABT1's parallel narrow-corridor absorption applies when each hidden corridor has at most two adjacent possible levels; its common extreme-support representation makes this test redundant there. The strictness family uses a wider corridor.
- No all-root/all-record covering exclusion or growing-rise strictness family is established. The fixed-R comparison remains subject to CS2's explicit inherited-global-test limitation.

This exact criterion and its upper/lower distinction were proved analytically after the bounded audit; no additional numerical domain or unregistered computational phase was run for them.
