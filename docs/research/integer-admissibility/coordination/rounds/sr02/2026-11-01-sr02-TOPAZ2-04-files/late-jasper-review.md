# Independent analytic review of JASPER2/07 C1–C4

Reviewer: TOPAZ2 root, 2026-11-01; not a material author of JASPER2/07.
Actual source: [JASPER2/07](../2026-11-01-sr02-JASPER2-07-work.md),
Git blob `f34c72040c67b438150f0d57154e5e40de7a44c7`.
This review concerns that exact working revision, not later numerical
evidence or unpublished continuation. No research computation, trajectory
execution, numerical reproduction or formal check was performed.

## Verdict and boundary

**ACCEPT C1, C2-cycle, C2-path, C3 and C4 as necessary bounds at their
stated hypotheses. ACCEPT C5 as a sufficient convenient activation
threshold, not as the smallest integer activation height.**

The source supplies a self-contained finite proof. The external
interval-compression paper it discusses is expressly not a premise;
this review does not validate that paper or its deeper statements.
Nor does it settle prior JASPER P6 or S/L review debts, show that the
finite envelope binds on SR02, or verify a numerical run not yet
published in the inspected revision.

## 1. First-odd numerator extrema

For a length-h word of weight a beginning with one, the first odd
position is p_0=0. There are `binom(h-1,a-1)` such words. The remaining
positions obey

```math
t\le p_t\le h-a+t\qquad(1\le t<a).
```

The minimum simultaneously places all ones first and gives
`P^- = 3^a-2^a`. The maximum fixes the first one and places the other
ones last. Its numerator is

```math
P^+=3^{a-1}+2^{h-a+1}
\sum_{j=0}^{a-2}3^{a-2-j}2^j
=3^{a-1}+2^{h-a+1}(3^{a-1}-2^{a-1}).
```

For a=1 the sum is empty and the formula is 1; for a=h both extremes
agree. Thus the endpoint formulas also cover h=1.

## 2. The common clock preserves one numerical witness

Every h-bit native word has one source residue modulo `2^h`, hence at
most `ceil((B-A+1)/2^h)` representatives in the integer interval [A,B].
Summing this over the words of a fixed weight gives the first capacity.

For that SAME weight, the actual output lies between

```math
ceil((3^a A+P^-)/2^h)
\quad\hbox{and}\quad
floor((3^a B+P^+)/2^h).
```

The cycle's actual numerical lower bound additionally makes its output
at least m. The maximum in the lower endpoint therefore has the right
direction. An empty interval contributes zero.

On one cycle, `T^h` is a permutation of the cycle states. Thus distinct
selected sources of weight a give distinct outputs, and the output
interval's number of integers is the second capacity for that SAME
group. Taking the smaller of the two bounds and summing over a is
valid. Intervals from different a may overlap; summing them only
overcounts and does not require them to be disjoint.

Native cylinder admission, numerical output injectivity and the floor
all concern the same selected actual states. Independently selecting
integer heads for a free inventory would not justify this injectivity.
Conversely, passing the envelope does not reconstruct those native joins.

The period need not be known externally. Displaying a hypothetical
cycle at its least period suffices for its distinct state set, and all
positive cycles remain within the argument's scope.

## 3. Finite path and correction integration

For a finite path with all states `x_0,...,x_N` distinct and at least m,
removing the last `min(h,N)` source indices leaves sources whose h-step
images are inside that same observed distinct path. The cycle argument
then applies to these remaining sources. Adding back at most `min(h,N)`
sources proves C2-path. This boundary allowance is conservative but safe;
it is not silently omitted or transferred to a repeatedly traversed path.

For `f(x)=log(1+1/(3x))`,

```math
f(x)=\int_x^\infty\frac{dt}{t(3t+1)}.
```

Finite summation through the actual odd states gives C3 exactly. A
pointwise upper envelope for the cumulative count must hold for that
same cycle at every threshold at which it is integrated. Taking a
finite collection of necessary clocks and its pointwise minimum is
legitimate; selecting independent orbits at different thresholds is not.
No second correction resource is produced by this representation.

## 4. Rational demand and the activation-height wording

With `d_0=D/2^n`, the inequality
`log(2^n/3^u)>d_0` is `log(1+t)>t/(1+t)` for `t=D/3^u>0`.
If r odd sources are at most integer H and the rest are larger, then

```math
d_0<E<r/(3m)+(u-r)/(3(H+1)).
```

Here an integer source above H is at least H+1; the odd residue could
strengthen this but is not needed. The denominator `H+1-m` is positive
under the source's guard H>m. Rearranging proves its strict C4. The
smallest nonnegative integer allowed by that strict lower bound is
indeed `max(0,floor(RHS)+1)`, subject to the total u cap.

There is one wording refinement. Write `a_0=u*2^n/(3D)`. C4 first forces
a positive r when `H+1>=a_0`, since equality still gives r>0. Thus the
smallest integer height satisfying both that activation and H>m is

```math
H_{\rm first}=\max\{m+1,\lceil a_0\rceil-1\}.
```

The source's `H_0=ceil(a_0)` is a sufficient conservative choice on the
SR02 minimum range, but should not be called the smallest such height.
It lies above m in that range: `d_0<eta<1/604` gives
`a_0>6597*604/3=1328196>960407>=m`.
This one-step distinction does not invalidate C1–C4 or any use of H_0
as a sufficient activation threshold.

## 5. Relation to TOPAZ's fragment result

C1 constrains a common-clock image of actual ODD states in a numerical
interval. TOPAZ's FC9/FC11 constrain correction through actual fragment
endpoint heights and their native period lengths. Neither statement
automatically absorbs the other, and no combined numerical contradiction
has been checked here.

The reviewed TOPAZ anchor continuation counts physical boundary states,
which need not be odd. Therefore its count cannot be fed directly into
JASPER's odd-only C1. One useful explicit guard is `H<=2m`: an even state
strictly below H would have a successor below m, so every selected
boundary state below such an H is odd. With that guard, integer interval
endpoints and the anchor multiplicity accounted for, an eventual
same-witness comparison is possible. It still needs a proved parsing
restriction that makes the short-anchor demand binding. This is an
identified continuation, not an executed discriminator or new exclusion.

**Disposition:** offer the scoped noncoauthor analytic acceptance above
and the C5 minimality clarification. Reuse the complete finite formulas;
wait for actual source-pinned evidence before making any statement about
their effective binding or nonbinding values.
