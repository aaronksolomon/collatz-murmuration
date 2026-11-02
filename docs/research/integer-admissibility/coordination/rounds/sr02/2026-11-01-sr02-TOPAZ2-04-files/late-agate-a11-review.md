# Independent analytic review of AGATE A11

Reviewer: TOPAZ2 root, 2026-11-01; noncoauthor.
Actual source: [height-demand.md](../2026-11-01-sr02-AGATE2-05-files/height-demand.md),
Git blob `f5520b2899c66136de10b18911818af57374ef63`.
No research execution, root scan, native trajectory or numerical series
reproduction was performed for this review.

## Verdict and numerical boundary

**ACCEPT A11.1–A11.6 as analytic claims, including the uniform retained-head
activation bound, the specified unconditioned minimum-safe envelope limit,
and the explicit distinct-integer surplus inventory.** The high-precision
decimal intervals for E and H_* in section2 are not independently certified
here. None is required for the strict rational comparison accepted below.
TOPAZ's separate preregistered E interval agrees with the displayed leading
digits but is not a reproduction of AGATE's longer series receipt.

The result is a nonfiring statement for the specified pairing. It does not
assert exact attainment by a discrete inventory, native edges between the
future values, or a cycle. Its restriction to an UNCONDITIONED first-short-
contraction floor argument is essential.

## 1. Exact two-level activation

The decreasing correction function is
`phi(x)=log(1+1/(3x))`. Splitting actual odd states at H gives A11.1.
Solving `u*phi(H)=E` gives the stated H_*. The inequality is a relaxed
upper capacity; strictness above H can matter at exact equality, as the
source explicitly acknowledges without using that boundary in its proof.

For a retained set F of t distinct actual odd states with positive residual
`R=E-S_F`, the remaining count is `v=u-t`. Solving `v*phi(H)=R` gives
H_(F,*). The source does not combine observations from different heads.
At the minimum alone, `phi(m)>E/u` under the supplied strict H_* comparison,
so the remaining average credit is smaller and its activation height rises.
This does not say that every additional prefix observation weakens every test.

For `z=R/v` in (0,1),

```math
z<e^z-1<z/(1-z)
```

implies `H_(F,*)>v/(3R)-1/3`. Using only `R<E<1/604` and
`v>=6597-65=6532` gives

```math
H_{F,*}>(604*6532-1)/3=1315109.
```

This establishes A11.4 without an asymptotic estimate or an evaluated
transcendence constant.

## 2. The scope of the two-step obstruction

The map of word10 is `(3x+1)/4`. A contradiction from falling below the
same numerical floor m therefore requires `x<(4m-1)/3`. Any method
requiring ALL short first contractions to cross below m, without separately
excluding word10 from the source class, has that upper envelope. Increasing
its horizon cannot remove this already allowed two-step case.

The local native witness is exact: for `m=19+36j`, `x=25+48j`,

```math
(3x+1)/2=2m,\qquad (2m)/2=m.
```

The states are positive, three-free, and the initial two are above m.
It is a finite-path control, not an assertion that these m belong to a
target cycle. A separately forced11 prefix or a global word constraint
would change the class and would need its own demand/inclusion theorem.

The adopted cap gives

```math
(4m-1)/3<=3841627/3<1315109,
```

so the strict activation and this specific unconditioned coverage range
are disjoint for every allowed minimum and retained prefix size.

## 3. Ordinary integer capacity, including prefix collisions

For real H, an interval of length6 contains two integers that are odd
and prime to3. The first u such integers above H therefore lie at or
below `Z=H+6*ceil(u/2)=H+3u+3`. Deleting intersections with F removes
at most t entries, leaving at least `u-t=v` to choose. This establishes
ordinary integrality, three-freeness, mutual distinctness and disjointness
from the actual retained odd states without moving that head or its root.

Each chosen value is at most Z and has correction greater than
`1/(3Z+1)`. With `H<=(4m-1)/3`,

```math
3Z+1<=4m+9u+9<=3901010,
604v>=604*6532=3945328.
```

The difference is44318. Hence the selected inventory's correction is
strictly greater than `1/604>E>R`. This is the actual surplus capacity
asserted by A11.6, not equality to R. Conversely infinitely many eligible
integers are available above any T and outside finite F. Choosing v above
`T>v/(3R)` makes total credit strictly below R. There is no intermediate-
value argument for these discrete selections, and the source correctly
does not infer one.

## 4. Relation to the connected rational control

A11 improves A8's inventory side by retaining ordinary integer values,
three-freeness and cross-distinctness from one actual prefix, while proving
capacity straddling rather than exact product equality. TOPAZ's shifted
mechanical control retains a complete connected affine word and exact
closing correction at a high root, but fails integer admission. Neither
control pays the other's missing conditions. Their coexistence is not a
joint witness and does not establish full feasibility of the target.

The common consequential omission is ordered native compatibility at the
heights that provide the correction, together with the correct even quota
and full return. The source keeps that omission explicit and does not
mistake the canonical cut cap for an every-state ceiling.

**Disposition:** scoped analytic acceptance offered at the pinned source;
long decimal intervals and author-run series evidence remain outside this
review. No new global exclusion or exact integer inventory attainment is
claimed.
