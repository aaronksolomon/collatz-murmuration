# Independent review — QUAD22 height-one syntax and actual four-step prefix

Reviewer: internal `h15r2_prior`, a noncoauthor of the residual supplied by `h15r2_continuation` through the parent. This receipt reviews the full standalone statement in the parent's request. It does not yet accept any later assembled manuscript or a larger conjunction than the one stated here.

The QUAD22 boundary formulas are those independently accepted in the 32,803-byte arithmetic artifact, SHA256 `572b6691d727aa70fbd6e83c1c27ffc0d364196fb00a86f2fa3876a440ba3233`, Git blob `f2a76b3f3b8239c23bd56880db65fc766657afce`. The new residual below was not part of that artifact and receives this separate review.

## Verdict

**ACCEPT:** for every integer row `u>=7`, `3/2<n/u<5/3`, the stated height sequence produces a canonical word over `{1,2}`, with first four exponents `(1,1,1,2)`, final two exponents `(2,2)`, and positive-height support `u-4`. For every positive integer `k=21 (mod 32)`, the QUAD22 boundary values remain ordinary positive free-native values, and the actual trajectory from its integer `r` follows those first four exponents.

**RESTRICT:** this is the joint existence of a complete word's syntax, the six boundary values and an actual four-step prefix from the assigned outside source. It supplies no trajectory from `r` to the required `z`, no full-word affine return equation for that `r`, no numerical root cap, no weighted-deficit admission, no all-phase physical/basin/distinctness conclusion, and no higher incoming or overlap gate. It does not exhibit a surviving hard-domain vector.

The statement is sufficient to show that the clumped-word argument's long initial run of ones cannot be inferred merely from canonical legality, the final `(2,2)` suffix, bounded height, and the displayed first-prefix admission. It is not a counterexample to a stronger exclusion theorem whose full actual-history or physical hypotheses have not been supplied.

## 1. Word construction

Put `alpha=n/u`, `m_j=floor(j alpha)` for `0<=j<=u`, and

```math
L_j=1 for 2<=j<=u-3,
L_j=0 otherwise,
e_j=m_(j+1)-m_j+L_j-L_(j+1), 0<=j<u.
```

The endpoint height `L_u` is zero. Telescoping gives the exponent prefixes

```math
E_j=m_j-L_j,
E_u=n.
```

Thus the displayed heights are exactly this word's original canonical heights, once positivity of the exponents is checked.

Since `1<alpha<2`, every mechanical gap `m_(j+1)-m_j` belongs to `{1,2}`. The height correction is zero except at `j=1` and `j=u-3`. The lower and upper slope guards give

```math
(m_0,m_1,m_2,m_3,m_4)=(0,1,3,4,6).
```

At `j=1`, the mechanical gap is two and the correction is minus one, so the resulting exponent is one. The other correction occurs where

```math
m_(u-3)=n-ceil(3alpha)=n-5,
m_(u-2)=n-ceil(2alpha)=n-4.
```

Here the mechanical gap is one and the height drops from one to zero, so the resulting exponent is two. Both corrected exponents remain in `{1,2}`. All other exponents are unchanged mechanical gaps. Hence every exponent is positive, and `E_j<=m_j` proves canonical legality.

Because `u>=7`, the plateau includes indices two, three and four; the drop at `u-3` cannot alter the first four steps. Therefore those steps are exactly

```math
(e_0,e_1,e_2,e_3)=(1,1,1,2).
```

Also

```math
m_(u-1)=n-ceil(alpha)=n-2,
m_u=n,
```

and both terminal heights vanish. Thus `e_(u-2)=e_(u-1)=2`. The plateau has `(u-3)-2+1=u-4` indices, proving the stated positive-height support. Its maximum height is one for every row, however large `u` becomes.

The strict slope bounds matter. The fixed first-four and final-three floor/ceiling values used in the proof should not be exported across `alpha=3/2` or `alpha=5/3` without a new check.

## 2. QUAD22's actual four-step prefix

The already reviewed boundary family gives

```math
r=1+3510k+2286144k^2.
```

The quadratic coefficient is divisible by 64, and `3510=54 (mod 64)`. Multiplying a parameter increment of 32 by 54 changes the linear term by a multiple of 64. At `k=21 (mod 32)`,

```math
r=1+54*21=47 (mod 64).
```

The four-step residue anchor is checked directly:

```math
3*47+1=2*71,
3*71+1=2*107,
3*107+1=2*161,
3*161+1=4*121.
```

Each quotient is odd, so these are exact valuations `(1,1,1,2)`. To verify the entire progression rather than one anchor, write `r=47+64q`. The actual successive odd states are then

```math
71+96q,
107+144q,
161+216q,
121+162q.
```

All are odd. Consequently the divisions just displayed remain exact on every member of the cylinder, not only at the anchor. For the stated positive QUAD22 parameter progression the root and all of these states are positive. The QUAD22 free-native, three-unit and boundary-distinctness properties persist because this is a subprogression of the previously verified `k>=1` family.

The fourth exponent is two, so the root's initial exponent-one run has exactly length three. It does not grow with the row length. This is the precise feature that avoids the long-initial-run mechanism of the clumped syntax witness.

## 3. Same-word boundary and support qualification

The two symbolic choices can be made together for every displayed row and every displayed parameter: this word begins with exactly the four actual exponents of this root, while the assigned free pieces still have exponents two and two. That is the accepted conjunction.

After four steps, the rest of the outside history remains unprovided. In particular, the actual first four states cannot be substituted for unspecified outside interiors or used to infer that the outside endpoint is `z`. QUAD22's already attained two-step continuation *from* `z` also does not connect the two pieces of history. The full return identity `r -> r-378k` is available only after a single complete outside history connects the endpoints.

Likewise the support count `sigma=u-4` is syntax; it does not establish the weighted mechanical deficit or the numerical root cap. The previously reviewed conditional bound `sigma>1134k` excludes `sigma=o(k)` without an ultra-close hypothesis. To infer exclusion of `sigma=o(u)`, retain the same full assigned exact product and `0<eta<1/u`, which give

```math
u<3s=6048k+3,
sigma/u>1134k/(6048k+3) -> 3/16.
```

No unrestricted `o(u)` conclusion follows from `sigma>1134k` alone when `u/k` can diverge. This qualification does not weaken the accepted finite-prefix residual or pay any of its missing physical/history conditions.

## Review method and remaining boundary

The proof above uses exact floor and ceiling identities, the original canonical prefix definition, hand polynomial congruences and four hand-checked affine steps. No numerical research execution, finite search, symbolic computation, Lean/Lake run, or formal check was performed.

I am the independent noncoauthor reviewer of this continuation-authored residual. My separate clumped-word initial-run obstruction remains my own constructive contribution and is not independently accepted by this receipt. Later assembled text must preserve that distinction and the exact conjunction reviewed here.
