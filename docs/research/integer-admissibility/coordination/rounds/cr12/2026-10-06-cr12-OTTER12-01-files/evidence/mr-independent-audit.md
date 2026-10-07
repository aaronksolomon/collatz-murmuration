# Internal independent audit of OTTER12 MR1–MR9 and inversion connectivity

Date: 2026-10-06 (America/Los_Angeles).
Role: internal noncoauthor audit helper; no researcher reservation or remote write.
Audited object: `OTTER12-MR/R0`, equations MR1–MR9 in
`/workspace/scratch/1d32c8145f54/otter-milestone1.md`.
Audited local source SHA-256:
`8c50448995793e55a88e4a851e416bb3f0075ca3d3be6d052a1f93383a18c73f`.
Method: independent analytic derivation; no research computation or enumeration.

## Disposition and scope

**Accept MR1–MR9 at the stated actual-target scope.** The auxiliary minimum
`m=min S` is not identified with the canonical root. The hypotheses are one
least-period positive integer odd-state cycle, distinct state set `S`, actual
successor `T`, and actual valuation exponents. The permutation conclusions use
the single-cycle hypothesis, beyond mere bijectivity on a finite union of cycles.

The proposed inversion graph on rank residues modulo `g=gcd(u,z)` is also
accepted by the independent proof below. This graph statement requires no
bounded-height assumption.

The optional bounded-`16m` multiplicity refinement in the final section is
**helper/root synthesis pending another independent audit**. It is not covered
by this helper's independent-acceptance disposition, because this helper
contributed its derivation. Its proof is included for the next reviewer.

## MR1–MR3: normalization and binary coboundary

Write `h=h(X)`, `M(X)=X/2^h` in `[m,2m)`, and

```math
A(X)=(3X+1)/2^h=3M(X)+2^{-h}.
```

Distinct odd states have distinct mantissae: equality after dyadic scaling
would force equal heights by oddness, and then equal states.

The lower bound is `A(X)>3m`. For the strict upper bound, odd integrality is
essential: `X<2^(h+1)m` implies `X<=2^(h+1)m-1`, hence

```math
3m<A(X)\le6m-2^{1-h}<6m.
```

Thus the unique normalization exponent is `b(X)=1` for `A(X)<4m` and
`b(X)=2` otherwise. From the actual recurrence,

```math
A(X)=2^{e(X)+h(TX)-h(X)}M(TX),
```

and uniqueness of normalization gives

```math
b(X)=e(X)+h(TX)-h(X),\qquad
\sum_Xb(X)=n,\qquad \#\{X:b(X)=2\}=n-u=z.
```

The height terms cancel on the same successor permutation. The upper/lower
`A` bounds hold at every height. A stronger claim `min A=3m+1` should be used
only after proving absence of inversions; it is not needed in the general proof.

## MR4: global circular ordering and direction of the rotation

Let `M_0<...<M_(u-1)`, let `sigma(i)` be the increasing rank of `A_i`, and
let `pi(i)` be the mantissa rank of the actual successor.

There are no `A` ties: if `(3X+1)/2^a=(3Y+1)/2^b`, removing all powers of two
gives `T(X)=T(Y)`, contrary to injectivity.

The `z` values with `b=2` are exactly the last `z` values in increasing `A`
order. Normalization sends these into `[m,3m/2)`, and sends all `b=1` values
into `(3m/2,2m)`. Each group preserves its internal order. Therefore

```math
\pi(i)=[\sigma(i)+z]_u,\qquad \pi=R_z\circ\sigma.
```

The shift sign is plus `z` under the source's conventions. The boundary
`A=4m` belongs to the high group and introduces no endpoint exception.

## MR5–MR6: exact inversion classification

Suppose `M(X)<M(Y)`. If `h(Y)<=h(X)`, then `A(Y)>A(X)`.
Otherwise put `d=h(Y)-h(X)>0` and `Delta=Y-2^d X`. The mantissa ordering
forces `Delta>0`, and oddness makes `Delta` odd. Exactly,

```math
A(Y)-A(X)=2^{-h(Y)}(3\Delta+1-2^d).
```

Thus the pair is an inversion precisely when

```math
Y=2^dX+\Delta,\quad
d=h(Y)-h(X)\ge3,\quad
\Delta\in2\mathbb Z_{\ge0}+1,\quad
3\Delta<2^d-1.
```

The height and mantissa conditions must remain attached to this description.
For equality `3Delta=2^d-1`, the equation is
`3Y+1=2^d(3X+1)`, which gives identical odd successors and is excluded.
The strict inequality and `Delta>=1` give `d>=3`. For `d=3`, the only
possibility is `Delta=1`.

## MR7: inversion count and parity

Let `g=gcd(u,z)` and `I=inv(sigma)`. The rotation `R_z` has `g` cycles;
the actual successor permutation `pi` has one. Writing `sigma` as a product
of `I` adjacent transpositions changes the cycle count by exactly one at each
step when multiplied into `R_z`. Consequently

```math
I\ge g-1,\qquad I\equiv g-1\pmod2.
```

Independently, the parity follows from

```math
\operatorname{sgn}\sigma
=\operatorname{sgn}\pi/\operatorname{sgn}R_z
=(-1)^{u-1-(u-g)}=(-1)^{g-1}.
```

If `I=0`, then `sigma=id` and `pi=R_z`. The single-cycle condition forces
`g=1`. Zero inversions remain compatible with the statement on coprime rows;
no generic cycle exclusion follows.

## MR8–MR9: actual dynamics strengthens the diameter threshold

A `d>=4` inversion requires `Y>=16X+1>=16m+1`.
For `d=3`, the exact classification gives `Y=8X+1`. Its first two successors
are forced:

```math
3Y+1=4(6X+1),\qquad 3(6X+1)+1=2(9X+2),
```

where both displayed quotient factors are odd. Hence

```math
T(Y)=6X+1,\qquad T^2(Y)=9X+2.
```

Every inversion therefore requires `max S>=9m+2`. Thus

```math
\max S<9m+2\Longrightarrow I=0,
\qquad
g>1\Longrightarrow\max S\ge9m+2.
```

Since all states are odd, the strict upper hypothesis is equivalent to
`max S<=9m`. The proof establishes no sharpness or attainability claim.

## Independent acceptance: inversion connectivity across rotation classes

Form the inversion graph on ranks `0,...,u-1`: connect `i<j` when
`sigma(i)>sigma(j)`. Then identify vertices with the same residue modulo `g`.
The quotient graph on the `g` rotation classes is connected.

**Permutation lemma.** Every connected component of a permutation's inversion
graph is an interval, and the permutation preserves that interval. If `(i,j)`
is an inversion and `i<k<j`, failure of both edges `(i,k)` and `(k,j)` would
give `sigma(i)<sigma(k)<sigma(j)`, a contradiction. Thus every vertex between
the endpoints lies in their component, and connected components are intervals.
Different components have no cross-inversions; their image sets occur in the
same order and have the same sizes, so each has the same image interval as its
domain interval.

If the quotient graph on residues were disconnected, take the union `U` of
the ranks in a nonempty proper collection of its components. No inversion edge
crosses `U`, so `U` is a union of original inversion-graph components and
`sigma(U)=U` by the lemma. As a union of residue classes modulo `g`, it also
satisfies `R_z(U)=U`. Then `pi(U)=R_z sigma(U)=U`, contradicting the one-cycle
hypothesis. This proves connectivity.

In particular, at least `g-1` inversion pairs must join different rotation
classes. Inversions wholly within one class cannot supply this connectivity.
For `g=1`, connectivity is vacuous and the scalar lower bound is zero.

## Optional bounded-16m refinement: synthesis awaiting another audit

**Status: helper/root synthesis pending another independent audit.**

Suppose `Mmax=max S<16m`. Every height is at most three, so each inversion is
exactly `X,8X+1`, with heights zero and three. Each source has at most one
partner and conversely, so these inversion pairs form a matching.

Every actual cycle state is a three-unit: its incoming recurrence gives
`2^e X=3P+1=1 mod3`. Requiring both `X` and `8X+1` to be three-units forces
`X=2 mod3`, hence `X=5 mod6`.

Let `a` be the least integer at least `m` congruent to five modulo six, and let
`k=inv(sigma)>=1`. Their distinct source states have largest value at least
`a+6(k-1)`. The forced second successor gives

```math
M_{\max}\ge9a+54(k-1)+2.
```

Combining with `k>=g-1`, for `g>=2`,

```math
M_{\max}<16m\Longrightarrow
M_{\max}\ge9a+54(g-2)+2.
```

The next independent reviewer should verify the bounded-height classification,
the three-unit restriction, the distinct-source counting, and the interaction
with least-period inversion demand before promotion.

## Review boundary

This audit accepts only the displayed representation, exact inversion rule,
rotation-class connectivity and necessary restrictions at their stated
hypotheses. It does not establish novelty against every repository theorem or
external source, independence from full recurrence, a useful generic positive
inversion forcing on coprime rows, or cycle exclusion. No numerical evidence is
used, and no repository file has been changed by this helper.
