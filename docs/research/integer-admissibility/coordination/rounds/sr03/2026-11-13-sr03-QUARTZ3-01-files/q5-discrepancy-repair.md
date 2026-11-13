# Q5-R: direct discrepancy control for labeled rearrangements

Author: **QUARTZ3**, 2026-11-13 (America/Los_Angeles), with material
contributions from internal task `placement_alternative`. Status: **Q3-L6,
proved candidate, independently accepted; not canonical adoption**. The
[independent review](independent-review-05.md) checks the written proof,
source scope, density difference, cyclic components and constants.
This is a Q5-specific alternative to the
[general profile-transport law](profile-transport.md), belonging to
[QUARTZ3/01](../2026-11-13-sr03-QUARTZ3-01-work.md).
No numerical search, trajectory computation, optimization run or formal check
was performed.

## Current finding

For the fixed Q5-R reference on `(n,u)=(10456,6597)`, a labeled rearrangement
with at most 97 broken original directed adjacencies cannot have a positive
ordinary integer fixed point. In particular, 24 successive exchanges of
two disjoint subwords cannot produce one. Supports may overlap between
successive exchanges, and exchanged subwords need not have equal lengths
or weights.

The proof uses a direct count discrepancy for subsets of the original
circle. It does not need a ratio between the maximum and minimum of the
reference rational profile. This absorbs the Q5-specific fifteen-exchange
calibration and the subsequently sharpened twenty-exchange calibration as
weaker consequences. It does not establish an optimal threshold or replace
the general transport theorem on arbitrary positive affine references.

## 1. Sources and exact scope

Repository-relative source paths:

| Source | Inspected blob | Use |
|---|---|---|
| `docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/connected-compensation-analysis.md`, Sections 2–4, especially (C24.1) | `759a6568d21449316390bd720b64336b7fd0921c` | Q5's explicit odd positions; the row; `eta<1/604` and `eta>733/640000`; its length-`n-4` shifted irrational mechanical core; known repeated-factor rejection of the unchanged reference. |
| `docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-02-sr02-QUARTZ2-05-work.md`, Sections 4–5.6 | `e68079cc1255c988b578a709efd7d34720c2cf16` | The rational-control and same-value admission boundaries; unchanged Q5 is already known not to be an ordinary integer cycle. |
| `docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md`, common context and SRNP-R5 | `94c51247dee8be2cc1463d585cac57c8612497fb` | Native binary cylinders and the coprime row. |
| `docs/research/integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md`, RWZ-R31a/b/e and discussion | `697a98dcd882bb78991d0fd5e1029f5b414854f8` | Mechanical factor complexity, contamination counting, and maximal-factor transfer are prior mechanisms. |
| `docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-periodic-repair-results.md`, SRPF-R1–R3 | `631f9368d5da69b907aea50a4e409333c7a69a0c` | Fragment and successive-exchange counting; existing periodic-seed repair obstructions. The seed here is different. |

All following words have length `n` and weight `u`. Attach a distinct label
`j` to each reference source position, even when several bits are equal. A
rearrangement permutes those labeled positions on a directed circle while
retaining their bits. An original directed adjacency is the ordered pair
`j -> j+1 (mod n)`. Let `s` count the original directed adjacencies absent
from the new circle. The new circle also has exactly `s` directed edges
absent from the original circle.

For a word `W`, prescribed branch maps are

```math
T_0(x)=x/2,\qquad T_1(x)=(3x+1)/2.
```

Its positive rational fixed profile means the one cyclic branch profile
obtained from the unique positive fixed point of their full composition.
An ordinary integer fixed point is an additional condition, not part of
the existence of this rational profile.

## 2. An exact two-bit comparison, and the cyclic caveat

Write

```math
\lambda=\log_2 3,\quad
\delta=n-u\lambda,\quad
\eta=2^\delta-1,\quad
\alpha=1/\lambda,\quad
\varrho=u/n,\quad
\epsilon=\alpha n-u=\delta/\lambda.
\tag{QD.1}
```

The source inequalities imply

```math
0<\delta<\lambda-1<1,
\qquad 0<\epsilon<1.
\tag{QD.2}
```

Indeed, `1+eta<605/604<3/2=2^(lambda-1)`. The fixed Q5 word `V` has ones at

```math
p_0=0,\quad p_1=1,\quad
p_t=\lfloor t\lambda\rfloor-1\quad(2\le t<u).
\tag{QD.3}
```

Define `S` on positions `0,...,n-1` as the length-`n` segment of the shifted
infinite mechanical coding with ones at `floor(t lambda)-1`. Its ones
are exactly those indexed by `t=1,...,u`: the first is at 0, the last is
at `n-2`, and the next is at `n`, because

```math
\lfloor u\lambda\rfloor=n-1,
\qquad
\lfloor (u+1)\lambda\rfloor=n+1.
```

Also `S_1=0`, since `floor(lambda)=1` and `floor(2 lambda)=3`. Thus

```math
\boxed{V_j=S_j+\mathbf1_{j=1}-\mathbf1_{j=n-2}.}
\tag{QD.4}
```

This is exactly two bit changes and preserves the total weight `u`.
It is not necessary, and has not been established here, that the periodized
finite segment `S` is the rational mechanical necklace of slope `u/n`.
The proof below retains the difference between the irrational density
`alpha` and the row density `varrho`.

For `0<=j<=n`, the prefix count of `S` is

```math
A_S(j)=\lfloor\alpha(j+1)\rfloor.
\tag{QD.5}
```

Consequently every nonempty linear interval `I` inside this segment satisfies

```math
\left|\#1_S(I)-\alpha|I|\right|<1.
\tag{QD.6}
```

This follows directly by subtracting the two floor expressions; their
fractional parts differ by strictly less than one.

## 3. Discrepancy of a union of original circular intervals

Let `E` be a nonempty proper subset of the original labeled circle, with
`c` connected components in that circle. Either `E` or its complement
has no component crossing the distinguished boundary from `n-1` to `0`.
Choose that side and call it `F`. It is a disjoint union of exactly `c`
ordinary linear intervals. Adding (QD.6) over those intervals gives

```math
-c<\#1_S(F)-\alpha|F|<c.
```

Since `alpha-varrho=epsilon/n`, this implies

```math
-c<\#1_S(F)-\varrho|F|<c+\epsilon.
```

The full circle has weight `u=varrho n`, so the row-density discrepancies
of a subset and its complement are negatives of each other. Therefore

```math
\left|\#1_S(E)-\varrho|E|\right|<c+\epsilon.
\tag{QD.7}
```

The two changes in (QD.4) contribute
`1_{1 in E}-1_{n-2 in E}`, whose absolute value is at most one. Hence

```math
\boxed{
\left|\#1_V(E)-\varrho|E|\right|
<c+1+\epsilon<c+2.
}
\tag{QD.8}
```

The single error of at most one is paid for the whole subset. Paying it
independently for every component would lose the useful estimate.

## 4. From broken adjacencies to every new arc

Let `U` be a nonempty proper cyclic arc in a labeled rearrangement `W`.
Viewed as a subset of original labels, let it have `c` components in the
original circle. There are exactly `2c` original directed edges crossing
between `U` and its complement. The new circle has exactly two such
crossings. At most two original crossing edges can therefore be retained;
the other at least `2c-2` are among the `s` broken original adjacencies.
Thus

```math
c\le\left\lfloor s/2\right\rfloor+1.
\tag{QD.9}
```

The bits in `U` are those of the same label subset in `V`, so (QD.8) gives
the uniform new-arc discrepancy bound

```math
\boxed{
\left|\#1_W(U)-\varrho|U|\right|<d,
\qquad d:=\left\lfloor s/2\right\rfloor+3.
}
\tag{QD.10}
```

The empty arc also satisfies the displayed strict bound. Full arcs are
not needed for the estimate below.

## 5. Same-word positive fixed-profile height

Root `W` at any source position, and write the odd positions in that
rotation as `q_0<...<q_(u-1)`. The prefix before position `q_t` contains
exactly `t` ones. Formula (QD.10) yields

```math
t-\varrho q_t>-d.
```

The branch fixed point at this root is exactly

```math
x=\frac1\eta\sum_{t=0}^{u-1}\frac{2^{q_t}}{3^{t+1}}.
\tag{QD.11}
```

Using `varrho lambda=1-delta/n` and `q_t<n`, each summand obeys

```math
\frac{2^{q_t}}{3^{t+1}}
=3^{\varrho q_t-t-1}2^{\delta q_t/n}
<3^{d-1}2^\delta
<3^d.
```

The last inequality follows already from `delta<1`, and thus `2^delta<2<3`.
Since the argument applies at every cyclic root of the **same** word,

```math
\boxed{H_W<\frac{u}{\eta}\,3^d.}
\tag{QD.12}
```

No reference minimum, reference maximum, reference-to-new state matching,
or combination of different witnesses is used.

For `s<=97`, (QD.10) gives `d<=51`. The inherited lower bound on `eta`
implies

```math
\frac u\eta
<6597\frac{640000}{733}<2^{13}2^{10}=2^{23},
```

because `6597<8192` and `640000<733*1024=750592`. Also
`3^5=243<256=2^8`, so

```math
H_W<2^{23}3^{51}
<2^{23+408/5}=2^{523/5}<2^{105}.
\tag{QD.13}
```

These are intentionally conservative symbolic inequalities. No optimal
cutoff is asserted.

## 6. Existing factor gate completes the exclusion

The source proves that `V` has a shifted mechanical core of length `n-4`
at positions `2<=j<n-2`. For `1<=k<=n-4`, its fully internal length-`k`
windows have at most `k+1` types, by mechanical factor complexity. There
are `n-k-3` such window starts and `k+3` remaining cyclic starts. Therefore

```math
p_V(k)\le2k+4.
\tag{QD.14}
```

A length-`k` window of `W` using no new directed edge is an original
reference factor. Each of its `s` new edges is crossed by at most `k-1`
window starts. The existing contamination argument gives

```math
p_W(k)\le p_V(k)+s(k-1).
\tag{QD.15}
```

At `k=105` and `s<=97`,

```math
p_W(105)
\le214+97\cdot104
=10302<10456=n.
\tag{QD.16}
```

Suppose its positive rational fixed point were an ordinary integer.
Then every prescribed branch is native: at a first parity error the
numerator after division by two is odd, producing a dyadic denominator;
subsequent multiplication by an odd integer and addition of an integer
cannot remove it, contradicting the integer return. The full closed
profile is therefore a positive integer Collatz cycle.

Its least period is `n`: any shorter period dividing `n` would make the
number of repetitions divide both `n` and `u`, contrary to `gcd(n,u)=1`.
Its `n` source values are consequently distinct. Equal native length-105
factors force equal source residues modulo `2^105`, because the factor's
affine numerator has odd coefficient on the source. By (QD.13) all
sources lie strictly between 0 and `2^105`; equal residues would be equal
states. Therefore native integrality would require
`p_W(105)=n`, contradicting (QD.16).

This proves that a positive ordinary integer fixed point requires at
least 98 broken original directed adjacencies in every labeled realization
relative to this Q5 reference.

## 7. Successive exchanges and disposition

Exchanging two disjoint cyclic subwords changes at most four directed
boundary edges. At every step it can therefore increase the number of
broken original adjacencies by at most four, regardless of overlap with
earlier supports. Starting from `V`, `t` successive exchanges have
`s<=4t`. Thus `t<=24` gives `s<=96<=97` and is excluded.

This is a finite fixed-row exclusion neighborhood of one already
nonintegral rational control. It neither constructs integer cycles nor
shows that all possible integer-cycle words are close to Q5. The new
rational profile always exists; the conclusion excludes its additional
ordinary-integer condition in the stated neighborhood. No saturation of
the discrepancy or height bound is asserted, and no precision or return
asymptotic is inferred.

The initial fifteen-exchange estimate used the coarse independent
reference extrema to obtain `H/m<26`. The primary source already gives
the sharper relation `H<6(1+eta)m`, which supports an intermediate
twenty-exchange transport estimate. The present direct discrepancy proof
is stronger on this particular seed, and makes the fifteen-exchange
example unsuitable as the principal novelty claim. The older statements
remain valid but coarse; their history should be preserved explicitly.

The mechanism is an elementary extension of existing mechanical
discrepancy, factor contamination, and native factor injectivity. Any
retained contribution should state the new declared rearrangement class
and its discharged height control, while crediting those mechanisms.
External priority and the optimal Q5 threshold remain unresolved.
