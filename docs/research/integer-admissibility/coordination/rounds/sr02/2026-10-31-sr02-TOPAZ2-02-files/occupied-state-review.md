# Independent review: occupied-state capacity and the height-ladder limit

Review date: 2026-11-01 UTC (2026-10-31 America/Los_Angeles).
Reviewer: TOPAZ2 internal theory reviewer, /root/repair_theory; noncoauthor of this occupied-state note.
Activity: analytic proof and source review only. No numerical execution, replay, root scan, trajectory generation, or remote write.

## Disposition and exact source pins

**ACCEPT the corrected note as a conditional capacity lemma and a limit of its declared height-occupancy relaxation.** It proves no ONYX exclusion, no new many-fragment exclusion, and no impossibility theorem for broader methods. Its product and capacity mechanisms must retain the prior comparison stated below.

The reviewed source is [occupied-state-capacity-note.md](occupied-state-capacity-note.md), entire corrected snapshot SHA-256:

    d1063befc3b3d3ca7c5170e4ffccf7695bbf36697302736f6438e3ff9d64e79a

In particular, this acceptance covers its sections “Scope and exact additional input,” “Sharpened odd-source height bound,” “Exact product capacity, and its dependence on closure,” “Collapse without consequential occupied-state holes,” and “Prior and lead comparison.” It does not refer to the earlier snapshot before the minimum-source clarification.

The canonical clauses actually read were the common context and AOP-R2, R14, R16, R19 and R20 in [actual-orbit-packing-results.md](../../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md), Git blob:

    3376cf34eddca6cef70a22285b5576c2111df4b4

The finite control was compared with TOPAZ2/02 Entry 3, specifically §3.2. The inspected §3.2 text, including its heading and trailing blank line before §3.3, has SHA-256:

    3116952015e5d7e3dca4cbab9ebf2902f37f8a851d6d571e95d6760978862f3b

This review does not independently re-audit the note's ONYX source, OTTER source comparison, or later fragment theorems. Those are separately identified dependencies/comparators, not consequences established here.

## 1. The corrected source-slot restriction is necessary

Strict eligibility \(n>m\) requires the actual minimum's source slot to be outside \(R\). The corrected note explicitly requires this; the retained nonempty 64-step ONYX head supplies it. If the minimum's source lies in \(R\), an unused \(m\) must instead remain eligible.

The set \(E\) must contain only already occupied odd source states of the same fixed complementary path. It cannot include conjectural states, a union from competing repaired prefixes, or a shared endpoint merely because it is the preceding segment's output. In particular, \(z\) is a source of \(R\). The corrected source states these restrictions.

Least-period distinctness is available on the target row: a repeated shorter period would have a repeat number dividing both 10456 and 6597, which are coprime. Together with the positive-cycle three-unit property, this justifies distinct odd three-units outside \(E\). These are necessary conditions for a hypothetical target completion, not properties asserted for arbitrary finite paths.

## 2. The two height bounds and the backward order are correct

Forward, an odd step multiplies \(x+1\) by \(3/2\), whereas an even step cannot increase \(x+1\) for positive \(x\). Before the \(i\)-th odd source there have been exactly \(i-1\) odd steps, giving the stated forward envelope.

For the backward argument, write the inverse branches as

\[
e(x)=2x,\qquad o(x)=\frac{2x-1}{3}.
\]

Their adjacent interchange has the exact sign

\[
o(e(x))-e(o(x))=\frac13>0.
\]

Thus, in chronological backward traversal from \(y\), placing every available inverse even step before the inverse odd steps maximizes the real upper envelope. There are \(b-i+1\) inverse odd steps between \(y\) and \(n_i\), and at most \(v\) inverse even steps. Since

\[
o^k(x)=\left(\frac23\right)^k(x+1)-1,
\]

the resulting upper bound is exactly

\[
n_i\le \left(\frac23\right)^{b-i+1}(2^v y+1)-1.
\]

This is an inequality obtained by reordering real affine maps. It does not assert that the reordered inverse path is native or integral. Taking the minimum with the forward bound and then the floor is valid.

Both envelopes have the same factor \((3/2)^{i-1}\), giving the stated \(Q\) and nondecreasing integer caps \(H_i\).

## 3. Nested matching is exact for the relaxation, not for temporal order

For an actual path, its first \(i\) odd sources are distinct members of \(S\) below \(H_i\). Therefore \(s_i\le H_i\). Conversely, these inequalities suffice for the occupancy relaxation: assigning its first \(b\) elements in increasing order respects every cap.

Sorting any feasible temporal assignment preserves the cap inequalities. Indeed, its first \(i\) original slots already provide \(i\) elements at most \(H_i\), so the \(i\)-th smallest assigned value is at most \(H_i\). This sorting does not preserve or establish native transitions.

Conditional on feasibility, the stated right-to-left greedy assignment exists and dominates every sorted feasible assignment componentwise. To see the induction, a competing \(i\)-th value is at most \(H_i\) and strictly below its own next value, which is at most the greedy next value. It is therefore eligible at the greedy \(i\)-th choice. Since \(g(n)=1+1/(3n)\) decreases with \(n\), the greedy product is the minimum over this relaxation.

## 4. The product bounds constrain one existing endpoint equation

Multiplication of the actual step ratios gives

\[
\prod_{i=1}^b g(n_i)
=\frac{2^t y}{3^b z}
=1+\frac{\rho(R)}{3^b z}.
\]

The last equality is precisely \(2^t y=3^b z+\rho(R)\). Neither the product nor its logarithm supplies an independently incurred loss.

The lower product follows from the componentwise-maximal greedy assignment. The upper product follows because every sorted eligible assignment dominates \(s_1,\ldots,s_b\). Thus the two-sided capacity statement and the displayed interval for \(z\) are sound. The strict upper endpoint for \(z\) uses \(b\ge1\), hence every actual product is strictly greater than one.

Any capacity restriction must be intersected with

\[
3^b-2^b\le \rho(R)\le 2^v(3^b-2^b),
\]

not added to it as another charge. No evaluated strict conflict between these restrictions has been supplied for an ONYX endpoint pair.

## 5. The no-holes collapse and the attained finite control

Because \(s_i\) is integral, \(s_i\le H_i\) is equivalent to

\[
\left(\frac23\right)^{i-1}(s_i+1)\le Q.
\]

Without removed states, consecutive odd three-units differ by at most four. For \(s_i\ge7\),

\[
s_{i+1}+1\le s_i+5\le \frac32(s_i+1).
\]

The normalized sequence is therefore nonincreasing, so its maximum is its first term. The entire height-feasibility ladder then reduces to \(s_1+1\le Q\).

This collapse concerns the displayed nested-height inequalities. It does not eliminate the full product restriction, and it does not establish native temporal feasibility. With holes, the exact criterion for a stronger-than-first height demand is that some \(i\ge2\) satisfy

\[
s_i+1>\left(\frac32\right)^{i-1}(s_1+1).
\]

No claim that all same-path occupied sets fail this criterion is justified or made.

The finite control's final 1100 segment supports the claimed attainment symbolically. It has \(b=v=2\) and \(y=(9z+5)/16\), so

\[
\left(\frac23\right)^2(2^2y+1)=z+1,\qquad
H_1=z,\qquad H_2=\frac{3z+1}{2}.
\]

These are its two actual odd sources. Where these sources are eligible and absent from the complementary occupied set, the greedy lower product is attained. The already reviewed paired-repair path supplies such a finite control. It supplies neither an ONYX connector nor a target cycle.

## 6. Strongest-prior comparison and the exact method limit

| Prior actually inspected | Relationship to this note |
|---|---|
| AOP-R2.1–R2.3 | Already establish the odd-state product and the product upper bound obtained from distinct integer spacing. The present eligible set conditions this mechanism on three-units and same-path occupied states. |
| AOP-R14 | Already provides deterministic arithmetic capacity as a necessary test for a fixed skeleton, explicitly without proving a uniform deficit over all skeletons. |
| AOP-R16 | Already treats distinct-state matching as a necessary counterfactual relaxation and explicitly declines to infer recurrence or closure from a feasible matching. The current nested sets make a particular relaxation elementary; they do not remove its temporal gap. |
| AOP-R19 | Proves survival for a specified independent-progression relaxation along an asymptotic family at fixed linear thresholds. It is a scope warning here, not a theorem of survival at the fixed SR02 row or an unknown actual minimum. |
| AOP-R20.1–R20.3 | Already identify the recurrence product with a telescoping endpoint ratio; exact product equality is closure when the recurrence is imposed. It forbids crediting that identity as an additional independent resource. |

The modest additional formulation is the two-ended, count-dependent height envelope and its explicit collapse when the eligible set has no consequential holes. No strict improvement over the prior tests has been demonstrated on the fixed ONYX endpoints.

The accepted conclusion is therefore limited: this height-occupancy route needs an actual consequential occupied set or a binding product comparison to yield a new exclusion. More detailed native temporal constraints could also strengthen a broader argument, but they are not contained in this relaxation. This note proves neither that such information cannot exist nor that other methods cannot reject a candidate.
