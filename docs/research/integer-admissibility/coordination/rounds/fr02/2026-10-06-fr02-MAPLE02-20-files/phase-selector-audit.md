# MAPLE02 / 20 — independent audit of the fine source-phase interface

- Review date: **2026-10-06, America/Los_Angeles (PDT, UTC−07)**.
- Receipt prepared: 2026-10-07 06:50 UTC / 2026-10-06 23:50 PDT.
- Reviewer: **internal MAPLE02 helper, independent noncoauthor reviewer**. No separate FR02 identity, reservation, or claim is made.
- Owning lineage: MAPLE02, immutable token `MAPLE02-20261006T0246-U2XJHH801A`.
- Disposition: **accepted as an exact interface for the stated source congruence and nonroot corridor predicates**.
- Scope: the corridor-to-phase algebra, uniqueness, the sixteen-lift bound, and a limited primary-source comparison. This receipt does not audit the numerical stock or feasibility of a separate MAPLE20 control.
- Resources: analytic reasoning and source inspection only. No candidate lift, phase list, integer trajectory, or word enumeration was run.

## 1. Sources and prior boundary

All FR02 paths below are under `docs/research/integer-admissibility/coordination/rounds/fr02/`.

| Source | Exact blob | Material inspected |
| --- | --- | --- |
| `fr02-direct.md` | `c58ea2b48bbd69749294a8dd021af32f78776170` | Previously checked canonical target, phase coordinates, coprime row, and root/nonroot distinction |
| `2026-10-06-fr02-MAPLE02-19-work.md` | `1c82ef278b6f76c06c19e844c282714132b8e99a` | Published source fetched for this review; root-sensitive containing interval at $X_{\rm lo}$ |
| `2026-10-06-fr02-ASH02-22-work.md` | `f4e7a7eac4932ba790fac6692df3a7a089b2dcd9` | Directly inspected RLC.8–14: reset-state log-ratio error below one quarter and nearest-integer recovery |
| `2026-10-06-fr02-ASH02-25-int.md` | `fca4f649d3a721ee26bba0e72248861f51003ae4` | Directly read handoff; preserves the RLC1 nearest-integer reset-ratio principle and its clock scope |
| `2026-10-06-fr02-WILLOW02-16-work.md` | `443ee764706dc2e1e7b5ad6abe436a01ca5fa4f0` | Directly read AQ1; future-cylinder absorption, triadic locality, and common-anchor clock/congruence boundary |
| `2026-10-06-fr02-WILLOW02-17-work.md` | `1991b1bc4185039e887ed14b6308800d3607dbe2` | Directly read AQ2; same-anchor incidence and conditional finite clock bands |

ASH22 already provides the closely related logarithmic precision principle: for two actual reset states, the appropriately scaled log ratio differs from the integral $J$-difference by less than $1/4$, making that integer recoverable by nearest-integer rounding. ASH25 preserves this in its durable handoff.

The formula below is the direct fixed-root $X/x$ specialization of the old canonical corridor and $u\log_2\Lambda<1/4$. No novelty is claimed for logarithmic phase precision, nearest-integer recovery, or the idea that one actual integer cannot occupy two disjoint fine corridors.

The inspected WILLOW sources address common-anchor congruence and clock coupling. They do not by themselves provide the needed occupancy or matching in the source-lift graph below. Their conditional high-future carrier is not identified with the present selected population. No blanket acceptance of adjacent ASH or WILLOW claims, or exhaustive priority search, is implied.

## 2. Exact corridor equivalence

Fix a positive root $x$, a source height $h$, and a positive integer $X$. Put

```math
\lambda=\log_2\Lambda>0,\qquad
Y=u\log_2\frac{X}{2^h x}.
```

For an ordinary canonical phase $0\le t<u$, write $q=q_t=[zt]_u$ with $0\le q<u$. Its scale is

```math
A_t=2^{h+q/u}\Lambda^{-t/u}.
```

For a nonroot source, taking logarithms of the strict corridor gives the exact equivalence

```math
A_t x<X<\Lambda A_t x
\quad\Longleftrightarrow\quad
0<Y-q+t\lambda<u\lambda.
```

The target supplies $u\lambda<1/4$. Therefore every eligible phase satisfies

```math
-t\lambda<Y-q<(u-t)\lambda,
\qquad
|Y-q|<u\lambda<\frac14.
```

In particular, $q$ is the unique nearest integer to $Y$.

The nearest-integer statement is **necessary**, not the whole corridor test. After finding that candidate integer, the exact asymmetric inequality $0<Y-q+t\lambda<u\lambda$ must still hold.

## 3. Ordinary phase range, inversion, and the root boundary

The candidate $q$ is an ordinary integer in $\{0,\ldots,u-1\}$. It is not obtained by rounding $Y$ and then reducing the answer modulo $u$. A nearest integer outside that range gives no canonical phase in this interface.

Because $\gcd(z,u)=1$, an eligible $q$ determines exactly one chronological phase:

```math
t=[z^{-1}q]_u,\qquad 0\le t<u.
```

Thus a fixed triple $(x,h,X)$ has at most one phase satisfying the nonroot corridor.

If no integer lies within $1/4$ of $Y$, there is no eligible phase. A half-integer rounding tie cannot occur for an eligible phase. If the candidate $q$ lies in the wrong mechanical cell, the source is also ineligible for the declared cell.

The actual canonical root has separately prescribed height and state, and its corridor equality must not be replaced by the nonroot strict inequality. In the present source application, the declared nonroot/head buffer removes $t=0$ and any other excluded phase. The outgoing endpoint buffer must be checked for the actual representative length being retained; this graph does not silently transfer one block length's buffer to another.

## 4. At most sixteen integer lifts per coarse code at the lower root

Now fix $x=X_{\rm lo}=2^{71}+3$, a height $h$, and one common mechanical cell. Let $I$ be the common containing numerical interval from MAPLE19. It satisfies

```math
\operatorname{diam}I<2^{h+66}.
```

Suppose one coarse code fixes a single source residue

```math
X\equiv\rho\pmod{m},
\qquad m=2^{h+62}.
```

The possible integer lifts inside the containing interval are

```math
\mathcal L_{\rho,h,I}
=(\rho+m\mathbb Z)\cap I.
```

Since $\operatorname{diam}I<16m$, there are at most sixteen such integers. Seventeen distinct points in one residue progression would have span at least $16m$, contradicting the strict diameter bound.

Each lift has at most one eligible phase by Sections 2–3. Consequently this code has at most sixteen source-lift/phase pairs satisfying the congruence, common-cell placement, and fine corridor predicates.

This is only a bound. It asserts neither that any lift exists nor that any eligible phase survives. If a coarser descriptor represents a union of several source residue classes, the single-class sixteen-lift bound must be applied to each retained class rather than silently to their union.

## 5. Exact graph of the retained source predicates

For each candidate lift $X$, define the candidate nearest integer $q(X)$ only when its distance from $Y(X)$ is below $1/4$. A source-lift edge exists exactly when all of the following retained predicates hold:

- $X$ belongs to the declared source progression and containing interval;
- $q(X)$ is in the ordinary canonical range and the prescribed mechanical cell;
- $t(X)=[z^{-1}q(X)]_u$ satisfies the declared source and endpoint buffers;
- $0<Y(X)-q(X)+t(X)\lambda<u\lambda$.

The resulting graph is exact for those predicates. It is a necessary interface for a genuine source assignment.

Additional genuine-target tests can only delete edges. These include oddness and any applicable three-adic-unit condition, the exact integer future prefix, terminal positive-edge or complete-word requirements, total-excess and endpoint requirements, incoming genealogy, and the chosen head.

A source congruence for a saturated code need guarantee only the pre-saturation prefix certified by its retained precision. The saturation symbol must not be promoted automatically to positive-gap status or exact valuation at the terminal edge, a complete $Q$-word, or an admissible incoming history. In particular, a coarse-control integer may be divisible by three unless that target predicate has actually been imposed.

## 6. What remains unresolved

The interface uses one fixed root and height and does not select a root, a surviving head, a compatible global height field, or a compulsory paired carrier. It does not prove a lower edge count, a matching that fills all requested codes, an upper weighted deficit for a specified stock, or compatibility of local paths at shared phases.

The nearest-integer recovery is state-to-phase information once $X$ is already supplied. It does not supply the integer state, reconstruct an entire future word, or create an independent closure resource.

The useful handoff is precise: after coarse capacities survive, retain actual integer lifts and their unique possible fine phases, then test the remaining occupancy and common-path conditions on the same carrier. The underlying log-precision principle is prior infrastructure; the stated sixteen-lift graph is a scoped derived interface, not a claimed new general decoder or a row exclusion.

## 7. Uniform scalar-root strip extension

The local MAPLE20 main draft's PI-A/PI-B restatement was read directly and agrees with Sections 2–6 above. The following extension was then checked independently. It does not re-audit the separate control stock or its mass lower-bound proof.

Retain the fixed-row $\Lambda$ and let

```math
X_{\rm lo}\le x<\frac{13}{12}2^{71}.
```

The assigned code/phase allocation and its canonical weights are independent of $x$: the formula $w_t=2^{-h-q_t/u}\Lambda^{t/u-1}$ contains only the phase, height, and fixed row. Coarse source integer representatives may be chosen anew in $J_{C,h}(x)$ for each root. This is a parameterized family, not a claim that one fixed list of integers lies in the envelopes for every root simultaneously. The existing lower-width existence proof remains available because $x\ge X_{\rm lo}$.

On this strip,

```math
W(x)=\frac{3\delta x}{\Lambda}
<13\cdot2^{29}<7\cdot10^9.
```

For $\theta=7781/5440000$, the exact comparison $7781\cdot699=5438919<5440000$ yields

```math
\theta W(x)<\frac{W(x)}{699}
<10{,}020{,}000
<10{,}212{,}000<M_{\rm phase},
```

where the last mass floor is an input from the separate audited control. The existing formal OE budget continues to fit: its assigned phase mass and prices are unchanged while $W(x)/10$ is nondecreasing in $x$.

The root-sensitive containing interval also obeys, uniformly,

```math
\operatorname{diam}I_{C,h}
<\frac{\Lambda x}{35}2^h
<\frac{104\Lambda}{105}2^{h+66}
<2^{h+66},
```

since $\Lambda<1.001$ and $104\cdot1001<105\cdot1000$. Thus the **sixteen-lift bound holds throughout this whole strip**, with the same source projection modulus $2^{h+62}$. The fine-phase equivalence and uniqueness proof apply at each fixed root separately. This remains a bounded scalar-root statement, not an all-root constant.

### The lower endpoint cannot carry the canonical head

The scalar root $X_{\rm lo}=2^{71}+3$ itself fails the canonical prefix-height condition. Directly,

```math
3X_{\rm lo}+1=2(3\cdot2^{70}+5),
```

with odd parenthesized factor, so $e_0=1$ and $X_1=3\cdot2^{70}+5$. Next,

```math
3X_1+1=16(9\cdot2^{66}+1),
```

again with odd factor, so $e_1=4$. Therefore $B_2=5$. As $3/2<n/u<2$,

```math
L_2=\left\lfloor\frac{2n}{u}\right\rfloor-B_2
=3-5=-2.
```

This forbids attachment of the genuine nonnegative-height canonical head at that root. It does not assert that $X_{\rm lo}$ could not appear as some other noncanonical phase of a hypothetical cycle.

The control family's declared omission of all actual head/root-prefix attachments is therefore substantive. Uniform scalar nonvacuity and the phase-lift interface do not establish full-target survival anywhere in the strip. No assertion is made that another root in the strip admits a head, a complete incoming word, or global closure.
