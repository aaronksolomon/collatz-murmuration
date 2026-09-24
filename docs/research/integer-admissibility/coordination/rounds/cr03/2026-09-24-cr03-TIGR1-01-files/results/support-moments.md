# State-conditioned source support and a shared histogram moment

Date: 2026-09-24. Status: candidate analytic deductions with proofs; independent review and canonical promotion pending. This coordination staging file follows the [results standard](../../../../../../results-file-standard.md). [Owning work](../../2026-09-24-cr03-TIGR1-01-work.md).

Shared-model scope initially: TED1's explicit CR-03 seed, not an independently redefined R0. The carrier owner's exact freeze must be cited before a returned shared-model claim. The statements below quantify their needed hypotheses and survive any sound strengthening which retains them. No full-seed strictness witness is asserted by the four-site illustration.

## Common context and prior comparison

Let C be a nonempty saturated legal carrier with fixed histogram c_h, and put d_h=2^{-h}. A common source y lies in conv{2^{-L}:L in C}; its anchored integer tuple is the tuple obtained from THAT source by Green, not a separate optimizer. Let H_t={L_t:L in C}. From that tuple form sound finite allowed sets F_t subset H_t: intersect all applicable DX-R24 predecessor sets and the one-generation predicted successor singleton at a position before convexifying; elsewhere use H_t. A genuine matching zero has L_t in F_t at every t.

Imported: [GC-R10–R11](../../../../../direct-exclusion/geometric-complexity/results/GC-rise-results.md) supplies saturated corridors; [DX-R24](../../../../../direct-exclusion/preimage-cover/results/DX-phase-height-results.md) supplies the state-dependent arithmetic supports; [GC-R3–R7](../../../../../direct-exclusion/geometric-complexity/results/GC-response-results.md) supplies source-hull comparators. The lower-envelope/finite-separation arguments below are standard convex analysis applied to this interface, not new general LP duality. The candidate delta is a COMMON SOURCE-MEAN constraint on the supported histogram allocation, with an exact absorption boundary. Strictness relative to the full CR-03 integer seed remains a separate question.

## M1 — common source/histogram support lift and its exact dual

**Status: proved analytically in the declared marginal lift; candidate pending review.** Consider the existence of numbers pi_{t,h} satisfying

```math
\begin{gathered}
\pi_{t,h}\ge0,\qquad \pi_{t,h}=0\ (h\notin F_t),\\
\sum_h\pi_{t,h}=1,\qquad
\sum_h d_h\pi_{t,h}=y_t,\qquad
\sum_t\pi_{t,h}=c_h.
\tag{TIGR-M1.1}
\end{gathered}
```

Every genuine zero supplies this lift by pi_{t,h}=1_{L_t=h}. A distribution supported on jointly compatible legal profiles also supplies it. The converse is NOT asserted: this lift forgets higher-order corridor correlations and need not represent a legal profile or a zero.

For a real height-cost vector alpha, define

```math
G_{t,\alpha}(z)=\min\left\{\sum_{h\in F_t}\alpha_h p_h:
 p_h\ge0,\ \sum_h p_h=1,\ \sum_h d_h p_h=z\right\}.
\tag{TIGR-M1.2}
```

The minimum is +infinity outside the interval spanned by the allowed d_h. Inside it, G is the lower convex envelope of the finitely many points (d_h,alpha_h). Then M1.1 is feasible if and only if

```math
\sum_t G_{t,\alpha}(y_t)\le\sum_h c_h\alpha_h
\quad\hbox{for EVERY real }\alpha.
\tag{TIGR-M1.3}
```

**Proof.** For each t let K_t be the compact convex set of probability vectors with support F_t and mean y_t. If a K_t is empty, both statements fail. Otherwise the attainable aggregate histograms form the compact convex Minkowski sum K=sum_t K_t. Its minimum alpha-functional is sum_t G_{t,alpha}(y_t). Thus c in K implies every displayed inequality. If c is outside K, separation from a closest point of K produces an alpha with alpha dot c < min_{q in K} alpha dot q, violating one inequality. This proves the converse without presuming integer or legal allocation.

**Discussion.** Ordinary support/count feasibility omits the equations sum_h d_h pi_{t,h}=y_t. Independent source-hull membership and support/count feasibility need not admit one joint lift. M1 retains the SAME y and the SAME anchored tuple which produced F_t. A separating alpha at one tuple does not reject a different tuple or every root of the carrier. A whole candidate rejection must quantify over all its seed-feasible witnesses.

## M2 — a closed collective quadratic-budget certificate

**Bound Result. Status: proved analytically; candidate pending review.** Set alpha_h=d_h^2 and write G_t=G_{t,alpha}. If a<=z<=b are consecutive allowed source values in F_t, then

```math
G_t(z)=(a+b)z-ab.
\tag{TIGR-M2.1}
```

At an allowed value the formula gives its square; a singleton set requires that exact source value. Therefore every genuine zero, and every supported marginal lift M1.1, satisfies

```math
\boxed{\sum_tG_t(y_t)\le M_2(c):=\sum_hc_h4^{-h}.}
\tag{TIGR-M2.2}
```

Let G_t^0 instead use the geometric support H_t. The exact common legal-source hull implies sum_t G_t^0(y_t)<=M_2(c). Define at the SAME point

```math
\operatorname{Slack}_2(y)=M_2(c)-\sum_tG_t^0(y_t),\qquad
\operatorname{Demand}_2(y,\mathbf x)=
\sum_t\bigl(G_t(y_t)-G_t^0(y_t)\bigr).
\tag{TIGR-M2.3}
```

Both are nonnegative where the seed's scalar supports pass. Demand_2>Slack_2 excludes this common witness; a uniformly positive excess over the complete seed set at theta,x excludes that candidate. There is no independently optimized source on either side.

**Proof.** A convex function's lower hull on discrete ordered support points consists of its adjacent chords. For f(z)=z^2 this chord is (a+b)z-ab, proving M2.1. For a supported probability row, Jensen on this piecewise-linear convex envelope gives G_t(y_t)<=sum_h d_h^2 pi_{t,h}. Sum and use the COMMON column margins c. The unfiltered inequality follows by taking the marginals of any convex representation of y by actual legal sources of C. Restricting support can only increase the row minimum. Subtract the two bounds for M2.3.

**No double charging.** Each temporal position occurs once. Several predecessor/successor conditions at that position change ONE F_t; their individual penalties are not summed. Distinct corridor groups may be summed only when their position sets are disjoint, and each group's height budget must be drawn from one feasible joint residual histogram. This is not the telescoping logarithmic repayment identity of GC-R8.

### Exact three-height charge

For H_t={0,1,2} and F_t={0,2}, the original dyadic values are 1,1/2,1/4 and the retained values are 1,1/4. On 1/4<=z<=1,

```math
G_t(z)=\frac54z-\frac14,\qquad
G_t(z)-G_t^0(z)=
\begin{cases}
\frac12(z-\frac14),&\frac14\le z\le\frac12,\\
\frac14(1-z),&\frac12\le z\le1.
\end{cases}
\tag{TIGR-M2.4}
```

At the forbidden middle source z=1/2 the extra budget is exactly 1/8. The allowed-height pattern is a real DX-R24 pattern: for a predecessor of a height-zero anchor with a_t=1 and x_{t+1}=1 mod9, allowed heights in {0,1,2} are {0,2}. This identifies the arithmetic source of the support gap; it does not manufacture a full common Green witness with those anchor residues.

### Four-site mean/count incompatibility; NOT a full-seed witness

Take c=(1,2,1), geometric supports H_i={0,1,2},

```math
y=(1/2,1/2,5/8,5/8),\qquad
F_1=F_2=\{0,2\},\quad F_3=F_4=\{0,1,2\}.
\tag{TIGR-M2.5}
```

The source is the average of (1/2,1/2,1,1/4) and (1/2,1/2,1/4,1), each with the exact histogram. Every scalar supported-source interval passes. Ordinary discrete support/count allocation is feasible, for example the source levels (1,1/4,1/2,1/2). Nevertheless

```math
\sum_iG_i(y_i)=\frac{26}{16}>\frac{25}{16}=M_2(c).
\tag{TIGR-M2.6}
```

Thus the supported allocation and the source mean cannot coexist. This is not a Hall failure of the unchanged support/count domains and not a missing convex source inequality: each of those projections is feasible. Replicating the four-site construction on m disjoint groups gives exact excess m/16, while both separate projections remain feasible.

**Scope.** The example certifies strictness of the joint MEAN/SUPPORT lift over those two projections. It supplies neither a CR-03 integer-root/anchored-Green witness nor an entire legal saturated record. It must NOT be used as S1 evidence for the complete shared seed. The missing lifting-to-seed question is explicitly retained in the work file.

## M3 — absorption on unit-drop saturated corridors

**Bound Result. Status: proved analytically under the stated corridor condition; candidate pending review.** Assume each nonrising corridor of the saturated record has endpoint height difference at most one. Then the M1 support lift, and hence ALL moment inequalities M1.3, are already implied by the exact saturated-source hull plus the seed's one-generation DX-R24 predecessor/successor source clauses. This holds for any number or length of such corridors and for every terminal-gap stratum where the condition holds.

**Proof.** At an unanchored position the geometric support H_t has either one height or two consecutive heights. Two consecutive predecessor heights give consecutive exponents k. At most one can yield an integer predecessor, because 2^k x modulo3 alternates between one and two; the unit refinement can only delete more. Hence a predecessor-filtered F_t is empty or a singleton (or unchanged when the test is not imposed). A predicted successor is also a singleton. If the singleton is not in H_t, the seed is empty. Otherwise its dyadic source value is an endpoint of the geometric interval, and the seed sets y_t to that value.

Take ANY convex representation of the seed y by legal sources of its exact saturated carrier. A coordinate average equal to an extreme possible coordinate value forces every positive-weight source in the representation to have that value. Apply this simultaneously at all filtered coordinates. The same representation is therefore supported on profiles obeying EVERY F_t. Its marginals supply M1.1 with the exact histogram and source mean. No independence of coordinates or corridors is used.

**Discussion.** This is stronger than saying one quadratic estimate failed: the entire finite-height-cost dual is absorbed on this domain. A nonredundant support-moment attack must encounter a corridor spanning at least two height levels, an interior predicted source value, or a different integer constraint than the declared predecessor/successor supports. It does not show that the complete seed has a survivor or that all possible arithmetic tests are absorbed. Geometry and conditional support can be completely coherent here while exact integer middle realization remains unresolved.

## Open boundary

M1–M2 give a sound new-to-this-interface collective test; its general convex duality is credited, and full CR-03 superiority is unresolved until an exact seed witness is supplied or a new covered-class consequence is proved. M3 removes the unit-drop corridor regime from this PARTICULAR test's possible strictness domain. Multi-level corridors and a same-Green integer lifting of a positive support-moment deficit are the sharply delimited next question. No row exclusion, neutral child, noncoprime transfer or universal method limit is claimed.
