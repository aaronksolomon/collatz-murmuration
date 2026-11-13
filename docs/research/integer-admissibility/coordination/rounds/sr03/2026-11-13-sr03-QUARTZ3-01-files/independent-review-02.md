# Independent review: rational-profile rearrangement and Q5 repair exclusion

Reviewer: `/root/attachment_review`, nonauthor internal semantic reviewer for
QUARTZ3. Date: 2026-11-13 (America/Los_Angeles).
Status: **ACCEPT** the precisely scoped statements below. This is independent
semantic review, not canonical adoption or an external novelty certificate.
No research computation, formal check or repository publication was performed.

## Reviewed object and source cutoff

The reviewed mathematical object is QUARTZ3's communicated rearrangement law
and its fifteen-exchange Q5 specialization, reproduced below. No later
unseen author-file changes are included in this verdict.

The reference profile is read directly in
`docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/connected-compensation-analysis.md`,
source blob `759a6568d21449316390bd720b64336b7fd0921c`, independently fetched
from `main` during this review. Relevant sections: §3 (positive rational
profile, minimum and peak) and §4 (mechanical core and native-factor
obstruction). The fixed row is $(n,u)=(10456,6597)$.

The SR03 direction and SRPF common context were also inspected in the prior
review: direction blob `1235d8bc4a4c256dc284a7aa883513f293f7dbc9` and
SRPF result blob `631f9368d5da69b907aea50a4e409333c7a69a0c`.

## 1. General distortion law

### Statement reviewed

Let a binary cyclic word $W$ have length $n$, weight $u$, and positive
rational cyclic affine profile with minimum $m>0$ and peak $H$. Suppose
the full affine slope is $a=3^u/2^n<1$. Partition its labeled cyclic word
into $q\ge1$ nonempty contiguous pieces and permute those pieces without
changing their internal order.

Index the pieces in their NEW cyclic order. Let $a_i,b_i$ be the reference
entrance and exit of piece $i$, and let

```math
F_i(v)=\alpha_i v+\beta_i,\qquad
\theta_i=\frac{\alpha_i a_i}{b_i},\qquad
r_i=\frac{b_i}{a_{i+1}}.
```

Indices are modulo $q$. The piece maps satisfy $\alpha_i>0$ and
$\beta_i\ge0$. Therefore $0<\theta_i\le1$. Every original piece-end
boundary is another original piece-start boundary, so

```math
\prod_i r_i=1,\qquad
\prod_i\theta_i=a<1.
```

Let $X_i$ be the new cyclic profile's entrance at piece $i$, and normalize
$z_i=X_i/a_i$. Then

```math
z_{i+1}=r_i\bigl[\theta_i z_i+1-\theta_i\bigr].
```

Define the consecutive seam products, including the full cycle, by

```math
P_{i,j}=\prod_{h=1}^{j}r_{i-h},\qquad
1\le j\le q,\qquad
K=\max_{i,j}P_{i,j}.
```

Then every boundary and every interior state, compared with its matched
reference state inside the same labeled piece, has ratio in $[1/K,K]$,
and

```math
K\le(H/m)^{\lfloor q/2\rfloor}.
```

**Disposition: ACCEPT.** Positivity of the reference and nonnegative affine
translations are essential hypotheses. Pieces must be a genuine partition
of the one reference cyclic word; unrelated source pieces do not supply
the product identities.

### Exact convex weights checked

Expand the recurrence backward through one full cycle. This gives

```math
(1-a)z_i=
\sum_{j=1}^{q}
P_{i,j}(1-\theta_{i-j})
\prod_{h=1}^{j-1}\theta_{i-h}.
```

Define

```math
\omega_{i,j}=
\frac{(1-\theta_{i-j})
\prod_{h=1}^{j-1}\theta_{i-h}}{1-a}.
```

All weights are nonnegative, and the numerator sum telescopes to
$1-\prod_h\theta_h=1-a$. Hence

```math
z_i=\sum_{j=1}^{q}\omega_{i,j}P_{i,j},\qquad
\omega_{i,j}\ge0,\qquad
\sum_{j=1}^{q}\omega_{i,j}=1.
```

Thus the solution is exactly the claimed convex combination. At least one
$\theta_i<1$, since their product is $a<1$, so the normalization is
nondegenerate. Equivalently, the full new affine return has slope $a<1$
and positive translation, and therefore has a unique positive fixed point.

Since the full product of the $r_i$ is one, the reciprocal of each proper
consecutive seam product is its complementary consecutive product. The
full product equals one. Therefore $K\ge1$, and every $P_{i,j}$ belongs
to $[1/K,K]$.

For an interior prefix of piece $i$, write its affine map as
$F_{i,\ell}(v)=\alpha_{i,\ell}v+\beta_{i,\ell}$, with
$\alpha_{i,\ell}>0$, $\beta_{i,\ell}\ge0$. If its reference state is
$c_{i,\ell}=\alpha_{i,\ell}a_i+\beta_{i,\ell}>0$, then the matched
new/reference ratio is

```math
\frac{F_{i,\ell}(X_i)}{c_{i,\ell}}
=\frac{\alpha_{i,\ell}a_i}{c_{i,\ell}}z_i
+\frac{\beta_{i,\ell}}{c_{i,\ell}}.
```

This is a convex combination of $z_i$ and $1$, proving the same bounds
at every interior state. It does not require native integer parity.

Finally put $R=H/m\ge1$. Each $r_i$ lies in $[1/R,R]$. A product of
$j$ consecutive factors is at most $R^j$, and its reciprocal-complement
representation bounds it by $R^{q-j}$. Thus

```math
P_{i,j}\le R^{\min(j,q-j)}
\le R^{\lfloor q/2\rfloor},
```

including the full product $1$. This proves the claimed distortion exponent.

## 2. Broken original adjacencies and word factors

Retain distinct labels on the original $n$ bits while performing the word
operations. A directed original adjacency is preserved when two originally
successive labeled bits are still successive in the final cyclic order.
Let $s$ be the number of broken original directed adjacencies.

If $s=0$, the final labeled cyclic word is a rotation of the original.
If $s>0$, its maximal preserved original runs give exactly $q=s$ nonempty
pieces. These are disjoint contiguous intervals in the original cyclic word
and are permuted, preserving each interval's internal order. This is the
partition to which §1 applies. Duplicate unlabelled bit strings cause no
problem: the labels supply a valid historical partition, and the factor
estimate below concerns the unlabelled word itself.

Let $p_W(k)$ denote the number of distinct cyclic binary factors of length
$k$, with $1\le k\le n$. Any final factor not crossing a new seam already
occurs in $W$. For each of the $s$ new seams, at most $k-1$ starting
positions yield a length-$k$ factor crossing it. A factor crossing multiple
seams can be overcounted harmlessly. Therefore

```math
p_{\mathrm{new}}(k)\le p_W(k)+s(k-1).
```

Each operation $PXQZR\mapsto PZQXR$ cuts at most four directed
adjacencies in the CURRENT cyclic labeled word. Consequently it can destroy
at most four still-preserved ORIGINAL adjacencies. Restoring original edges
can only reduce their broken count. After $t$ sequential swaps,

```math
s\le4t.
```

The swapped blocks may have unequal lengths or weights; different operations
may overlap or be nested. Empty intervening words only reduce the number
of cut edges. Rerooting the cyclic word changes no directed adjacency.

**Disposition: ACCEPT** these bounds. The labeling qualification avoids
an ambiguous count of adjacencies between identical unlabelled bits.

## 3. Q5 specialization and fifteen-swap exclusion

### Reference properties actually used

The supplied primary source proves for its ONE reference word/profile:

```math
n=10456,\qquad u=6597,\qquad
m>332049,\qquad H<2^{23},\qquad
\gcd(n,u)=1.
```

Its source-index interval $2\le j<n-2$ is a mechanical core of length
$n-4=10452$. A mechanical word has at most $k+1$ length-$k$ factors.
For $1\le k\le n-4$, the core contains $n-k-3$ full length-$k$
windows, leaving exactly $k+3$ cyclic starting positions whose windows
are not wholly within the core. Hence

```math
p_W(k)\le(k+1)+(k+3)=2k+4.
```

This last bound is on the entire CYCLIC word, including all boundary and
wraparound windows; none are silently discarded.

### Height calculation

The reference ratio satisfies

```math
H/m<2^{23}/332049<26,
```

because $26\cdot332049=8633274>8388608=2^{23}$.
For $t\le15$, we have $s\le60$. If $s>0$, §1 with $q=s$ gives

```math
H_{\mathrm{new}}
\le H(H/m)^{\lfloor s/2\rfloor}
<2^{23}26^{30}<2^{166}.
```

For $s=0$, the rotation has the original peak and the same final bound.
The last power comparison has a short exact certificate:

```math
26^4=456976<2^{19},\qquad
26^2=676<2^{10},\qquad
26^{30}=(26^4)^7 26^2<2^{143}.
```

These are elementary displayed arithmetic, not numerical trajectory evidence.

### Native contradiction

Suppose the new word had a positive ordinary-integer affine fixed point.
Integer endpoint equality forces all prescribed shortcut branches native:
the first wrong branch would create an uncancellable dyadic denominator.
Its actual least period must be $n$, since any repetition count divides
both its unchanged length $n$ and odd count $u$, whose gcd is one.
Therefore all $n$ native source states are distinct.

Equal native factors of length $166$ force equal source residues modulo
$2^{166}$. Since every new source state lies strictly between zero and
$2^{166}$, two equal factors would force two equal integer source states.
Thus an integer cycle would require

```math
p_{\mathrm{new}}(166)=n=10456.
```

But $166\le n-4$, so the factor estimate yields

```math
p_{\mathrm{new}}(166)
\le2\cdot166+4+60(166-1)
=336+9900=10236<10456.
```

This contradiction excludes an ordinary positive integer fixed point for
EVERY word obtainable from this Q5 reference by at most fifteen sequential
swaps of the stated kind.

**Disposition: ACCEPT.** The proof needs neither an imported convergence
basin nor a bound on peaks of arbitrary cycles. It derives the required
peak bound for the specified rearrangement class from its reference profile.

## 4. Scope and remaining comparisons

- This is a repair exclusion about the Q5 mechanical-core reference. It is
  NOT a general improvement of SRPF-R2's seven-exchange statement, whose
  reference is the different word $A^{1369}B^{2490}$.
- The conclusion excludes positive integer affine fixed points in the stated
  class. It does not exclude positive native finite paths with nonzero return
  error, the full moderate row, or all possible repairs of Q5.
- The reference need not be integral. Its positive rational profile supplies
  the height comparison; integrality is introduced only in the contradiction.
- The convex-combination proof depends on nonnegative affine translations.
  An extension to signed or arbitrary affine maps is not reviewed.
- The factor-count and distortion bounds are sufficient and may be coarse.
  Fifteen is not asserted to be an optimal exchange threshold, and sixteen
  exchanges are not asserted sufficient for native closure.
- No external novelty judgment is made here. The author/prior-audit lane
  must compare existing profile permutation, seam and factor-complexity
  theorems before claiming an externally new mechanism or bound.

## 5. Final review disposition

**ACCEPT** the normalized seam recurrence, exact convex weights, boundary and
interior distortion bounds, $K\le(H/m)^{\lfloor q/2\rfloor}$, the
broken-adjacency/factor estimates, and the Q5-specific exclusion through
fifteen sequential swaps. All constants and cyclic/label cases stated in
the request are accounted for. No required mathematical repair was found.
Apply the scope qualifications in §4. Subsequent stronger claims or changed
mathematics require a separate delta review.
