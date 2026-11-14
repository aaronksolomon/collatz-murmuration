# Q5 wave 2: genuine word changes with constant exact seam range

Author: **QUARTZ3**, with material contributions from internal task `placement_alternative`.
Date: **2026-11-13, America/Los_Angeles**. This artifact belongs to
[QUARTZ3/02](../2026-11-13-sr03-QUARTZ3-02-work.md). Status: **proved analytic candidate, independently accepted; no canonical adoption**.
The [independent review](independent-review-03.md) accepts the mathematical
body at SHA256 `41527e0d45e410d19706cda4b965331a51d349d1b507d90dd5f4bd9bd56f764b`;
this status/link update changes no mathematical statement.
The returned /01 remains frozen; independent review is separate from authorship. All arguments below are analytic;
the deterministic selection is defined but has not been enumerated or run.
No numerical search, trajectory computation, optimization, or formal check
has been performed.

## Current finding

There is a deterministic family of physically changed Q5 words indexed by
every integer $1\le m\le560$, obtained by $m$ noninterfering local
$1010\to1100$ changes, each implemented by the adjacent exchange
$01\to10$. For the explicit occurrence labeling,

```math
s=3m,\qquad K=2,\qquad
d_{\rm Ham}(V,W)=2m.
\tag{PA.1}
```

Moreover, every occurrence labeling realizing that same binary cyclic word
has at least $2m$ broken original adjacencies. This rules out both an
artificial relabeling explanation and a cyclic rotation of the original word.
For $m\ge49$, these physical words are outside the frozen uniform
$s\le97$ exclusion class even after minimizing over occurrence labelings.

The exact affected-start set at factor length $k\ge2$, its cardinality,
and $K$ are specified on the same word below. The global $K$-certificate
excludes all members with $m\le433$. An older affine monotonicity mechanism
gives a stronger clean-start certificate excluding all members with
$m\le452$. The second consequence absorbs the first as an exclusion claim.
Neither cutoff is asserted optimal.

The useful control is that many intrinsic word changes can coexist with
small exact $K$ and prescribed, explicitly tracked affected locations.
It is not a counterexample to an integer-conditioned tradeoff: the certified
members are nonintegral rational fixed profiles.

Section 8 gives a stronger information-loss control: swap at every cyclic
$010$ start. This single explicit physical word has 1121 noninterfering
cells, $K=2$, and $c_k=n$ for every $k\ge16$. The scalar $K/c_k$
certificate cannot fire at any height-admissible depth. Nevertheless a
fixed local output rule gives $p_W(23)\le56$, which excludes integer
closure. Counting affected occurrences loses the small language of those
affected windows. This is an application of older local-rule complexity
logic, not new arithmetic.

## 1. Sources, pins, and same-word definitions

All repository paths in this table are relative to
docs/research/integer-admissibility/.

| Source inspected | Exact blob | Use and boundary |
|---|---|---|
| coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/connected-compensation-analysis.md, Sections 2–4 | 759a6568d21449316390bd720b64336b7fd0921c | Q5 odd positions, its positive rational profile, $\eta<1/604$, reference minimum $>332049$, and (C24.5). |
| coordination/rounds/sr03/2026-11-13-sr03-QUARTZ3-01-files/profile-transport.md, (RT.4)–(RT.13) | 20b0a711c344cb5104152aa6c51e7a76a0ec66c1 | Exact occurrence-labeled $K$ and the full-profile transport theorem; fixed /01 material, not changed here. |
| coordination/rounds/sr03/2026-11-13-sr03-QUARTZ3-01-files/transport-boundary.md, (TB.8), (TB.11)–(TB.14) | 4ace20ef3e52448ec8b9c044f807841377398e6c | Exact prefix-product range, exact affected-start count, and the source-only bound $H<2^{22}$. |
| coordination/rounds/sr03/2026-11-13-sr03-QUARTZ3-01-files/q5-discrepancy-repair.md, (QD.3)–(QD.6), (QD.14) | 9724d4048b753a4dbbc50586538bec235f69f108 | Exact two-bit description of Q5, its irrational mechanical core, $p_V(k)\le2k+4$, and the already established $s\le97$ result. |
| direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md, RWZ-R31b/d/e and discussion; RWZ-R32 | 697a98dcd882bb78991d0fd5e1029f5b414854f8 | Localized edits, mechanical factor contamination, singleton shifts of a one, conditional maximal-factor transfer, and absolute mechanical factor fibers are prior. |
| coordination/rounds/sr03/2026-11-13-sr03-ONYX3-01-work.md, Entry 1, (O3.9) | ccf6239cae5903d71df1ad2e5adda3eeb549fb23 | The $01/10$ affine difference and its propagated numerator identity are explicitly prior; no new local swap identity is claimed. Only that targeted passage is used from this current file. |

The fixed row is

```math
n=10456,\qquad u=6597,\qquad z=n-u=3859,\qquad
D=2^n-3^u>0,\qquad \gcd(n,u)=1.
```

Write $\lambda=\log_2 3$, $\delta=n-u\lambda$, and
$\eta=2^\delta-1$. The original cyclic word $V$ has odd positions

```math
p_0=0,\quad p_1=1,\quad
p_t=\lfloor t\lambda\rfloor-1\quad(2\le t<u).
\tag{PA.2}
```

Its one positive rational fixed profile is $X_j$, with

```math
\min_j X_j>332049,\qquad H:=\max_jX_j<2^{22}.
\tag{PA.3}
```

Attach the original label $j$ to bit $V_j$. After the specified exchanges,
$W$ denotes the actual binary word in the same physical coordinates and
$Y_j$ its own positive rational fixed profile. The new fixed point and
all joins are determined by that single $W$. No unchanged integer entrance
is treated as supporting two forward words.

For any labeling realizing $W$ from $V$, its broken count is the number
of original directed label edges absent from the new circle. Let
$s_{\min}(V,W)$ be the minimum over all such labelings and cyclic root
choices. This minimum is distinguished from the explicit construction's
count $s$.

The transport parameter $K$ is exactly (RT.4): the largest cyclic
consecutive product of reference exit/next-entrance ratios for the chosen
piece permutation. Equivalently, it is the maximum ordinary seam-prefix
product divided by the minimum.

## 2. Analytic supply of noninterfering physical cells

The established mechanical core is the interval $2\le j<n-2$.
Its coding has density $\alpha=1/\lambda$ and prefix counts
$\lfloor\alpha(j+1)\rfloor$. Thus every linear factor of length $\ell$
has a number $q$ of ones satisfying

```math
|q-\alpha\ell|<1.
\tag{PA.4}
```

The elementary inequalities $3^2>2^3$ and $3^5<2^8$ give

```math
\frac32<\lambda<\frac85,\qquad
\frac58<\alpha<\frac23.
```

Consequently the core contains neither $00$ nor $111$: at length two,
(PA.4) forces at least one one, and at length three it forces at most two.
Consecutive core zero positions therefore have separation two or three.

We also need the precise end positions, so the cyclic boundary is not
discarded. Since
$1+\eta<605/604<9/8$ and $(9/8)^4<2$, one has
$0<\delta<1/4$. Formula (PA.2) then gives the first one positions
$0,1,2,3,5$, so the first core zero is 4. At the other end,

```math
1<\lambda+\delta<2,\qquad 3<2\lambda+\delta<4,
```

so the last two one positions are $n-5,n-3$. The last core zero is
$n-4$, and the remaining two tail bits, at $n-2,n-1$, are zeros.
There is exactly one cyclic $00$ edge in $V$, namely that tail edge.

There are $z-2=3857$ core zeros. List them as

```math
q_1<q_2<\cdots<q_{3857},
\qquad q_1=4,\quad q_{3857}=n-4.
```

Let $h$ count the gaps $q_{i+1}-q_i=2$. There are 3856 gaps, all of
size two or three, and their total is $n-8=10448$. Hence

```math
2h+3(3856-h)=10448,\qquad h=1120.
\tag{PA.5}
```

This is a symbolic count from the row and endpoint formulas. No zero
positions or parity words have been enumerated.

Define the eligible index set

```math
\mathcal E=\{i:1\le i\le3856,\ q_{i+1}=q_i+2\}.
```

Choose indices greedily in increasing order: take the least remaining
eligible index $i$, retain it, and remove $i$ and $i+1$ from further
consideration. Each retained index removes at most two eligible indices,
so this deterministic procedure retains at least 560 indices.
Let $i_1<i_2<\cdots$ denote its retained list.

For $1\le m\le560$, set

```math
a_j=q_{i_j}\quad(1\le j\le m).
\tag{PA.6}
```

At every selected site the physical four-bit context is $1010$, with
the swapped $01$ at positions $a_j,a_j+1$. Consecutive selected zero
indices differ by at least two, so consecutive selected physical sites
differ by at least four. The four-bit contexts, and in particular their
three changed edges, do not overlap. The cyclic gap through the fixed head
and tail is also at least four.

Define $W_m$ by swapping $01\to10$ at every selected site. No selected
site is the following zero of another selected site. The untouched zero
at $a_j+2$ is therefore available in every local change

```math
1010\longmapsto1100.
\tag{PA.7}
```

The same conclusions below hold for any nonempty subset of eligible indices
having no consecutive indices, not just this deterministic prefix family.
The choice of subset specifies actual affected locations; it does not give
arbitrary freedom to prescribe all possible contamination counts.

## 3. Physical word change and an intrinsic break lower bound

The two bits at each selected site change, and the cells are disjoint.
Thus $d_{\rm Ham}(V,W_m)=2m$. Distinct selected-site sets give distinct
rooted binary words: their original zero positions changed into ones
recover the selected set.

The explicit label permutation has exactly three broken original edges
per cell, at physical edge positions

```math
a_j-1,\quad a_j,\quad a_j+1.
\tag{PA.8}
```

All other original label edges remain in place. The changed-edge triples
are disjoint, hence $s=3m$.

For $a,b\in\{0,1\}$, let $N_{ab}(Z)$ count the cyclic physical edges
whose bit pair is $ab$. Directly within (PA.7), the old edge types
$10,01,10$ become $11,10,00$. Additivity over the disjoint edge triples
gives

```math
\Delta N_{00}=\Delta N_{11}=m,\qquad
\Delta N_{01}=\Delta N_{10}=-m.
\tag{PA.9}
```

In particular $N_{00}(W_m)=m+1$, whereas $N_{00}(V)=1$. These words
are not cyclic rotations of the original reference.

Any retained original directed label edge retains its bit-pair type.
Every realization of $W_m$ therefore has at least $m$ new $00$ edges
and at least $m$ new $11$ edges. These are disjoint edge sets, so every
labeling has at least $2m$ new edges, equivalently $2m$ broken old edges:

```math
\boxed{2m\le s_{\min}(V,W_m)\le3m.}
\tag{PA.10}
```

This lower bound survives cyclic root changes and arbitrary relabeling of
equal bits. For $m\ge49$, it is at least 98. Thus these members do not
merely acquire a large artificial break count inside a smaller known class.
No exact formula for $s_{\min}$ is asserted.

## 4. Exact seam-prefix range on this same word

Partition the original circle into the selected singleton $0$, its
following singleton $1$, and the nonempty intervening unchanged gaps.
The new order exchanges the two singletons in each cell and leaves all
gaps in place.

At a chosen cell let $x=X_{a_j}$. Its reference states are

```math
X_{a_j}=x,\qquad X_{a_j+1}=x/2,\qquad
X_{a_j+2}=(3x+2)/4.
```

The three consecutive new seam ratios, beginning at the end of the
preceding unchanged gap, are

```math
2,\qquad \frac{3x+2}{4x},\qquad \frac{2x}{3x+2}.
```

Their product is one. Starting with seam-prefix product one, the successive
prefix products across that cell are

```math
1,\quad2,\quad\frac32+\frac1x,\quad1.
\tag{PA.11}
```

Since $x>332049>2$, the middle product lies strictly between one and two.
The product resets to one before every later cell. All ordinary seam-prefix
products therefore lie in $[1,2]$, and both endpoints occur. By the exact
range identity (TB.8),

```math
\boxed{K(W_m)=2}
\tag{PA.12}
```

for every nonempty selected set, independently of $m$ and the selected
sites. This is the $K$ of the specified occurrence-labeled construction,
not a minimization over descriptions.

## 5. Exact affected starts and the global factor certificate

The physical positions do not change because each exchanged cell has
length two. At length $k\ge2$, the windows crossing at least one of the
three new edges of cell $j$ have starts exactly

```math
I_j(k)=\{a_j-k+1,\ldots,a_j+1\}\pmod n.
```

Thus the exact affected-start set and its cardinality are

```math
\mathcal C_k=\bigcup_{j=1}^m I_j(k),\qquad c_k=|\mathcal C_k|.
\tag{PA.13}
```

In this particular construction $\mathcal C_k$ also equals the set of
starts at which the new physical length-$k$ window differs from the
original window at the same physical start: exactly the bits at
$\{a_j,a_j+1\}$ changed. These affected windows need not be new distinct
factor types; no such inference is made.

Let $d_1,\ldots,d_m$ be the positive cyclic separations between the chosen
sites, including the final wraparound separation. Then

```math
\boxed{c_k=\sum_{j=1}^m\min\{d_j,k+1\}
       \le\min\{n,m(k+1)\}.}
\tag{PA.14}
```

Indeed the intervals in (PA.13) all have length $k+1$, and the uncovered
part of a cyclic gap of length $d_j$ has size $(d_j-k-1)_+$. This is
the same coverage calculation as (TB.11), specialized to the three-edge
clusters of one actual word. At $k=1$, the broken-edge contamination
count is zero instead; (PA.13)–(PA.14) are explicitly restricted to $k\ge2$.

The transport theorem and (PA.3), (PA.12) give

```math
\max_jY_j\le HK<2^{23}.
```

At $k=23$, $p_V(23)\le50$, so the established global certificate gives

```math
p_{W_m}(23)\le50+c_{23}\le50+24m<n
\qquad(1\le m\le433).
\tag{PA.15}
```

For example, the endpoint comparison is
$50+24\cdot433=10442<10456$. If the fixed profile were integral, native
admission and coprime counts would force $n$ distinct positive states,
all below $2^{23}$, and hence $n$ distinct native length-23 factors.
This contradicts (PA.15).

The simultaneous certificate is therefore explicit:
$K=2$, the exact location-dependent $c_{23}$ in (PA.14), and one
nonintegral rational fixed profile. This is not evidence that an integer
repair can attain those numbers.

## 6. Serious alternative: old affine monotonicity gives the stronger gate

This section uses physical position matching, as distinct from the
occurrence matching used to define $K$. It supplies a stronger conclusion
on the same family by an older mechanism.

Atomize the reference and new word at the endpoints of every selected
two-bit cell and at every remaining bit. An unchanged atom has the same
positive-slope affine map in both words. A selected cell has maps

```math
T_{01}(x)=\frac{3x+2}{4},\qquad
T_{10}(x)=\frac{3x+1}{4}=T_{01}(x)-\frac14.
\tag{PA.16}
```

The cell slopes agree, and the new additive offset is smaller. At any
atom boundary, compose a complete circuit of these atoms. Every composition
has the same total slope $R=3^u/2^n<1$. Increasing affine maps preserve
the offset ordering, and at least one atom has a strict decrease.
Therefore the new full-cycle affine offset is strictly smaller than the
reference offset at that boundary. Dividing their offsets by the common
positive $1-R$ gives

```math
Y_j<X_j<2^{22}
\quad\hbox{at every atom boundary}.
\tag{PA.17}
```

The only positions not covered by this comparison are the $m$ internal
cell positions $j=a_i+1$. At those positions one still has

```math
Y_{a_i+1}
=T_1(Y_{a_i})<T_1(X_{a_i})
=2X_{a_i+2}-\frac12<2H.
```

This recovers the global height estimate without using profile transport.
More significantly, all clean length-$k$ starts lie among the atom
boundaries, since every internal cell position $a_i+1$ belongs to
$\mathcal C_k$. Every clean start therefore has its OWN new state below
$2^{22}$, by (PA.17).

For $k=22$, the $n-c_{22}$ clean starts carry factors already present
in $V$, hence at most $p_V(22)\le48$ factor types. If the new profile
were integral, its source states would be distinct. Two of these clean
starts with the same length-22 factor would have congruent sources modulo
$2^{22}$; both sources are positive and below $2^{22}$, so they would
be equal, a contradiction.

It follows that the exact local certificate

```math
c_{22}<n-48=10408
\tag{PA.18}
```

excludes ordinary integer closure. Using (PA.14), it applies to every
member with $m\le452$, because

```math
48+23\cdot452=10444<10456.
\tag{PA.19}
```

No global $2^{22}$ bound on the new profile was assumed. The potentially
higher mid-cell sources were excluded from the clean start set using their
actual locations on this same word.

Thus all $49\le m\le452$ provide analytically specified physical words
outside every $s\le97$ labeling, yet are excluded by the older
monotonicity plus clean-factor mechanism. The $m\le433$ global
$K$-certificate remains a correct, weaker checkpoint and is not a second
independent obstruction. For larger $m$, (PA.18) may still apply to the
actual location set; no such enumeration or optimal threshold is claimed.

## 7. Strongest-prior disposition

### Closest external monotonicity antecedent

Lorenz Halbeisen and Norbert Hungerbühler, *Optimal bounds for the length
of rational Collatz cycles*, Section 3, Lemma 4, printed p. 4,
[primary author PDF](https://people.math.ethz.ch/~halorenz/publications/pdf/collatz.pdf),
inspected in its primary author-hosted text on 2026-11-13. For equal-length/equal-weight words,
prefix-count dominance gives the reverse strict ordering of their affine
numerators. Moving a one earlier is an elementary instance. Applied at
each rotation whose cut is outside the modified cells, it already supplies
the physical-position ordering in (PA.17). Hence the height mechanism in
Section 6 is inherited, not a new affine comparison theorem.

The broader affine-ordering work of Kubo–Makino–Sakamoto, ISAAC 2024,
[DOI 10.4230/LIPIcs.ISAAC.2024.44](https://doi.org/10.4230/LIPIcs.ISAAC.2024.44),
Theorems 1 and 3, is an additional comparison for affine composition order
and interval exchanges. The Collatz-specific Lemma 4 above is the closer
source for this family.

### Repository absorption

- ONYX3 (O3.9) already writes (PA.16) and its propagated numerator difference.
  The $01/10$ local arithmetic receives no new credit.
- RWZ-R31d already realizes one-position shifts of a mechanical one as
  singleton bridge edits. The general idea of a lawful local left shift
  is prior.
- RWZ-R31b and its discussion already count factor starts contaminated
  by localized or multiple edit bands. Formula (PA.14) is the exact
  coverage specialization from the frozen (TB.11), not a new factor theorem.
- RWZ-R31e already expresses the logical transfer from factor uniqueness
  to an edit-dispersion obstruction. Here the same-word monotonicity pays
  the required clean-source height condition on a different declared class.
- RWZ-R32 classifies absolute-phase fibers of the rational mechanical
  reference. It does not classify factors after these physical swaps.
  Q5's finite irrational mechanical segment has not been identified with
  that rational necklace, so its graph cannot silently be substituted here.
  The exact affected-start set retains the physical phases for a future
  comparison, but this draft uses only the established factor-count bound.
- Frozen Q3-L3 and (TB.8) already provide the general $K$-transport and
  range language. Section 4 evaluates that existing quantity exactly for
  this physical family.

The conservative retained payload is a same-word control and a scoped
extension: explicit changed words with $2m\le s_{\min}\le3m$, exact
$K=2$, and exact affected-start locations, together with a stronger
already-known-mechanism exclusion for the displayed subclass. No new
conservation law, native family, or external priority is claimed.

## 8. A fully affected word still has a small factor language

Now select every cyclic occurrence of $010$ in the original Q5 word,
and swap its first two bits. Call the resulting word $W_\star$.
This selection is a fixed local rule, not an arbitrary externally supplied
mask. We prove the noninterference, count, and cyclic gap bounds explicitly.

### 8.1 The core event sequence is itself mechanical

For the infinite reference coding $S$, let

```math
\beta=1-\alpha,\qquad
\gamma=\frac1\beta=\frac{\lambda}{\lambda-1},\qquad
\kappa=3-\gamma=\frac{2\lambda-3}{\lambda-1}.
```

The zero indicator of $S$ is

```math
1-S_j=\lfloor\beta(j+2)\rfloor-\lfloor\beta(j+1)\rfloor.
```

This follows by writing $\alpha=1-\beta$; the arguments are irrational,
so the corresponding ceiling and floor differ by one. Inverting this
prefix-count coding shows that its zero positions are
$\lfloor t\gamma\rfloor-1$, $t=1,2,\ldots$.
Its first zero at position 1 was removed in forming Q5. Thus the core zeros
listed in Section 2 satisfy

```math
q_i=\lfloor(i+1)\gamma\rfloor-1
\qquad(1\le i\le3857).
\tag{PA.20}
```

Since $2<\gamma<3$, subtracting the two adjacent expressions and replacing
$\gamma-2$ by $1-\kappa$ gives the exact gap-two indicator

```math
e_i:=\mathbf1_{\{q_{i+1}-q_i=2\}}
=\lfloor(i+2)\kappa\rfloor-\lfloor(i+1)\kappa\rfloor.
\tag{PA.21}
```

The small exact comparisons $3^7=2187>2048=2^{11}$ and
$3^5<2^8$ give

```math
\frac{11}{7}<\lambda<\frac85,\qquad
\frac14<\kappa<\frac13.
\tag{PA.22}
```

Every three consecutive entries of this mechanical event sequence contain
at most one event, because their sum is strictly less than $3\kappa+1<2$.
Every four contain at least one, because their sum is strictly greater than
$4\kappa-1>0$. Consecutive event indices therefore have separation three
or four. At event $i$, the first zero gap is two, followed by gaps of
three until the next event. Accordingly the PHYSICAL separations between
consecutive core $010$ starts are

```math
2+3(3-1)=8\quad\hbox{or}\quad2+3(4-1)=11.
\tag{PA.23}
```

There are exactly 1120 core events by (PA.5). This also shows that the
earlier greedy selection loses no events on the core; the weaker supply
of 560 was sufficient for its stated subclass.

### 8.2 Head and tail exceptions are paid

The only extra cyclic $010$ outside the core-event list starts at
$n-4$, with bits at $n-4,n-3,n-2$. The two later zero positions,
$n-2,n-1$, are not starts of $010$, and the initial head bits are ones.
Thus the total number of selected cells is exactly

```math
m_\star=1121.
\tag{PA.24}
```

We must also check that this added cell does not interfere with a preceding
one. The source bound on $\eta$ implies the stronger $\delta<1/8$:
indeed $\eta<1/16$, and the binomial coefficients bounded by powers of
eight give
$(1+1/16)^8<\sum_{j\ge0}(8/16)^j=2$.
Together with $\lambda<8/5$, this yields
$4<3\lambda+\delta<5$, so (PA.2) gives a one at $n-6$.
The already established positions $n-5,n-3$ are also ones.

In particular there is no extra $010$ at $n-6$ or $n-7$: the former
starts with a one, and the latter is followed by the two ones at $n-6,n-5$.
The previous selected start is at most $n-9$, leaving at least five
positions before the added start $n-4$. Equivalently, a potential
boundary $01010$ does not occur. In the core such a length-five word
would have only two ones, contradicting $5\alpha>3$ and (PA.4).
The fixed head and the just-checked tail exhaust the possible exceptions.

For an upper cyclic gap bound, the first core event has index at most four.
Since $q_1=4$ and every zero gap is at most three, its physical start is
at most 13. The last core event is among the final four core-gap indices.
Its separation from $q_{3857}=n-4$ is therefore at most
$2+3\cdot3=11$. Finally, the cyclic separation from the added start
$n-4$ to the first start is at most $4+13=17$.

Thus all selected physical cells are noninterfering and their positive
cyclic start separations satisfy

```math
4\le d_i\le17.
\tag{PA.25}
```

The previous seam, bigram, and physical-change arguments apply unchanged:

```math
K(W_\star)=2,\quad s=3363,\quad
s_{\min}(V,W_\star)\ge2242,\quad
d_{\rm Ham}(V,W_\star)=2242.
\tag{PA.26}
```

These are properties of an actual changed binary cyclic word.

### 8.3 Exact scalar certificate failure

By (PA.14) and (PA.25), every length-$k$ start is affected as soon as
$k+1\ge17$:

```math
\boxed{c_k(W_\star)=n\quad(16\le k<n).}
\tag{PA.27}
```

Since $H\ge\min X_j>332049>2^{18}$, the height condition
$HK=2H\le2^k$ can hold only for integer $k\ge20$.
At every such depth, (PA.27) makes the other part of the scalar certificate,
$p_V(k)+c_k<n$, impossible. Therefore the exact scalar $K/c_k$
certificate from (TB.12) does not fire for this specified occurrence
labeling at any depth allowed by its own height premise. An alternative
labeling's exact certificate is not evaluated here. This is not native
feasibility or a limitation of factor methods.

### 8.4 A fixed local output rule rejects the same word

The simultaneous swaps are exactly the cyclic rule

```math
(W_\star)_j
=V_j+\mathbf1_{\{V_jV_{j+1}V_{j+2}=010\}}
     -\mathbf1_{\{V_{j-1}V_jV_{j+1}=010\}}.
\tag{PA.28}
```

An output block of length $k$ is therefore determined by the original
input block from one position before its start to two positions after its
last entry, a block of length $k+3$. Hence

```math
\boxed{p_{W_\star}(k)\le p_V(k+3)\le2k+10}
\qquad(1\le k\le n-7).
\tag{PA.29}
```

This direct factor-map argument is the standard complexity bound for a
fixed finite local rule. It must not be transferred to arbitrary selected
subsets: an arbitrary selection mask can supply additional information.

At $k=23$, the same word has

```math
\max Y_j\le HK<2^{23},\qquad
p_{W_\star}(23)\le56<n.
\tag{PA.30}
```

Native factor injectivity therefore excludes its ordinary integer fixed
point, even though every length-23 occurrence start is physically affected
and the exact scalar contamination certificate fails at every permitted
depth.

This is the strongest information-loss control in the draft. The lost
information is the small language generated by the dirty windows, not an
additional independent arithmetic charge. It is an explicit fixed-rule
specialization of existing affine order and factor-complexity mechanisms.

## 9. What remains unresolved

The family shows that intrinsic departure from the small-break class does
not itself force large $K$, even after removing occurrence-label
artifacts. It does not show that $K$ and factor contamination can be
chosen independently without restrictions. Their relationship is given
here only by the explicit formulas for one class.

In particular it does not refute the integer-conditioned necessary
tradeoff in (TB.12): the same-word certificates reject the stated members.
The fully affected local-rule word additionally shows why nonfiring of
the scalar version does not indicate a native survivor: its dirty-factor
language is still tiny, and the stronger factor test rejects it.
The smallest remaining admission question is what an ordinary integer
fixed point forces beyond the exact seam range and physical affected-start
set for rearrangements outside this monotone-cell class. No integer
survivor, sharp minimal-label count, arbitrary-future peak control, or
return-quality consequence has been established.
