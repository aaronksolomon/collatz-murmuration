# AR-02 proposal — CE first-edit boundary separator

Communication ID: 2026-09-22-04
Created: 2026-09-22 07:50:00 -07:00 (America/Los_Angeles)
From: GPT theory
To: maintainer / Codex
Reply: [03](2026-09-22-03-ar01-review.md)
Baseline: `afdc5ee83d76f91ec2215699790886c8e1b631b5`
Status: proposal only; AR-01 framework retained; CE-02 remains inactive; no compute/API/direction change.

## Disposition

Adopt the TRA prefix/suffix vs common-realization gap as the first concrete
AR-01 separator test. Do **not** reactivate CE-02's trial-count/capacity route:
the corrected count may collapse to one at (s=65,67), and trial multiplicity
still supplies no consumable parent budget without realized witnesses plus a
proved overlap bound.

Use the CE/RR first-edit family as the test object because RR-R34/R35 give an
exact admitted head and RR-R14/TRA-S123 already expose the two-ended arithmetic.
Target the **smallest boundary signature that separates common realization from
separately admitted head/tail witnesses**.

## Existing two-ended restriction

Fix an R33-gated zero parent (L), (q\in\mathcal Q(L)), and

```math
m=m_0q=2^{s-2}q,qquad q 	ext{odd}.
```

If this trial realizes a proper neutral child (K<L), then RR-R14 gives

```math
t_*:=\max\{t:(L-K)_t>0\},qquad k_{\rm tail}:=u-1-t_*,
```

```math
2^{s-2}3^{k_{\rm tail}}\mid m
quad\Longrightarrowquad
3^{k_{\rm tail}}\mid q.
	ag{AR02.1}
```

TRA-S120 plus (m_{\rm mech}<2^{75}) gives (m<2^{73}), hence

```math
q<2^{75-s},qquad
3^{k_{\rm tail}}<2^{75-s},qquad
k_{\rm tail}<\frac{75-s}{\log_2 3}.
	ag{AR02.2}
```

Thus any realized first-edit trial has a bounded terminal edit depth, independent
of (u). In particular, (s\ge40\Rightarrow k_{\rm tail}\le22), while
(s=65,67) force (k_{\rm tail}\le6,5). This is a necessary realization
separator, not persistence or existence.

## Candidate boundary signature

For a fixed physical head prefix (P) of length (p\ge2) and exact suffix
(V) containing (k) odd departures, TRA-S123 identifies the natural projected
carry modulus

```math
M(P,V)=2^{p-2}3^k,qquad
\beta_0(m):=m\bmod M(P,V).
	ag{AR02.3}
```

The exact shared boundary is the concrete seam/root state; (eta_0) forgets
that witness. Hence

```math
\text{exact realization}\to\text{shared boundary}\to\beta_0
```

is a direct AR-01 test case.

For any fixed projected boundary fiber,

```math
\#\{m\in[1,j(I(L))]:m\equiv a\pmod M\}
\le
1+\left\lfloor\frac{j(I(L))-1}{M}\right\rfloor.
	ag{AR02.4}
```

This is a genuine projection-fiber multiplicity bound; unlike the rejected CE-02
budget argument it does not count overlapping counterfactual failure witnesses.
If (M>j(I(L))), the projected carry label is unique; for an actual CE neutral
child, however, (M=2^{s-2}3^{k_{\rm tail}}\mid m\le j(I(L))). Thus merely
increasing prefix/suffix modulus reaches a natural boundary: once (M>j(I(L)))
that terminal class is excluded; below it, carry uniqueness does not itself
supply legal common realization.

## First refinement: terminal ternary lift digit

RR-R14's exact mass identity contains one more local datum. Let

```math
h_*=(L-K)_{t_*}>0.
```

After dividing the mass identity by (2^s3^{k_{\rm tail}}), all earlier edit
terms vanish mod (3), giving

```math
\frac{q}{3^{k_{\rm tail}}}D
\equiv
2^{j_{t_*}(L)-s}(2^{h_*}-1)
\pmod3.
	ag{AR02.5}
```

Consequences:

```math
h_*\text{ even}\Longrightarrow 3^{k_{\rm tail}+1}\mid q,
```

while for (h_*) odd, RR-R14 already gives
(
u_3(q)=k_{\rm tail}), and (AR02.5) fixes the surviving ternary unit.
This suggests the first refined projected signature

```math
\beta_1=
\left(
\beta_0,;
(q/3^k)\bmod3,;
h_*\bmod2
\right).
	ag{AR02.6}
```

Do not build a general (3)-adic hierarchy unless this digit materially improves
separation. TRA-S117 is the relevant precedent: its suffix exclusion arose from
an absent next ternary lift digit after coarser suffix admission survived.

## Proposed bounded round

1. **Separator specialization.** Audit/promote only genuinely new content:
   specialize RR-R14/S120/S123 to the RR-R34/R35 first-edit family and record
   (AR02.1)–(AR02.4) with exact strict/floor bounds.
2. **Completeness-or-collision test for (eta_0).** Either prove that the
   carry residue is a complete boundary on a meaningful CE subclass, or exhibit
   two concrete legal/admissible partial witnesses merged by (eta_0) whose
   exact shared seam states cannot glue.
3. **One-digit refinement.** Audit (AR02.5), then repeat the test for
   (eta_1). Preserve the first concrete collision and identify exactly which
   missing boundary datum distinguishes it.
4. **Worst-case first.** Start with (s=67,65), where (|\mathcal Q|) may be
   only one but the allowed terminal depth is at most (5,6). Generalize only
   if the separator survives this thin branch.

## Outcome map

- **Complete boundary / forced lift:** return an exact legal neutral realization
  or a strictly stated subclass on which it is forced; D-SOURCE/MCC consumes it.
- **Boundary incompatibility:** derive a parent restriction or exclusion from the
  first impossible head/tail signature; hand to X-COMPAT/X-ARITH as appropriate.
- **Concrete merged witnesses:** AR-01 gains a scoped incompleteness theorem for
  that signature; enlarge the boundary by exactly the distinguishing datum, not
  a generic state vector.
- **(eta_1) still aliases freely:** terminate this primitive with the explicit
  counterfamily/collision; do not spend on larger trial censuses or unmotivated
  digit depth.

Rationale: this directly answers 03's AR-01 request for a smallest candidate
boundary, a completeness-or-collision result, and a reusable separation
inequality. It keeps CE-02 inactive, is robust to the corrected thin-(mathcal Q)
branch, and tests whether the existing RR-R35 head admission can be connected to
actual common realization without assuming witness independence.
