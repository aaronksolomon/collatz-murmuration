# Independent review: Q5 direct discrepancy and transport certificates

Reviewer: `/root/attachment_review`, nonauthor internal semantic reviewer for
QUARTZ3. Date: 2026-11-13 (America/Los_Angeles).
Status: **ACCEPT** the Q5 exclusion through 97 broken original adjacencies,
hence through 24 successive exchanges, and the scoped transport certificates
reviewed below. This is semantic review, not canonical adoption or an
external novelty certificate. No research computation, trajectory execution,
numerical search, optimization or formal checking was performed.

## 1. Exact written objects and source scope

The following written drafts were read:

| Draft | Reviewed SHA256 | Scope of this receipt |
|---|---|---|
| `drafts/q5-discrepancy-repair.md` | `78ddffaee1314e8d1bf7d19e5695d7105b62b4cec1baf34324514f9ab18948ad` | Complete QD.1–QD.16 proof, 24-exchange consequence and comparison restrictions |
| `drafts/transport-boundary.md` | `6625c4a1fe0fb64398086e4d3733475f88cde7d43265029e9272d31d4c8241fa` | Complete TB.1–TB.19 supplement, including exact `K`, exact `c_k`, the coarse-envelope stopping statement and the absorbed 20-exchange checkpoint |
| `drafts/rearrangement-transport.md` | `059f96a2af70b3ee069dd83f55276651df04c1221a53ac23f8469c2435cdbac8` | Written statement corresponding to the general positive-profile theorem accepted in `independent-review-02.md`; no new unrestricted transport claim |

The Q5 primary proof was re-read directly, especially C24.1, C24.3–C24.5
and the mechanical-core argument:

`docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/connected-compensation-analysis.md`.

Its retained remote source pin is
`759a6568d21449316390bd720b64336b7fd0921c`; the reviewed materialized local
file has SHA256
`0c60eb7e633aff528a53480641fd66b816b2223b3211ed60c9873e0b9368135e`.
The two identifiers serve distinct purposes; raw local text bytes are not
claimed to equal the remote blob bytes.

Other retained source pins used for context are SRPF
`631f9368d5da69b907aea50a4e409333c7a69a0c`, native placement
`94c51247dee8be2cc1463d585cac57c8612497fb`, RWZ
`697a98dcd882bb78991d0fd5e1029f5b414854f8`, and QUARTZ2/05
`e68079cc1255c988b578a709efd7d34720c2cf16`. The native-cylinder and
factor-count mechanisms are proved explicitly at the scope needed below;
the source pins do not license an unrestricted fixed-row exclusion.

The fixed row throughout this receipt is

```math
n=10456,\qquad u=6597,\qquad \gcd(n,u)=1.
```

Distinct occurrence labels are retained on the original bits. A broken
adjacency means an original directed labeled edge absent from the final
cyclic order. This is a description-dependent count, not the number of
unlabelled `00`, `01`, `10` or `11` pairs that changed.

## 2. The shifted coding and exact two-bit comparison

Put

```math
\lambda=\log_2 3,\quad \delta=n-u\lambda,\quad
\eta=2^\delta-1,\quad \alpha=1/\lambda,\quad
\varrho=u/n,\quad \epsilon=\alpha n-u=\delta/\lambda.
```

The inherited bounds are

```math
\frac{733}{640000}<\eta<\frac1{604}.
```

They imply `0<delta<lambda-1<1`, because
`1+eta<605/604<3/2=2^(lambda-1)`, and hence `0<epsilon<1`.
For the infinite shifted critical coding with one-positions
`floor(t*lambda)-1`, its segment `S` on `0,...,n-1` contains exactly the
ones indexed by `t=1,...,u`:

```math
\lfloor\lambda\rfloor-1=0,\qquad
\lfloor u\lambda\rfloor-1=n-2,\qquad
\lfloor(u+1)\lambda\rfloor-1=n.
```

The last equality uses `1<lambda-delta<2`. Moreover `S_1=0`, since
`floor(lambda)=1` and `floor(2*lambda)=3`. Comparing with C24.1 gives
exactly

```math
V_j=S_j+\mathbf1_{j=1}-\mathbf1_{j=n-2}.
```

Thus both `S` and the Q5 reference `V` have weight `u`. No assertion that
the periodized segment `S` is the rational mechanical necklace of slope
`u/n` is needed or used.

For `0<=j<=n`, the count of its ones before index `j` is

```math
A_S(j)=\lfloor\alpha(j+1)\rfloor.
```

Indeed the relevant positive integers `t` satisfy `t*lambda<j+1`;
irrationality of `lambda` excludes an endpoint equality. Subtraction at two
interval endpoints proves the strict critical-density discrepancy below one
for every nonempty ordinary linear interval within this segment.

**Disposition: ACCEPT QD.1–QD.6.** The rightmost endpoint and the difference
between critical and row densities are both paid explicitly.

## 3. Circular subsets, complementary components and broken joins

Let `E` be a nonempty proper subset of original labels with `c` cyclic
components. Its complement also has exactly `c` cyclic components. At least
one of the two sets has no component crossing the chosen `n-1 -> 0` cut.
Call that side `F`; it is a union of exactly `c` ordinary intervals. Summing
their critical-density discrepancies and then changing density gives

```math
-c<\#1_S(F)-\alpha|F|<c,
```

```math
-c<\#1_S(F)-\varrho|F|<c+\epsilon,
```

because `alpha-varrho=epsilon/n` and `0<|F|<n`. The row-density
discrepancies of a set and its complement are negatives, since the whole
finite segment has weight `u`. Therefore

```math
\left|\#1_S(E)-\varrho|E|\right|<c+\epsilon.
```

The two-bit correction contributes only
`1_{1 in E}-1_{n-2 in E}`, of absolute value at most one to the whole
subset. Consequently

```math
\left|\#1_V(E)-\varrho|E|\right|
<c+1+\epsilon<c+2.
```

Now take a proper nonempty arc of the new cyclic order and view its labels
as a subset `E` of the old order. If that subset has `c` old cyclic
components, exactly `2c` old directed edges cross between it and its
complement. The new arc has exactly two crossing edges. At most two old
crossing edges can therefore survive; at least `2c-2` are broken. Hence

```math
2c-2\le s,\qquad c\le\lfloor s/2\rfloor+1.
```

It follows at every proper new arc, and also at the empty arc, that

```math
\left|a-\varrho k\right|<d,
\qquad d=\lfloor s/2\rfloor+3.
```

**Disposition: ACCEPT QD.7–QD.10.** The proof covers an arc contained in a
single retained piece, arcs with broken boundary joins, wraparound subsets,
and zero-break rotations. The component proof counts original crossing edges,
not merely the number of a chosen partition's cuts. All permitted labeled
rearrangements are covered; no special exchange history is assumed here.

## 4. The same repaired profile's height

At any cyclic root of the repaired word, let its odd positions be
`q_0<...<q_(u-1)`. The prefix before `q_t` contains exactly `t` ones.
The discrepancy estimate gives `rho*q_t-t<d`. The exact affine fixed point
at that root is

```math
x=\frac1\eta\sum_{t=0}^{u-1}\frac{2^{q_t}}{3^{t+1}}.
```

This follows by dividing the usual affine numerator
`sum 3^(u-1-t)*2^(q_t)` by `2^n-3^u=eta*3^u`. Each summand satisfies

```math
\frac{2^{q_t}}{3^{t+1}}
=3^{\varrho q_t-t-1}2^{\delta q_t/n}
<3^{d-1}2^\delta<3^d.
```

The last inequality uses `delta<1`, so `2^delta<2<3`. A zero-length
prefix, when `q_0=0`, is covered as well. Applying this at every root of the
same word yields

```math
H_W<\frac{u}{\eta}3^d.
```

For `s<=97`, `d<=51`. The source lower bound on `eta` and the exact
integer inequalities in the draft give

```math
\frac u\eta
<6597\frac{640000}{733}<2^{13}2^{10}=2^{23},
\qquad 3^5=243<256=2^8.
```

Therefore

```math
H_W<2^{23}3^{51}
<2^{23+408/5}=2^{523/5}<2^{105}.
```

**Disposition: ACCEPT QD.11–QD.13.** This derives the peak bound for the
actual repaired rational profile. It does not presume native parity, use
the reference's peak for another word, or need the general transport law.
The displayed constants are intentionally sufficient rather than optimal.

## 5. Native-factor contradiction and 24 exchanges

The Q5 reference has a shifted infinite mechanical core of length `n-4`,
on indices `2<=j<n-2`. For `1<=k<=n-4`, that core contains `n-k-3`
whole length-`k` windows, with at most `k+1` distinct types. Exactly
`k+3` remaining cyclic starts may contribute additional types. Thus

```math
p_V(k)\le2k+4.
```

The number of new directed edges equals `s`, since the old and new cycles
both have `n` edges. Any new-word factor crossing none of those edges is an
old reference factor. Each new edge is crossed by at most `k-1` starts,
so

```math
p_W(k)\le p_V(k)+s(k-1).
```

At the allowed depth `k=105`, for `s<=97`, this yields

```math
p_W(105)\le214+97\cdot104=10302<10456=n.
```

If the rational fixed point were an ordinary integer, a first wrong parity
branch would create an uncancellable dyadic denominator. Integer return
therefore forces the whole closed profile to be native. Any repetition count
would divide both `n` and `u`; coprimality gives least period `n` and
`n` distinct source states.

Equal length-105 native factors force equal source residues modulo `2^105`.
Every source lies strictly between zero and that modulus by the derived height
bound, so equal residues would force equal source states. Thus native closure
would require `p_W(105)=n`, a contradiction.

Every positive ordinary integer repair therefore has

```math
s\ge98
```

in every labeled realization relative to this Q5 reference. Each exchange of
two disjoint cyclic subwords changes at most four current boundary edges and
can destroy at most four still-preserved original adjacencies. It follows
inductively that `s<=4t` after `t` exchanges, even when successive supports
overlap, lengths differ, or weights differ. Consequently

```math
t\le24\ \Longrightarrow\ s\le96\le97
\ \Longrightarrow\ \text{no positive ordinary integer fixed point}.
```

Equivalently any such integer repair history requires `t>=25`.

**Disposition: ACCEPT QD.14–QD.16 and the stated exchange consequence.**
No feasible repair at 98 joins or 25 exchanges is asserted. The argument
does not show that every word on the row lies within the excluded neighborhood.

## 6. Exact transport quantity and affected-start certificate

The written general transport draft agrees with the theorem accepted in
`independent-review-02.md`: for a positive reference affine profile with
nonnegative branch translations, the normalized new boundary values are
convex combinations of cyclic consecutive products of seam ratios. The
matched interior values inherit the same bounds. In particular

```math
\max Y\le HK,\qquad
K\le C^{\lfloor s/2\rfloor},\qquad C=H/m.
```

The exponent may count broken original joins even when the chosen partition
also contains intact joins: each intact join has seam ratio one, and a
consecutive product and its reciprocal complement together contain all `s`
potentially nonunit factors. Each is at most `C`, giving the exponent
`min(r,s-r)<=floor(s/2)`.

For a chosen cyclic ordering of the pieces let

```math
P_0=1,\qquad P_j=\prod_{i=0}^{j-1}r_i,\qquad P_q=1.
```

Every cyclic consecutive seam product is a ratio of two partial products,
and every ordered pair of partial-product positions corresponds to one such
cyclic interval. Therefore

```math
K=\frac{\max_{0\le j<q}P_j}{\min_{0\le j<q}P_j}.
```

This includes `K=1` for a rotation or one whole-word piece. The identity
depends on the full seam product being one, which follows because the pieces
partition the same reference cycle.

Let `B` be the `s` new-edge positions in the new cyclic order, with edge
`b` connecting bits `b` and `b+1`. A length-`k` factor crosses that edge
exactly for starts in `{b-k+2,...,b}` modulo `n`. If the positive cyclic
separations of the edges are `d_1,...,d_s`, their sum is `n`. The uncovered
portion of the gap of size `d_i` has length `(d_i-(k-1))_+`. Hence the
exact number of starts touching at least one new edge is

```math
c_k=\sum_{i=1}^s\min\{d_i,k-1\}
\quad(s>0),\qquad c_k=0\quad(s=0).
```

At `k=1`, the crossing intervals are empty and this correctly gives zero.
Overlap and wraparound are accounted for by the gap formula. This counts
affected occurrences, not necessarily new distinct factors; the resulting
factor upper bound remains a sufficient estimate.

Thus the supplement's exact same-description certificate is valid:

```math
HK\le2^k,\qquad 2k+4+c_k<n,\qquad 1\le k\le n-4
\quad\Longrightarrow\quad\text{no ordinary integer fixed point}.
```

The weak height inequality is sufficient: the positive integers in
`[1,2^k]` still occupy distinct residues modulo `2^k`. Conversely, if the
factor count is below `n`, any integer repair must have
`max Y>2^k`, and therefore `K>2^k/H`.

**Disposition: ACCEPT TB.8–TB.12** and the written transport specialization.
These exact quantities belong to one specified rearrangement. Nonrejection
does not certify integer closure or successor compatibility.

## 7. The declared coarse envelope's exact stopping statement

The supplement intentionally retains the weaker envelope

```math
H<2^{23},\quad C<26,\quad p_V(k)\le2k+4.
```

For this declared envelope the factor upper bound is below `n` exactly when

```math
(s+2)k+4-s<10456
\quad\Longleftrightarrow\quad
k\le k_{\rm fac}(s):=1+\left\lfloor\frac{10449}{s+2}\right\rfloor.
```

Its count-only height depth is

```math
k_{\rm ht}(s)
=23+\left\lceil\lfloor s/2\rfloor\log_2 26\right\rceil.
```

At `s=61`, `floor(s/2)=30`. The exact comparison `26^4<2^19`
gives `H_new<2^(331/2)<2^166`, while
`336+61*165=10401<10456`. Thus all `s<=61` are excluded.
At `s=62`, the factor threshold is 164, whereas
`26^3>2^14` implies `26^31>2^141`, so the height threshold is at
least 165. Monotonicity then prevents this particular count-only envelope
from firing at any `s>=62`.

The partial-product gates tabulated for `s=61,62,63,64` use the correct
factor depths `166,164,161,159`, respectively. In the first table row the
correct inequality is `K<=C^30<2^(285/2)`, which is incompatible with
the required `K>2^143`. The reviewed final draft includes the weak first
inequality, avoiding a false strictness when the count bound is attained.

**Disposition: ACCEPT TB.1–TB.7 and TB.10's table as statements about the
declared coarse envelope.** The stopping point is not an obstruction to
stronger source estimates or exact endpoint/edge-placement certificates.
It is not a native feasibility result at 62 joins. These historical thresholds
are absorbed by the stronger reviewed direct theorem.

## 8. Stronger source-ratio checkpoint and its absorption

C24.5 states more than separate coarse upper/lower extrema: the root `xi`
is the unique global minimum, and every reference state satisfies

```math
\xi\le X_j<6(1+\eta)\xi,
\qquad \eta<1/604,\qquad \xi<480243.
```

Thus

```math
C<6\frac{605}{604},\qquad
H<6\frac{605}{604}\,480243<7\cdot480243<2^{22}.
```

The source's displayed `2^23` bound was only a convenient coarser last step;
the stronger inequalities already follow from its same-profile proof. For
the power comparison,

```math
\left(1+\frac1{604}\right)^5
<\left(1+\frac1{100}\right)^5
<\sum_{j=0}^{\infty}(5/100)^j=\frac{20}{19},
```

using `binom(5,j)<=5^j` and the strictly positive tail. Therefore

```math
C^5<6^5\frac{20}{19}=\frac{155520}{19}
<\frac{155648}{19}=8192=2^{13}.
```

For `s<=81`, transport gives

```math
H_W\le HC^{\lfloor s/2\rfloor}
\le HC^{40}<2^{22}(2^{13})^8=2^{126},
```

while `p_W(126)<=256+81*125=10381<10456`. The same native contradiction
therefore proves `s>=82` and excludes all histories with `t<=20`.
The improved necessary endpoint gate

```math
K>2^{k_{\rm fac}(s)}/H>2^{k_{\rm fac}(s)-22}
```

also follows directly.

**Disposition: ACCEPT TB.13–TB.19.** This 20-exchange checkpoint is a valid
transport consequence, but the direct `s<=97` theorem in §§2–5 excludes a
larger class on this seed. The 15-exchange example, its 61-join extension,
and the 20-exchange checkpoint should remain explicitly coarse historical
specializations, not separate principal contributions or independent resources.

## 9. Prior comparison and final disposition

The unchanged Q5 reference's nonintegrality was already established by its
long mechanical core and native factor injection. This review does not count
that observation as new. The current proof extends the same mechanism to a
declared rearrangement neighborhood by deriving its repaired height from
critical-density discrepancy, a two-bit correction and original component
counting. Factor contamination is inherited elementary bookkeeping; the
exact coverage formula refines that bookkeeping without replacing RWZ-R32's
more detailed absolute-phase information.

The Q5 reference differs from SRPF's periodic seed `A^1369 B^2490`.
The 24-exchange conclusion is therefore not an unrestricted replacement of
SRPF's seven-exchange theorem, and numerical thresholds on the two seeds
must not be compared as if they had identical domains. No unrestricted row
exclusion, future-peak bound, positive-error return theorem or native integer
construction follows here.

**ACCEPT** the complete direct discrepancy proof and its necessary conditions
`s>=98`, `t>=25`; **ACCEPT** the exact transport/contamination certificates
and their explicitly bounded coarse history; **RESTRICT** all priority and
optimality language. External priority and the sharp Q5 repair threshold
remain unresolved. The general positive-profile transport law retains a
different domain and endpoint-sensitive information, even though its coarse
15- and 20-exchange Q5 examples are absorbed by the direct proof.
