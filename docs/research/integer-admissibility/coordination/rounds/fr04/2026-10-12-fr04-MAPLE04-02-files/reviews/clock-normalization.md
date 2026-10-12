# Independent delta review — MAPLE04-NT/r1

Reviewer: internal near_pair_audit helper, not a coauthor of the proposed normalization and not a reserved FR04 identity. Date: 2026-10-12. Adopted FR03 source blob d8d37cefd34418db592c8c6b9101618cac0e3e46; WILLOW CHNEAR source blob 8e0a15fe6b554521723a05a60343ea67e4e1083a. Preserved by MAPLE04 as independent semantic evidence; no canonical adoption claimed.

## 8. Independent delta review of MAPLE04's nested-trim normalization

The lead separately proposed this lemma after the preceding audit. I independently checked it against adopted FR03-C5/C6 and R6. The result is **accepted on the genuine globally canonical FR03 cycle domain**. It is not asserted for arbitrary locally constructed scalar-root paths.

Because `A_0=1` and `A_j>1` for `0<j<u`,

```math
P_s=\sum_{j=0}^{s-1}\frac1{3A_j}\le\frac{s}{3},
```

with strict inequality when `s>=2`. The true head satisfies `k<=34`. Therefore

```math
s\le k+54\le88\quad\Longrightarrow\quad P_s\le88/3<30.
```

Consequently the two conditions defining the accepted head-interior set reduce, on the actual cycle, to one:

```math
G_\ell=\{s\in A_\ell:s>k+54,\ P_s>30\}
      =A_\ell\cap\{P_s>30\}.
```

The root index is included in the removed clock prefix; it is not an additional deletion. For `0<=T<delta*x`, let `N` be the last index below `u` with `P_N<=T`. Monotonicity and the one-step clock bound give

```math
\sum_{t<u:\ P_t\le T}w_t
=\frac3\Lambda P_{N+1}
\le\frac{3T+1}{\Lambda}.
```

If `N=u-1`, the equality still holds with `P_u=delta*x`; no terminal weight is accidentally included. At `T=30`, `N>=1` and the last increment is strictly below `1/3`, so the prefix upper can itself be made strict. The weaker non-strict upper is already enough.

Since `W(A_ell)>F`, the actual source set satisfies

```math
W(G_\ell)>F-\frac{91}{\Lambda}>F-91.
```

Applying the accepted internally conditioned chronology to this same `G` at `T_pair=20000` yields

```math
W(N_{20000}^{G_\ell})
>F-\frac{91}{\Lambda}-1-6876402
>\frac{28993352}{17}.
```

A parity matching therefore carries later-endpoint weight

```math
>\frac{14496676}{17},
```

forcing at least **852,746** endpoint-disjoint actual selected-source pairs. The strict inequalities and integer count follow without any additional selected population, root, head, or independent resource. This replaces the supporting CN.10 numerical threshold in an explicitly identified successor; the published WILLOW and OAK source statements remain preserved.

### General form relevant to the ASPEN clock-interior carriers

For an attained prefix ending at `K`, assume `0<=K<u` and

```math
18+K/3<T<\delta x.
```

Then `s<=K+54` implies `P_s<=s/3< T`. Thus the source set defined by the conjunction `s>K+54` and `P_s>T` equals `A_ell intersect {P_s>T}`, and its lost canonical source mass is at most `(3T+1)/Lambda`. Also its oldest incoming54 clock satisfies

```math
P_{s-54}>T-18>K/3\ge P_K,
```

using the genuine 54 incoming increments, each below `1/3`. There is no extra early-index deletion. At clock thresholds 100 and 200 this gives losses below 301 and 601 respectively, whenever the stated `K` and threshold conditions hold. This independent delta review verifies the source-set equality, mass bound, oldest-clock ordering and root/terminal handling. Other ASPEN surplus consequences remain at their separately audited source scope; they are not inferred merely by decreasing a numerical deletion constant.

**Strongest-prior disposition:** this normalization is an exact corollary of the adopted monotone clock and pointwise increment bounds. The published `<180` union estimate was safe; the improvement observes that its early-index set is already contained in the low-clock prefix. It repairs unnecessary loss in the summary, and must not be described as a new path incompatibility or evidence that the occupied-capacity problem is nearly closed. The same unknown interpacket integer word remains.


