# GC-R13 — common supported means and exact three-height moments

Date: 2026-09-24. Status: Proved analytic results after independent REX1 mathematical review; placement under the maintainer-authorized CR03 integration. No worldwide novelty certification.

This file follows the [results standard](../../../../results-file-standard.md). [Independent verification and attribution](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md).

## Common Result Context

Use [the unchanged CR03-R0 model](../../../descent-completion/relative-response/results/RR-saturated-carrier-model.md). The allowed sets below are derived from ONE source and its anchored integer tuple. This result concerns a fractional marginal lift, not full legal-profile realization. Standard finite convex separation and moment linear algebra are credited; the verified delta is their common source/histogram application.

### Definitions and imports

Let C be a nonempty saturated legal carrier with fixed histogram c_h, and put d_h=2^{-h}. A common source y lies in conv{2^{-L}:L in C}; its anchored integer tuple is the tuple obtained from THAT source by Green, not a separate optimizer. Let H_t={L_t:L in C}. From that tuple form sound finite allowed sets F_t subset H_t: intersect all applicable DX-R24 predecessor sets and the one-generation predicted successor singleton at a position before convexifying; elsewhere use H_t. A genuine matching zero has L_t in F_t at every t.

Imported: [GC-R10–R11](GC-rise-results.md) supplies saturated corridors; [DX-R24](../../preimage-cover/results/DX-phase-height-results.md) supplies the state-dependent arithmetic supports; [GC-R3–R7](GC-response-results.md) supplies source-hull comparators. The lower-envelope/finite-separation arguments below are standard convex analysis applied to this interface, not new general LP duality. The candidate delta is a COMMON SOURCE-MEAN constraint on the supported histogram allocation, with an exact absorption boundary. Full-model strictness is established separately in RR-R44; the illustration below is not its witness.

## GC-R13 — supported-mean dual and two-sided moment criterion

**Bound Result.** **Status: Proved.**

### M1 — common source/histogram support lift and its exact dual

**Status: proved analytically in the declared marginal lift; REX1-reviewed.** Consider the existence of numbers pi_{t,h} satisfying

```math
\begin{gathered}
\pi_{t,h}\ge0,\qquad \pi_{t,h}=0\ (h\notin F_t),\\
\sum_h\pi_{t,h}=1,\qquad
\sum_h d_h\pi_{t,h}=y_t,\qquad
\sum_t\pi_{t,h}=c_h.
\tag{GC-R13.M1.1}
\end{gathered}
```

Every genuine zero supplies this lift by pi_{t,h}=1_{L_t=h}. A distribution supported on jointly compatible legal profiles also supplies it. The converse is NOT asserted: this lift forgets higher-order corridor correlations and need not represent a legal profile or a zero.

For a real height-cost vector alpha, define

```math
G_{t,\alpha}(z)=\min\left\{\sum_{h\in F_t}\alpha_h p_h:
 p_h\ge0,\ \sum_h p_h=1,\ \sum_h d_h p_h=z\right\}.
\tag{GC-R13.M1.2}
```

The minimum is +infinity outside the interval spanned by the allowed d_h. Inside it, G is the lower convex envelope of the finitely many points (d_h,alpha_h). Then M1.1 is feasible if and only if

```math
\sum_t G_{t,\alpha}(y_t)\le\sum_h c_h\alpha_h
\quad\hbox{for EVERY real }\alpha.
\tag{GC-R13.M1.3}
```

**Proof.** For each t let K_t be the compact convex set of probability vectors with support F_t and mean y_t. If a K_t is empty, both statements fail. Otherwise the attainable aggregate histograms form the compact convex Minkowski sum K=sum_t K_t. Its minimum alpha-functional is sum_t G_{t,alpha}(y_t). Thus c in K implies every displayed inequality. If c is outside K, separation from a closest point of K produces an alpha with alpha dot c < min_{q in K} alpha dot q, violating one inequality. This proves the converse without presuming integer or legal allocation.

**Discussion.** Ordinary support/count feasibility omits the equations sum_h d_h pi_{t,h}=y_t. Independent source-hull membership and support/count feasibility need not admit one joint lift. M1 retains the SAME y and the SAME anchored tuple which produced F_t. A separating alpha at one tuple does not reject a different tuple or every root of the carrier. A whole candidate rejection must quantify over all its seed-feasible witnesses.

### M2 — a closed collective quadratic-budget certificate

**Bound Result.** **Status: proved analytically; REX1-reviewed.** Set alpha_h=d_h^2 and write G_t=G_{t,alpha}. If a<=z<=b are consecutive allowed source values in F_t, then

```math
G_t(z)=(a+b)z-ab.
\tag{GC-R13.M2.1}
```

At an allowed value the formula gives its square; a singleton set requires that exact source value. Therefore every genuine zero, and every supported marginal lift M1.1, satisfies

```math
\boxed{\sum_tG_t(y_t)\le M_2(c):=\sum_hc_h4^{-h}.}
\tag{GC-R13.M2.2}
```

Let G_t^0 instead use the geometric support H_t. The exact common legal-source hull implies sum_t G_t^0(y_t)<=M_2(c). Define at the SAME point

```math
\operatorname{Slack}_2(y)=M_2(c)-\sum_tG_t^0(y_t),\qquad
\operatorname{Demand}_2(y,\mathbf x)=
\sum_t\bigl(G_t(y_t)-G_t^0(y_t)\bigr).
\tag{GC-R13.M2.3}
```

Both are nonnegative where the seed's scalar supports pass. Demand_2>Slack_2 excludes this common witness; a uniformly positive excess over the complete seed set at theta,x excludes that candidate. There is no independently optimized source on either side.

**Proof.** A convex function's lower hull on discrete ordered support points consists of its adjacent chords. For f(z)=z^2 this chord is (a+b)z-ab, proving M2.1. For a supported probability row, Jensen on this piecewise-linear convex envelope gives G_t(y_t)<=sum_h d_h^2 pi_{t,h}. Sum and use the COMMON column margins c. The unfiltered inequality follows by taking the marginals of any convex representation of y by actual legal sources of C. Restricting support can only increase the row minimum. Subtract the two bounds for M2.3.

**No double charging.** Each temporal position occurs once. Several predecessor/successor conditions at that position change ONE F_t; their individual penalties are not summed. Distinct corridor groups may be summed only when their position sets are disjoint, and each group's height budget must be drawn from one feasible joint residual histogram. This is not the telescoping logarithmic repayment identity of GC-R8.

#### Exact three-height charge

For H_t={0,1,2} and F_t={0,2}, the original dyadic values are 1,1/2,1/4 and the retained values are 1,1/4. On 1/4<=z<=1,

```math
G_t(z)=\frac54z-\frac14,\qquad
G_t(z)-G_t^0(z)=
\begin{cases}
\frac12(z-\frac14),&\frac14\le z\le\frac12,\\
\frac14(1-z),&\frac12\le z\le1.
\end{cases}
\tag{GC-R13.M2.4}
```

At the forbidden middle source z=1/2 the extra budget is exactly 1/8. The allowed-height pattern is a real DX-R24 pattern: for a predecessor of a height-zero anchor with a_t=1 and x_{t+1}=1 mod9, allowed heights in {0,1,2} are {0,2}. This identifies the arithmetic source of the support gap; it does not manufacture a full common Green witness with those anchor residues.

#### Four-site mean/count incompatibility; NOT a full-seed witness

Take c=(1,2,1), geometric supports H_i={0,1,2},

```math
y=(1/2,1/2,5/8,5/8),\qquad
F_1=F_2=\{0,2\},\quad F_3=F_4=\{0,1,2\}.
\tag{GC-R13.M2.5}
```

The source is the average of (1/2,1/2,1,1/4) and (1/2,1/2,1/4,1), each with the exact histogram. Every scalar supported-source interval passes. Ordinary discrete support/count allocation is feasible, for example the source levels (1,1/4,1/2,1/2). Nevertheless

```math
\sum_iG_i(y_i)=\frac{26}{16}>\frac{25}{16}=M_2(c).
\tag{GC-R13.M2.6}
```

Thus the supported allocation and the source mean cannot coexist. This is not a Hall failure of the unchanged support/count domains and not a missing convex source inequality: each of those projections is feasible. Replicating the four-site construction on m disjoint groups gives exact excess m/16, while both separate projections remain feasible.

**Scope.** The example certifies strictness of the joint MEAN/SUPPORT lift over those two projections. It supplies neither a CR-03 integer-root/anchored-Green witness nor an entire legal saturated record. It must NOT be used as S1 evidence for the complete shared seed. The missing lifting-to-seed question is explicitly retained in the work file.

### T3 — exact feasibility of the three-level mean/count lift

**Bound Result.** **Status: proved analytically; REX1-reviewed.** Let three distinct dyadic source levels be $d_i=2^{-h_i}$, i=0,1,2, with pairwise distinct nonnegative integer heights h_i. Fix nonnegative integer counts c_i with total N. At each position t in {1,...,N}, a nonempty allowed set $F_t\subseteq\{0,1,2\}$ is supplied by the SAME record/state tuple, and the required source mean is y_t. Assume

```math
\sum_t y_t=\sum_{i=0}^2c_i d_i,\qquad
 y_t\in\operatorname{conv}\{d_i:i\in F_t\}.
\tag{GC-R13.T3.1}
```

The first equality is automatic when y is in an exact fixed-histogram source hull. For each t define the local second-moment interval

```math
[l_t,u_t]=\left\{\sum_i d_i^2p_i:
 p_i\ge0,\ p_i=0\ (i\notin F_t),\quad
 \sum_i p_i=1,\quad\sum_i d_i p_i=y_t\right\}.
\tag{GC-R13.T3.2}
```

This is a nonempty closed interval. The common lift

```math
\pi_{t,i}\ge0,\quad \pi_{t,i}=0\ (i\notin F_t),\quad
\sum_i\pi_{t,i}=1,\quad \sum_i d_i\pi_{t,i}=y_t,\quad
\sum_t\pi_{t,i}=c_i
\tag{GC-R13.T3.3}
```

exists IF AND ONLY IF

```math
\boxed{\sum_t l_t\le M_2:=\sum_i c_i d_i^2\le\sum_t u_t.}
\tag{GC-R13.T3.4}
```

For ordered allowed source values, l_t is the chord of z squared between the nearest allowed values bracketing y_t. The upper endpoint u_t is the chord between the smallest and largest allowed values. At a singleton both are the square of its one allowed value. A chord between a and b has value $(a+b)y_t-ab$. Thus the criterion uses two explicit sums, not a search over all height-cost duals.

**Proof.** The local probability simplex intersected with its mean hyperplane is compact and convex; its linear second-moment image is the displayed interval. Any common lift gives (GC-R13.T3.4). Conversely, the Minkowski sum of these intervals is exactly [sum l_t,sum u_t]. Under (GC-R13.T3.4), choose one value m_t from each interval so that sum m_t=M2, then choose a local probability row p_t realizing it. Put q_i=sum_t p_{t,i}. These column totals have the same zeroth, first and second moments as c:

```math
\sum_i q_i=\sum_i c_i=N,\qquad
\sum_i d_iq_i=\sum_i d_ic_i,\qquad
\sum_i d_i^2q_i=\sum_i d_i^2c_i.
\tag{GC-R13.aux1}
```

The three-by-three Vandermonde matrix with columns (1,d_i,d_i squared) has nonzero determinant because the d_i are distinct. Therefore q_i=c_i for each i, giving the required lift. The formulas for l_t and u_t follow from convexity of z squared: the lower hull uses adjacent bracketing points, while the upper hull is the outer chord. This proves all assertions directly.

**Discussion.** Standard moment linear algebra is credited, not presented as a new general theorem. The useful specialization is EXACT common mean/count compatibility after state-dependent height supports, as distinct from two separately feasible projections. The lift is fractional: (GC-R13.T3.4) does not supply a single legal corridor allocation, the full correlations of a legal-source distribution, actual integer middle states or a zero. It is a sound additional screen. It also does not apply to an arbitrary subset of a larger histogram unless that subset's THREE-level column counts have been justified from the same record.


## Scope and matched comparisons

[GC-R12](GC-corridor-results.md) implies the entire marginal lift on narrow corridors; that is the single consolidated support-absorption theorem. [RR-R44](../../../descent-completion/relative-response/results/RR-source-moment-results.md) supplies complementary lower- and upper-moment all-source separations on different wide carriers. [RR-R45](../../../descent-completion/relative-response/results/RR-two-corridor-results.md) supplies a different wide-carrier survivor of the full lift. None gives growing-rise zero coverage.

## Evidence and status boundary

**Compute Support.** The proofs are analytic. Independent bounded checks and their exact limitations are recorded in the [REX1 audit](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md) and its [run record](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-files/run.md). These checks are supporting evidence, not a separately promoted empirical result, formal verification, or a substitute for the proofs.
