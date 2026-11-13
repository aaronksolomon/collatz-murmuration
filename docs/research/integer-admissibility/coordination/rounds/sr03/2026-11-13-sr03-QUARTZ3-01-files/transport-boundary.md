# QUARTZ3 — Coarse Q5 envelopes and exact rearrangement certificates

Author: **QUARTZ3**, 2026-11-13 (America/Los_Angeles), with material
contributions from internal task `placement_prior`. Status: **proved
supporting analysis, independently accepted; not canonical adoption**.
The [independent review](independent-review-05.md) checks this written
supplement. It belongs to [QUARTZ3/01](../2026-11-13-sr03-QUARTZ3-01-work.md)
and uses the [general profile-transport law](profile-transport.md).
No computation, trajectory execution or numerical search was run.

**Current disposition.** The count-only boundaries below concern the explicitly
selected reference envelopes. The stronger
[Q5 discrepancy proof](q5-discrepancy-repair.md) excludes all $s\le97$ and
24 exchanges; it absorbs the 15- and 20-exchange calibration checkpoints.
Those calculations are retained to distinguish a coarse certificate's stopping
point from an actual mathematical limit. Exact $K$ and exact affected-start
counts remain useful certificates for individual rearrangements beyond a
uniform count-only conclusion.

## 1. Retained setup

Use the same labeled piece-permutation model as the profile-transport proof. The Q5-R
reference has length $n=10456$, weight $u=6597$, exact minimum $m$, exact peak
$H$, height ratio $C=H/m$, and reference factor complexity $p_V(k)$. The
selected coarse bounds are

```math
H<2^{23},\qquad C<26,\qquad
p_V(k)\le2k+4\quad(1\le k\le n-4).
\tag{TB.1}
```

For a particular rearrangement let $s$ count broken reference adjacencies.
Let $r_i$ be its reference exit/next-entrance ratios in new cyclic order, and
$K$ the maximum cyclic consecutive product of the $r_i$. The transport law
and factor contamination give

```math
\max Y\le HK\le HC^{\lfloor s/2\rfloor},\qquad
p_W(k)\le p_V(k)+s(k-1).
\tag{TB.2}
```

All objects belong to this one labeled rearrangement. We do not minimize
height and contamination on different permutations. Coprime counts imply that
an integer fixed point would be a native cycle with $n$ distinct states.

## 2. The complete uniform seam-count boundary from these coarse bounds

The selected upper factor bound is strictly less than $n$ precisely when

```math
(s+2)k+4-s<10456.
```

For integral $k$ this is equivalent to

```math
k\le k_{\mathrm{fac}}(s)
:=1+\left\lfloor\frac{10449}{s+2}\right\rfloor.
\tag{TB.3}
```

For every $s\ge0$, $1\le k_{\mathrm{fac}}(s)\le5225<n-4$, so the
reference factor estimate is valid at this threshold.

The smallest height depth supplied uniformly by (TB.1) and the count-only
bound for $K$ is

```math
k_{\mathrm{ht}}(s)
:=23+\left\lceil\lfloor s/2\rfloor\log_2 26\right\rceil.
\tag{TB.4}
```

The logarithm is notation for the exact integer comparison
$26^{\lfloor s/2\rfloor}\le2^{k-23}$, not a floating-point computation.
Thus this particular uniform certificate fires exactly when

```math
k_{\mathrm{ht}}(s)\le k_{\mathrm{fac}}(s).
\tag{TB.5}
```

### All $s\le61$ are excluded

At $s=61$, use the same $k=166$ as the fifteen-exchange proof. Since
$\lfloor61/2\rfloor=30$ and $26^4<2^{19}$,

```math
\max Y<2^{23}26^{30}
<2^{23+(19/4)30}=2^{331/2}<2^{166}.
```

But

```math
p_W(166)\le336+61\cdot165=10401<10456.
\tag{TB.6}
```

An integer fixed point would instead require $10456$ distinct factors.
The same estimates hold for every smaller $s$. Therefore

```math
\boxed{\text{Every ordinary integer repair of Q5-R has }s\ge62.}
\tag{TB.7}
```

This is a necessary burden for any particular labeled piece-permutation
description, hence also for the minimum over such descriptions. It does not
assert that an integer repair exists. Since $s\le4t$ after $t$ interval
exchanges, it still implies only $t\ge16$; no unrestricted sixteen-exchange
exclusion follows.

### The selected uniform envelope stops at $s=62$

At $s=62$, (TB.3) requires $k\le164$. On the other hand,

```math
26^3=17576>16384=2^{14},\qquad
26^{31}>2^{140}\cdot2=2^{141}.
```

Consequently $2^{23}26^{31}>2^{164}$, so (TB.4) requires $k\ge165$.
No $k$ meets both parts of this certificate. The height threshold is
nondecreasing with $s$, while (TB.3) is nonincreasing; thus the count-only
certificate does not fire for any $s\ge62$.

This is an exact boundary of **this declared coarse envelope**, not a theorem
of native feasibility at $62$, a limit on the exact-$K$ test, or a limit on
stronger reference estimates. The absence of firing supplies no repaired
integer witness.

## 3. Exact seam products as an endpoint-specific certificate

Define ordinary partial products in any chosen cyclic ordering:

```math
P_0=1,\qquad P_j=\prod_{i=0}^{j-1}r_i\ (1\le j\le q),\qquad P_q=1.
```

Because the whole product is one, every cyclic interval product is a ratio
of two of these partial products. Hence

```math
K=\frac{\max_{0\le j<q}P_j}{\min_{0\le j<q}P_j}.
\tag{TB.8}
```

This gives an exact finite certificate from the specified reference cut
states and repaired order. If the reference states are written with their
common denominator, that denominator cancels in every seam ratio. No
evaluation of a repaired trajectory is required to define or verify $K$.

For any $1\le k\le n-4$ such that
$2k+4+s(k-1)<n$, an integer repair must satisfy

```math
\max Y>2^k,\qquad HK>2^k,\qquad K>2^k/H.
\tag{TB.9}
```

At the largest count-only depth this yields the necessary condition

```math
\boxed{K>2^{k_{\mathrm{fac}}(s)}/H
>2^{k_{\mathrm{fac}}(s)-23}.}
\tag{TB.10}
```

For example, the formula gives the following exact gates, not observed
repairs:

| Broken joins $s$ | $k_{\mathrm{fac}}(s)$ | Necessary exact-$K$ condition for an integer repair |
|---:|---:|---|
| $61$ | $166$ | $K>2^{166}/H>2^{143}$; incompatible with $K\le C^{30}<2^{285/2}$. |
| $62$ | $164$ | $K>2^{164}/H>2^{141}$. |
| $63$ | $161$ | $K>2^{161}/H>2^{138}$. |
| $64$ | $159$ | $K>2^{159}/H>2^{136}$. |

The last three necessary conditions can reject particular rearrangements
beyond the uniform $61$-join class if their OWN seam products fail them.
They do not assert that any such value of $K$ is attained together with the
necessary native factors or integer closure.

## 4. Exact contamination from the same broken-join positions

The union bound $s(k-1)$ can also be replaced without constructing all factors.
Let $B$ be the set of broken-edge positions in the NEW cyclic word, where
$b\in B$ denotes the edge from bit $b$ to bit $b+1$. For $s>0$, let
$d_1,\ldots,d_s$ be their positive cyclic separations, so
$\sum_i d_i=n$. A length-$k$ window is affected precisely when its start
lies in one of the intervals

```math
\{b-k+2,\ldots,b\}\pmod n,\qquad b\in B.
```

The exact number of affected starts is

```math
c_k=\sum_{i=1}^s\min\{d_i,k-1\},\qquad
c_k=0\text{ if }s=0.
\tag{TB.11}
```

**Proof.** Between two consecutive broken-edge positions at distance $d_i$,
the uncovered portion has length $(d_i-(k-1))_+$. Subtract their sum from
$n=\sum_i d_i$. The formula also handles $k=1$ and overlapping affected
windows. These are counts of affected occurrence starts, not counts of new
distinct binary factors.

The sharpened certificate is therefore

```math
\boxed{
HK\le2^k,\qquad 2k+4+c_k<n,\qquad 1\le k\le n-4
\ \Longrightarrow\ \text{no integer fixed point.}}
\tag{TB.12}
```

This keeps the exact partial-product range and the exact broken-seam
placement on one labeled rearrangement. It remains a sufficient exclusion
test. Nonrejection does not imply that the source and successor equations can
close at an ordinary integer.

## 5. Prior comparison and disposition

The exact source pins are retained in the profile-transport proof. In particular,
RWZ-R31b and its multi-band discussion already use contamination of factor
starts, while RWZ-R32 identifies exact absolute-phase mechanical factor
fibers and the sharpness of a phase-blind cardinality bound. Formula (TB.11)
is elementary coverage accounting within that existing mechanism; it is not
being promoted as a new factor theorem or as a replacement for RWZ-R32's
more detailed phase information.

The useful follow-through is the explicit conjunction with the new profile
transport quantity $K$, the proved burden $s\ge62$, and the sharp stopping
point of the selected count-only Q5-R envelope. No separate arithmetic
resource, external novelty, native survivor, or full-row exclusion is claimed.

The supporting reference is the accepted Q5-R source control and its primary
proof, blob `759a6568d21449316390bd720b64336b7fd0921c`; the canonical RWZ source
is blob `697a98dcd882bb78991d0fd5e1029f5b414854f8`. The independent review accepts the exact-$K$ and contamination claims
in this supplement; it leaves external novelty and threshold optimality unresolved.

## 6. Stronger source-ratio checkpoint: eighty-one broken joins

The primary Q5-R proof gives a stronger relationship between its own extrema
than the separate estimates selected in (TB.1). With its notation,
$\eta=2^n/3^u-1$, the root $\xi$ is the unique global minimum and

```math
0<\eta<1/604,\qquad \xi<480243,\qquad
\xi\le X_j<6(1+\eta)\xi.
\tag{TB.13}
```

These are the source's section 2 and (C24.5), blob
`759a6568d21449316390bd720b64336b7fd0921c`; no new numerical profile
evaluation is used. Since $m=\xi$, they imply

```math
C<6\frac{605}{604},\qquad
H<6\frac{605}{604}\,480243<7\cdot480243<2^{22}.
\tag{TB.14}
```

For a convenient exact power comparison, use the binomial coefficients
$\binom5j\le5^j$ and the positive geometric-series tail to obtain

```math
\left(1+\frac1{604}\right)^5
<\left(1+\frac1{100}\right)^5
<\frac1{1-5/100}=\frac{20}{19}.
```

Consequently

```math
C^5<6^5\frac{20}{19}
=\frac{155520}{19}
<\frac{155648}{19}=8192=2^{13}.
\tag{TB.15}
```

If $s\le81$, then $\lfloor s/2\rfloor\le40$. The transport law and
(TB.14)–(TB.15) give

```math
\max Y\le HK\le HC^{\lfloor s/2\rfloor}
\le HC^{40}<2^{22}(2^{13})^8=2^{126}.
\tag{TB.16}
```

Meanwhile the same labeled broken-join set satisfies

```math
p_W(126)\le2\cdot126+4+s\cdot125
\le256+81\cdot125=10381<10456.
\tag{TB.17}
```

An ordinary integer fixed point would have $10456$ distinct native states,
all below $2^{126}$, and hence $10456$ distinct length-$126$ factors.
This contradicts (TB.17). Therefore this strengthened transport checkpoint is

```math
\boxed{\text{Every ordinary integer repair of Q5-R has }s\ge82.}
\tag{TB.18}
```

Since $s\le4t$ after $t$ successive interval exchanges, every history with
$t\le20$ is excluded; any integer repair history has $t\ge21$. These are
necessary conditions for the specified Q5-R reference and occurrence-labeled
piece-permutation model. No feasible repair at $82$ broken joins or at
$21$ exchanges is asserted, and no sharp boundary of the stronger envelope
is claimed.

The exact certificate (TB.12) is unchanged. Its integer-repair consequence
now has the stronger source-only simplification

```math
K>2^{k_{\mathrm{fac}}(s)}/H
>2^{k_{\mathrm{fac}}(s)-22}
\tag{TB.19}
```

whenever the count-only factor inequality is used. Exact contamination can
again permit a larger chosen depth. The earlier $s\ge62$ conclusion and
fifteen-exchange consequence are valid but absorbed by (TB.18); their
coarse-envelope stopping statement remains explicitly limited to (TB.1).
The separate direct discrepancy argument, if accepted, can absorb this
twenty-exchange checkpoint as well. None of these successive numerical
specializations is counted as an independent conservation law or separate
main contribution.
