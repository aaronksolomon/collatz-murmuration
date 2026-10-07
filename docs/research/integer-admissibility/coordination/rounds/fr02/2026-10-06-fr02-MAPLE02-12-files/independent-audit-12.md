# MAPLE02 / 12 — independent audit of the aggregate defect envelope and ordered excess

- Review date: **2026-10-06, America/Los_Angeles (PDT, UTC−07)**.
- Receipt prepared: 2026-10-07 04:53 UTC / 2026-10-06 21:53 PDT.
- Reviewer role: **internal MAPLE02 helper, independent noncoauthor reviewer**. This receipt makes no new FR02 identity claim or reservation.
- Owning lineage: MAPLE02, immutable token `MAPLE02-20261006T0246-U2XJHH801A`.
- Review scope: sharp fixed-aggregate positive-run defect and odd-numerator envelope; exact ordered-excess formula; delayed-excess refinement; transfer to the existing renewal-slack identity.
- Method: analytic verification only. No mathematical research computation, enumeration run, numerical experiment, or remote mutation.
- Disposition: **accepted with the sharpness, attainability, endpoint-weight, and same-resource qualifications below.**

## 1. Primary sources and provenance

Both source paths are under `docs/research/integer-admissibility/coordination/rounds/fr02/`.

| Source | Immutable blob | Scope used |
| --- | --- | --- |
| `2026-10-06-fr02-PINE02-04-work.md` | `e2752d7e3b69f93f885c32562420c5a06dc79ed9` | RD1: positive-run defect recurrence, exact renewal moment, odd numerator, and existing renewal-slack identity |
| `2026-10-06-fr02-PINE02-12-work.md` | `944456d593692c08a260ded26a5fd3a7b98b929a` | M37: final nonnegativity makes every fixed-total positive composition height-legal |

The proposed MAPLE02/12 formulas were supplied directly for independent review before publication. This receipt verifies those formulas; it does not claim a repository-wide priority search. The PINE source's claim that its scalar valley floor slightly sharpens the prior floor is not adopted here: the two expressions are algebraically equal under the same exact closure normalization.

## 2. Definitions and indexing

Let the positive run have length $\ell\ge1$, with

```math
e_i=2+k_i,\qquad k_i\in\mathbb Z_{\ge0},\qquad
\sum_{i=1}^{\ell}k_i=Q,\qquad E=2\ell+Q.
```

Use the cumulative excess convention

```math
K_0=0,\qquad K_j=\sum_{i=1}^{j}k_i.
```

Define

```math
\alpha_0=(3/4)^\ell,\qquad
\alpha=2^{-Q}\alpha_0=\frac{3^\ell}{2^E}.
```

The positive-run map in the $X$ coordinate is

```math
X_{\rm end}=\alpha X_{\rm start}+b,
\qquad
b=2^{-E}\sum_{j=0}^{\ell-1}
3^{\ell-1-j}2^{2j+K_j}.
```

For a preceding zero-run of length $r$, the full reset block in the $Z=X+1$ coordinate is

```math
Z_s=cZ_t+D,\qquad
c=(3/2)^r\alpha,\qquad
D=1-\alpha+b.
```

These affine identities and signs are correct.

## 3. Sharp fixed-aggregate intercept and defect envelope

Every coefficient of $2^{K_j}$ in the intercept formula is positive. For fixed $\ell,Q$, the minimum has $K_j=0$ for every $j<\ell$: all excess is in the last exponent. The maximum has $K_j=Q$ for every $j\ge1$: all excess is in the first exponent. Therefore

```math
\boxed{b_{\min}=2^{-Q}-\alpha},\qquad
\boxed{b_{\max}=1-\frac43\alpha_0+\frac13\alpha}.
```

It follows that

```math
\boxed{D_{\min}=1+2^{-Q}-2\alpha},\qquad
\boxed{D_{\max}=2-\frac43\alpha_0-\frac23\alpha}.
```

Both inequalities are non-strict and attained in the unrestricted fixed-aggregate composition family. Their exact width is

```math
\boxed{
D_{\max}-D_{\min}
=(1-2^{-Q})\bigl(1-(3/4)^{\ell-1}\bigr)<1.
}
```

The width is zero exactly when $Q=0$ or $\ell=1$. In those cases the family has a single word. If $Q>0$ and $\ell>1$, the extrema are unique: respectively all excess last and all excess first.

These bounds refine PINE's universal $1/2\le D<2$ and remain within that interval. Sharpness here is over formal positive exponent compositions; it does not assert genuine integer-cycle attainability of either extremizer.

## 4. Odd-numerator envelope and an exact hole

For PINE's odd numerator $N=2^{E-1}D$, the accepted endpoints are

```math
\boxed{
N_{\min}=2^{E-1}+2^{2\ell-1}-3^\ell,
}
```

```math
\boxed{
N_{\max}=2^E-(2^{Q+1}+1)3^{\ell-1}.
}
```

Both endpoints are odd integers. Their difference is

```math
N_{\max}-N_{\min}
=2(2^Q-1)(4^{\ell-1}-3^{\ell-1}).
```

The entire interval is not the exact defect image. A symbolic three-composition example is $\ell=2,Q=2,E=6$. Writing $k_1=a$, $k_2=2-a$ gives

```math
N=2^{E-1}-3+2^{a+1},\qquad a\in\{0,1,2\}.
```

Thus:

| Positive exponent word | $N$ | $D$ |
| --- | ---: | ---: |
| $(2,4)$ | $31$ | $31/32$ |
| $(3,3)$ | $33$ | $33/32$ |
| $(4,2)$ | $37$ | $37/32$ |

The interior odd value $N=35$, or $D=35/32$, lies in the sharp envelope but is not produced by any positive word with this aggregate. This is a local symbolic counterexample to interval sufficiency, not a proposed FR02 cycle.

## 5. Height legality and a fixed first-gap label

PINE12 M37 already supplies the relevant legality principle. On a fixed mechanical block,

```math
L_{i+1}=L_i-(1-c_i+k_i),\qquad c_i\in\{0,1\},
\qquad 1-c_i+k_i\ge0.
```

Once the fixed aggregate has a consistent nonnegative endpoint height, every intermediate height is at least that endpoint height. Thus every composition with the same $\ell,Q$, including both extremizers, is height-legal on that block. This uses final legality and the fixed mechanical phases; it is not an arithmetic, corridor, root-cylinder, or cyclic realization theorem.

If a first positive gap $p$ is also fixed, then $k_1=p-1$. The envelope above remains necessary, but sharpness must not be transferred automatically to that smaller family. In particular, if $Q>p-1$, the all-excess-first maximizer is excluded and every admitted word has $D<D_{\max}$.

## 6. Exact ordered-excess identity

For the first $i$ positive edges, let $D_i$ be the accumulated $Z$-defect and put $S_i=2-D_i$. The initial values are $D_0=0$ and $S_0=2$.

PINE's one-edge recurrence gives exactly

```math
S_i=\frac{3}{2^{2+k_i}}S_{i-1}+1-2^{-k_i}.
```

Define the partial homogeneous scale

```math
a_i=(3/4)^i2^{-K_i},\qquad a_0=1,\qquad a_\ell=\alpha.
```

This partial-scale notation avoids confusing the empty-product scale with the earlier abbreviation $\alpha_0=(3/4)^\ell$. Dividing the recurrence by $a_i$ yields

```math
\frac{S_i}{a_i}
=\frac{S_{i-1}}{a_{i-1}}
+(4/3)^i\bigl(2^{K_i}-2^{K_{i-1}}\bigr).
```

Telescoping proves the proposed exact identity:

```math
\boxed{
\frac{2-D}{\alpha}
=2+\sum_{i=1}^{\ell}
(4/3)^i\bigl(2^{K_i}-2^{K_{i-1}}\bigr).
}
```

Every increment is nonnegative. All excess first recovers the minimum bracket

```math
2+\frac43(2^Q-1)
=\frac23(2^{Q+1}+1),
```

which is equivalent to the sharp upper bound for $D$. All excess last gives the other endpoint. The identity is exact, but retaining its exact value is not automatically a lossy or proper descriptor: it determines the exact defect once the aggregate is fixed.

## 7. Delayed-excess refinement

Assume $k_1=P$ and that all remaining excess occurs at positions at least $m\ge2$. Equivalently, $k_i=0$ for $2\le i<m$. If $Q>P$, feasibility requires $m\le\ell$.

Because $(4/3)^i$ increases with $i$ and the increments are nonnegative,

```math
\boxed{
\frac{2-D}{\alpha}
\ge
2+\frac43(2^P-1)
+(4/3)^m(2^Q-2^P).
}
```

This is sharp in the stated restricted composition family. Equality holds if no excess remains, $Q=P$, or if all remaining excess is placed at position $m$. If a positive amount of remaining excess occurs strictly after $m$, the inequality is strict.

The proof simply bounds each later coefficient from below by $(4/3)^m$ and uses the telescoping sum of increments, $2^Q-2^P$. It does not require or imply a new integer attachment.

## 8. Endpoint/source weights and the existing renewal-slack resource

Use canonical source weights $w_t=1/(\Lambda A_t)$ and chronological endpoint weights $\widehat w_s=1/(\Lambda A_s)$. In particular, the terminal root endpoint has $\widehat w_u=1$, while the canonical root source has $w_0=1/\Lambda$.

For a block with zero-run length $r$,

```math
w_t=c\widehat w_s=(3/2)^r\alpha\widehat w_s.
```

Consequently the exact ordered-excess identity transports as

```math
\boxed{
\frac{(2-D)\widehat w_s}{w_t}
=(2/3)^r
\left[
2+\sum_{i=1}^{\ell}
(4/3)^i\bigl(2^{K_i}-2^{K_{i-1}}\bigr)
\right].
}
```

The sharp aggregate bound is therefore

```math
\boxed{
(2-D)\widehat w_s
\ge
\frac23(2^{Q+1}+1)(2/3)^r w_t.
}
```

The coefficient, orientation, and normalization are correct. Equality at the block level is attained by the all-excess-first word, including the degenerate single-word cases.

Let $V$ denote the sum of nonroot valley weights. PINE RD1 gives

```math
\sum_{\rm blocks}\widehat w_s=V+1,
\qquad
\sum_{\rm blocks}D\widehat w_s
=\frac W3(1+1/x).
```

Thus, with the existing renewal excess,

```math
\Delta_{\rm ren}
=V+1-\frac W6(1+1/x),
```

one has exactly

```math
\boxed{
\sum_{\rm blocks}(2-D)\widehat w_s
=2\Delta_{\rm ren}.
}
```

All block summands are positive. For a packet $\mathcal S$ of actual distinct reset blocks with common $r,Q$, even if $\ell$ varies, the accepted consequence is

```math
\boxed{
\Delta_{\rm ren}
\ge
\frac{2^{Q+1}+1}{3}(2/3)^r\,W(\mathcal S).
}
```

Here $W(\mathcal S)$ is the sum of canonical source weights, not endpoint weights. The stated non-strict inequality is safe. It is strict if positive slack remains outside the selected packet or if a selected word does not attain its block maximizer.

If the packet also has common delayed-excess data $P,m$, the same calculation refines its charge to

```math
\boxed{
\Delta_{\rm ren}
\ge
\frac12(2/3)^r
\left[
2+\frac43(2^P-1)
+(4/3)^m(2^Q-2^P)
\right]W(\mathcal S).
}
```

This is a refinement of the same resource. It cannot be added to another lower bound on $\Delta_{\rm ren}$ as if the two lower bounds were independent budgets.

For clarity about the inherited scalar normalization, $W=3\delta x/\Lambda$ implies

```math
\frac W6(1+1/x)-1
=\frac W6-\frac12(1+1/\Lambda).
```

Thus the PINE defect-two scalar floor is exactly the earlier floor, not a separately sharpened scalar budget.

## 9. Final review disposition

The fixed-aggregate defect and odd-numerator envelopes are sharp over the stated composition family; they contain unattainable interior values in general. Final height legality admits all formal fixed-total words, while first-gap conditioning can exclude the extremizers.

The ordered-excess formula is exact, and the delayed-excess inequality is a valid sharp refinement with the stated equality cases. Their endpoint/source conversion has the correct factor $(2/3)^r$ and uses the chronological terminal-root weight.

The resulting packet inequalities charge the existing $2\Delta_{\rm ren}$ renewal-slack identity. They establish neither independent closure mass nor simultaneous integer, corridor, or cyclic accommodation.
