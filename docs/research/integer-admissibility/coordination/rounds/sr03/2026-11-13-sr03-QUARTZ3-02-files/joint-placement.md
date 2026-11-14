# QUARTZ3 — Joint seam placement, reset composition and clean factor fibers

Author: **QUARTZ3**, with material contributions from internal task `placement_prior`.
Date: 2026-11-13 (America/Los_Angeles). Status: **independently accepted
analytic coordination candidate; no canonical adoption**. The band-reset observation
in §4 was supplied by root QUARTZ3 and developed jointly here. The explicit
swap-family input is credited to internal task `placement_alternative`.
This artifact belongs to [QUARTZ3/02](../2026-11-13-sr03-QUARTZ3-02-work.md); the returned /01 files remain frozen.
No numerical research code, trajectory run, search, or formal check was run.

Independent noncoauthor [review 02](independent-review-02.md) accepts
JP.1–JP.24 / §§1–10 at its captured version. [Review 04](independent-review-04.md)
accepts the explicit §12 family, JP.25–JP.31, against whole-file SHA256
`37c80ac674ef22d9c8990ee9fdbfab4c975a22050a41d6011b4d357ff1df8223`.
The §11 Q5 input has its own [review 03](independent-review-03.md).
This publication changes only status/link metadata from the reviewed §12
version; the mathematical body is unchanged. Section 7's pending-review
classification records an earlier checkpoint and is superseded by these
receipts. The current consolidation and source comparisons are in work /02.

## Current finding and adverse alternative

The scalar envelope $HK$ can be replaced by phase-specific intervals attached
to the SAME labeled rearrangement and then tested only on its clean factor
starts. More structurally, disjoint physical edit bands have an exact reset
law: their seam excursions do not accumulate multiplicatively with band
count. For adjacent swaps this yields $K=2$ for one orientation and $K=4$
when both orientations occur, regardless of the number of separated bands.

These are useful consequences of the existing transport representation.
The arithmetic step remains native-cylinder packing. Retaining every exact
transport weight instead reconstructs the classical fixed-point equation;
it is not an additional integer condition. The one-sided swap application
is also absorbed by classical affine prefix-dominance monotonicity plus the
existing factor gate. No universal extension of the frozen $s\le97$ theorem,
or strict separation from every strongest prior on one individual word, is
claimed here.

The adverse alternative is retained throughout: a more detailed certificate
may improve a lossy scalar projection while contributing no new arithmetic
resource and no new rejection beyond an already available local comparison.

## 1. One fixed labeled object

Use the setup and notation of frozen
[the frozen profile-transport proof](../2026-11-13-sr03-QUARTZ3-01-files/profile-transport.md),
especially (RT.2)–(RT.10). The reference cyclic word $V$ has positive rational
profile $X$, length $n$, weight $u>0$, and

```math
a=3^u/2^n<1.
```

Fix one cut into reference-contiguous pieces and one permutation of those
particular occurrences. No reversal, duplication, deletion, or bit change is
performed on the labeled pieces. The resulting cyclic binary word is $W$.
For its pieces in NEW order,

```math
F_i(x)=\alpha_i x+\beta_i,
\quad v_i^+=F_i(v_i^-),
\quad r_i=v_i^+/v_{i+1}^-,
\quad \theta_i=\alpha_i v_i^-/v_i^+,
\quad c_i=1-\theta_i.
\tag{JP.1}
```

Then $\prod r_i=1$, $\prod\theta_i=a$, $0<\theta_i\le1$, and
$c_i>0$ precisely when piece $i$ contains an odd branch. Put

```math
P_0=1,\qquad P_{i+1}=r_iP_i,\qquad
\mathcal A=\{i:c_i>0\}.
\tag{JP.2}
```

The set $\mathcal A$ is nonempty. For a new physical source position $j$,
let $\pi(j)$ be its original occurrence label and $i(j)$ its current piece.
Define the positive phase function

```math
G_j=P_{i(j)}X_{\pi(j)}.
\tag{JP.3}
```

The word, permutation, absolute phases, broken-edge set, factors, $P$, and
$G$ all refer to this ONE object. They are not independently optimized.
Across a family, only the declared cuts and permutations vary; $V$ and $X$
stay fixed. Changing the origin multiplies every $P_i$ by one common positive
constant, which cancels from the bounds below. Inserting intact cuts leaves
$P$, $G$, and the active support extrema unchanged. The aggregate moment in
§2 depends on the declared grouping; no grouping-invariance is asserted for
that relaxation. Maximal intact runs are a natural fixed convention.

## 2. A local envelope from the exact transport weights

At the entrance of piece $i$, put

```math
h_i=\frac{y_i/v_i^-}{P_i}.
```

Dividing (RT.8) by $P_{i+1}=r_iP_i$ gives the exact recurrence

```math
h_{i+1}=\theta_i h_i+c_i/P_i.
\tag{JP.4}
```

For any boundary $j$, its unique cyclic solution is

```math
(1-a)h_j
=\sum_i \frac{c_i}{P_i}
 \prod_{t\in(i,j)}\theta_t,
\tag{JP.5}
```

where $(i,j)$ is the cyclic interval AFTER $i$ and BEFORE $j$, containing
between zero and $q-1$ indices. The coefficients of $1/P_i$ in (JP.5),
divided by $1-a$, sum to one. Therefore

```math
\frac1{\max_{i\in\mathcal A}P_i}
\le h_j\le
\frac1{\min_{i\in\mathcal A}P_i}.
\tag{JP.6}
```

There is also an aggregate bound that keeps some weight information. Define

```math
T_+=\sum_i c_i/P_i,
\qquad T_-=\sum_i c_i/(\theta_iP_i).
```

Every product in (JP.5) is at most $1$ and at least $a/\theta_i$.
Consequently

```math
\frac{aT_-}{1-a}\le h_j\le\frac{T_+}{1-a}.
\tag{JP.7}
```

Set

```math
\gamma_-=
\max\left\{\frac1{\max_{\mathcal A}P_i},
             \frac{aT_-}{1-a}\right\},
\qquad
\gamma_+=
\min\left\{\frac1{\min_{\mathcal A}P_i},
             \frac{T_+}{1-a}\right\}.
\tag{JP.8}
```

At an interior point of piece $i$, normalization by $G_j$ gives
$h=\vartheta h_i+(1-\vartheta)/P_i$, with
$\theta_i\le\vartheta\le1$. This value lies between $h_i$ and
$h_{i+1}$. Thus the same bounds hold throughout each piece:

```math
\boxed{\gamma_-G_j\le Y_j\le\gamma_+G_j
\quad\text{at every physical source position }j.}
\tag{JP.9}
```

Purely even pieces have $\theta_i=1$ and constant $h$; they need no separate
exception. Since $T_-\ge T_+>0$, (JP.7) also yields

```math
\frac{\gamma_+}{\gamma_-}\le\frac1a,
\qquad
\frac{\max_j h_j}{\min_j h_j}\le\frac1a.
\tag{JP.10}
```

For Q5, $a^{-1}=1+\eta<605/604$. Hence the moment version places each
state in a narrow relative interval around the phase function $G$. This is
a comparison law, not a second correction budget. It is elementary positive
affine-cycle structure; direct arc/complement comparison also implies such
relative bounds. The support-only version (JP.6) already suffices for the
explicit applications below and has no division by the small row detuning.

The old all-state bound follows by discarding this placement: with
$P_{\min}=\min_iP_i$ and $P_{\max}=\max_iP_i$,
$Y_j\le X_{\pi(j)}P_{i(j)}/P_{\min}\le HK$, where
$K=P_{\max}/P_{\min}$. Thus (JP.9) retains information that the scalar
$HK$ projection throws away.

## 3. Couple those intervals to the actual clean factor fibers

Fix $1\le k<n$, and let $C_k$ be the NEW physical starts whose length-$k$
window contains no broken original adjacency. For $j\in C_k$,

```math
W[j,j+k)=V[\pi(j),\pi(j)+k).
```

Partition $C_k$ by these actual reference factors $f$, retaining every
absolute phase $\pi(j)$. Let $a_f\in\{1,\ldots,2^k\}$ denote the least
positive native representative of $f$. Assume $\gcd(n,u)=1$; an integral
fixed profile would then be native with $n$ distinct states.

Write $L_j=\gamma_-G_j$, $U_j=\gamma_+G_j$. For the clean fiber of $f$,
each selected integer would have to belong to

```math
\mathcal I_j=
\{a_f+2^k z:z\in\mathbb Z_{\ge0},\ L_j\le a_f+2^kz\le U_j\}.
\tag{JP.11}
```

Consequently every subcollection $J$ of that fiber must satisfy

```math
|J|\le\left|\bigcup_{j\in J}\mathcal I_j\right|.
\tag{JP.12}
```

Failure excludes an integer fixed point. Nonfailure supplies only a static
distinct assignment, not the branch recurrence or closure.

For upper bounds alone, sort that fiber's caps as
$U_{(1)}\le\cdots\le U_{(m)}$. The exact nested-capacity criterion for
this RELAXATION is

```math
U_{(r)}\ge a_f+(r-1)2^k\qquad(1\le r\le m).
\tag{JP.13}
```

Necessity follows by counting the first $r$ slots. Sufficiency for the static
relaxation follows by assigning $a_f+(r-1)2^k$ to the $r$th smallest cap.
Different factors have different residues and cannot conflict.

Two particularly simple sufficient rejection tests are useful:

* More than $p_V(k)$ clean starts satisfy $U_j\le2^k$.
* Two clean starts in the SAME factor fiber have
  $\max(U_j,U_t)-\min(L_j,L_t)<2^k$.

The second criterion can reject even when both states are far above $2^k$:
two distinct integers in one residue class cannot fit in an interval shorter
than the modulus. Neither criterion requires a cap on dirty states or on the
global peak. Exact residue capacities are established prior mechanisms;
(JP.9) supplies the lawful locations for this selected rearrangement.

For Q5, one may use $p_V(k)\le2k+4$ through $k\le n-4$. RWZ-R32's exact
inverse-shift fibers cannot simply be substituted: Q5's long core is an
irrational mechanical segment with explicit exceptional bits, and its entire
cyclic word has not been identified with the rational mechanical necklace of
slope $u/n$. Exact fibers in (JP.11) mean the factors of the actual Q5 word.

## 4. Disjoint-band reset and nonaccumulation

This observation was supplied by root QUARTZ3. Take disjoint physical bands
of the original word, with untouched separating bits. Inside each band,
permute its own reference pieces; retain all other occurrence positions.
For one band, let $A,B$ be its original entrance and exit states and
$(a_i,b_i)$ the endpoints of its constituent pieces.

The product of the entrance seam, all internal seams, and the exit seam is

```math
\frac{A}{a_{\mathrm{first}}}
\left(\prod_{\mathrm{internal}}
 \frac{b_i}{a_{\mathrm{next}}}\right)
\frac{b_{\mathrm{last}}}{B}
=\frac AB\prod_i\frac{b_i}{a_i}=1.
\tag{JP.14}
```

The last equality uses telescoping in the ORIGINAL band order. This retains reference endpoint data; repaired numerical endpoints need not equal $A,B$. Only the product $P$ resets, not the repaired/reference state ratio. Thus each
band's seam excursion begins at the external baseline $1$ before its entrance
seam and returns to $1$ at the first untouched source after it. The value at
the first reordered source itself need not be $1$.

Let $[l_i,u_i]$, including the baseline $1$, be the range of cumulative $P$
within band $i$. If $K_i=u_i/l_i$, the whole rearrangement has

```math
\boxed{
K_{\mathrm{global}}=\frac{\max_i u_i}{\min_i l_i}
\le\bigl(\max_i K_i\bigr)^2.}
\tag{JP.15}
```

If all excursions are at least $1$, or all at most $1$, then
$K_{\mathrm{global}}=\max_iK_i$. The square follows from
$u_i\le K_i$ and $l_i\ge1/K_i$, and is sharp for one excursion
$[1,K]$ together with another $[K^{-1},1]$. The adjacent-swap examples below
realize that geometry in the allowed affine setup.

Only the union of affected factor starts grows with band count; $K$ does not
grow as the product of the band envelopes. This is the precise composition
answer. It follows from endpoint balance and retains the same reference
occurrences, rather than independently selecting cheap entrances for each band.

## 5. Adjacent swaps: concrete calibration and its absorption

Take separated adjacent pairs, with at least one untouched bit between pairs.
Each pair is exchanged internally, preserving its original labels. If the
reference pair is $01$ and its source value is $x$, its excursion values are

```math
1,\quad2,\quad\frac32+\frac1x,\quad1.
\tag{JP.16}
```

For a reference pair $10$ at source $x$, they are

```math
1,\quad\frac{2x}{3x+1},\quad\frac12,\quad1.
\tag{JP.17}
```

These follow by inserting the reference states $x$, $x/2$, and
$(3x+2)/4$ in the first case, and $x$, $(3x+1)/2$, and $(3x+1)/4$
in the second. Under $x\ge2$, a forward $01\to10$ swap has range
$[1,2]$, and a reverse $10\to01$ swap has range $[1/2,1]$.
Thus any number of separated swaps in one orientation has $K=2$; if both
orientations occur, $K=4$.

At every unchanged physical source, $P=1$ and its occurrence label is its
original phase. For the active-support envelope, a moved odd source has
$P=2$ in a forward swap and $P=1/2$ in a reverse swap; unchanged odd sources
have $P=1$. Therefore

```math
Y_j\le X_j\quad\text{at unchanged sources for forward-only swaps},
```

and

```math
Y_j\le2X_j\quad\text{at unchanged sources when reverse swaps occur}.
\tag{JP.18}
```

Q5 has all reference sources above $332049$, so the source guard is paid.
Its published bound $H<2^{22}$ is also paid. For $k\ge2$ and a pair
beginning at $a_i$, the affected length-$k$ starts are exactly
$[a_i-k+1,a_i+1]$ cyclically, so their union has size at most $m(k+1)$
for $m$ swaps. These are the starts affected by the three broken adjacency
positions $a_i-1,a_i,a_i+1$, as well as by the two changed binary positions.

The following are therefore GUARANTEED RANGES from the stated bounds,
conditional on supplying the indicated separated sites:

| Swap class and selected envelope | Depth $k$ | Sufficient rejection inequality | Guaranteed range |
|---|---:|---|---:|
| Forward only, global $HK<2^{23}$ | $23$ | $50+24m<10456$ | $m\le433$ |
| Forward only, local clean cap $Y_j<2^{22}$ | $22$ | $48+23m<10456$ | $m\le452$ |
| Both orientations, global $HK<2^{24}$ | $24$ | $52+25m<10456$ | $m\le416$ |
| Both orientations, local clean cap $Y_j<2^{23}$ | $23$ | $50+24m<10456$ | $m\le433$ |

These comparisons do not exhibit an individual word on which exact $HK$
and exact affected-start counting fail: overlaps or a sharper reference peak
can improve the scalar test. The displayed improvements are strict improvements
of the declared coarse guarantees, not a claimed strict separation from every
available prior for a fixed word.

The alternative helper's forward family uses noninterfering
$1010\to1100$ cells. Each cell raises both cyclic bigram counts $N_{00}$
and $N_{11}$ by one, with exterior edges unchanged. Consequently any occurrence
labeling of its resulting binary word must have at least $2m$ new edges:
retained reference edges cannot supply either excess, and every new edge
has only one type. Thus a supplied member with $m\ge49$ is genuinely outside
the frozen $s\le97$ class, even after minimizing over occurrence labelings.
Existence and placement of the declared Q5 sites belong to that helper's
construction; this note does not assert that every integer $m$ up to a table
endpoint is realized. Mixed orientations need their own minimal-seam argument
if a beyond-$97$ claim is made for them.

**Adverse absorption.** At the branch-map level
$F_{01}(x)=3x/4+1/2$ and $F_{10}(x)=3x/4+1/4$.
Replacing separated $01$ bands by $10$ preserves all band slopes and reduces
their offsets. Positive propagation around the cycle therefore already gives
reference domination at the unchanged phases. More generally this ordering
is the classical prefix-dominance monotonicity in Halbeisen–Hungerbühler,
Lemma 4. The forward-only local rejection is absorbed by that simpler law
plus the known factor gate. Mixed-sign envelopes need no common offset sign,
but no separate arithmetic resource is supplied.

## 6. Exact absorption boundary and sharp relaxed countermodel

If all $r_i$ and $\theta_i$ are retained, (JP.5) gives the unique $h_j$,
hence the unique positive rational fixed profile. Undoing normalization gives
the usual affine sum

```math
Y_0=\frac{\sum_i\beta_i\prod_{t>i}\alpha_t}{1-a}.
\tag{JP.19}
```

Thus checking integer realization of these exact values is the classical
fixed-point test, not a new gate. The purpose of (JP.6)–(JP.13) is to
discard information in a controlled way and obtain structural bounds before
evaluating that exact predicate.

Conversely, keep $P$, the allowed active set $\mathcal A$, and $a$, but
discard the individual contraction factors in the normalized recurrence.
Its support envelope (JP.6) is sharp in this RELAXED carrier. Choose one
$j\in\mathcal A$, let all other active $\theta_i$ tend to $1$, and set
$\theta_j=a/\prod_{i\ne j}\theta_i$. For sufficiently small perturbations
all factors lie in $(0,1]$, keep product $a$, and keep the prescribed positive
support. The cyclic solution tends uniformly to $h_i=1/P_j$. Choosing a
minimum or maximum active $P_j$ approaches the corresponding endpoint of
(JP.6) simultaneously at every phase.

This is a sharpness witness for the declared normalized-recurrence relaxation.
It is not a Q5 permutation, an ordinary integer orbit, or a survivor of all
repository constraints. It proves sharpness of these uniform pointwise endpoint bounds in the declared relaxation. It does not rule out stronger joint relations among phases from the retained data; (JP.10) already gives one. Nor does it prove that additional information is absent from actual Collatz words.

## 7. Strongest-prior comparison and disposition

| Item | Closest inspected source and scope | Disposition here |
|---|---|---|
| Native factor residue and distinct-state packing | SRNP common cylinder context; frozen RT §3 | Imported. No new integer admission law. |
| Localized factor contamination | RWZ-R31b and multi-band discussion | Imported mechanism. Exact affected starts and absolute labels must remain on this word. |
| Absolute mechanical factor fibers and a cardinal sharpness boundary | RWZ-R32a–c | Stronger phase information than a factor-count total on its own rational-mechanical domain. It cannot be exported to full Q5 without a proved identification. |
| Distinct integer assignments to eligible sets | AOP-R16; AOP-R45.2 | The Hall step is absorbed. Those sources retain their own odd-state/skeleton hypotheses; the simple clean binary-factor version is proved directly above. |
| Exact weighted profile | Lagarias 1990, Theorem 2.1, (2.1)–(2.2); Halbeisen–Hungerbühler 1997, §2, (3)–(4), Lemma 2 | Equivalent affine fixed-point presentation. |
| One-sided rearrangement order | Halbeisen–Hungerbühler 1997, §3 Lemma 4; broader affine ordering in Kubo–Makino–Sakamoto 2024, Theorem 1 | Already known. The one-sided Q5 example is a scoped application. |
| Band reset and local envelope | Frozen RT.8–RT.10 plus endpoint balance, with the derivations above | Useful composition/placement refinement; external novelty not established. |

Repository pins actually read:

* `docs/research/integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md`, RWZ-R31/R32, blob `697a98dcd882bb78991d0fd5e1029f5b414854f8`.
* `docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md`, AOP-R16/R45, blob `3376cf34eddca6cef70a22285b5576c2111df4b4`.
* `docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md`, common native-cylinder context, blob `94c51247dee8be2cc1463d585cac57c8612497fb`.
* `docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/connected-compensation-analysis.md`, §§2–4 and (C24.5), blob `759a6568d21449316390bd720b64336b7fd0921c`.
* Frozen QUARTZ3/01 [profile transport](../2026-11-13-sr03-QUARTZ3-01-files/profile-transport.md), [exact certificates](../2026-11-13-sr03-QUARTZ3-01-files/transport-boundary.md), and [Q5 discrepancy](../2026-11-13-sr03-QUARTZ3-01-files/q5-discrepancy-repair.md).

External comparison sources inspected 2026-11-13/14 UTC, with no theorem
import needed beyond the elementary arguments reproduced here:

1. Lorenz Halbeisen and Norbert Hungerbühler, “Optimal bounds for the length
   of rational Collatz cycles,” *Acta Arithmetica* **78**(3) (1997), 227–239.
   DOI [10.4064/aa-78-3-227-239](https://doi.org/10.4064/aa-78-3-227-239).
   [Published author-hosted full text](https://math.ch/norbert.hungerbuehler/publications/Optimal_bounds_for_the_length_of_rational_Collatz_cycles.pdf),
   printed pp. 228–230: (3)–(4), Lemma 2, and Lemma 4. The weighted
   numerator and fixed-point representation are prior, and prefix dominance
   decreases the fixed-signature numerator. No verified-basin or cycle-length
   bound from this paper is imported.
2. Jeffrey C. Lagarias, “The set of rational cycles for the $3x+1$ problem,”
   *Acta Arithmetica* **56**(1) (1990), 33–53. DOI
   [10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53).
   Theorem 2.1 and (2.1)–(2.2), printed pp. 36–37. The primary-source search
   excerpt was inspected; full PDF retrieval returned HTTP 403. The stronger
   full-text verification used above is Halbeisen–Hungerbühler's explicit
   reproduction of the affine formula. This retrieval limit is not suppressed.
3. Susumu Kubo, Kazuhisa Makino, and Souta Sakamoto, “Composition Orderings
   for Linear Functions and Matrix Multiplication Orderings,” *ISAAC 2024*,
   LIPIcs **322**, article 44, pp. 44:1–44:14. DOI
   [10.4230/LIPIcs.ISAAC.2024.44](https://doi.org/10.4230/LIPIcs.ISAAC.2024.44).
   [Publisher full text](https://drops.dagstuhl.de/storage/00lipics/lipics-vol322-isaac2024/LIPIcs.ISAAC.2024.44/LIPIcs.ISAAC.2024.44.pdf),
   §1, Theorem 1, printed p. 44:3. Comparison-only general affine-ordering
   precedent; the Collatz-specific monotonicity above has a closer 1997 source.

**Current classification.** The local envelope and reset identities are
proved analytic candidates with independent review pending. Their combination
with factor packing is a lawful refinement of the scalar certificate.
The one-sided example is absorbed by a known monotonicity mechanism; full
exact-weight reconstruction is absorbed by the classical affine formula.
No integer survivor has been constructed, and no strict fixed-word separation
from the strongest combined priors has been established. The next meaningful
question is whether a mixed-sign or nonmonotone band construction pays all
same-word data and makes this local certificate fire while the declared
strongest comparison actually fails, rather than merely exceeding a coarse
seam-count threshold.

## 8. Further consequence — the aggregate weight controls mixed signs

For this calculation use the declared cut into individual reference bits.
At an odd reference source $x$, its coefficient in (JP.4) is

```math
c(x)=\frac1{3x+1},\qquad \theta(x)=\frac{3x}{3x+1};
```

at an even source $c=0$. Let $S$ be the sum of $c(x)$ over ALL original
odd sources. Let $S_F,S_R$ be the sums over the odd labels moved by forward
and reverse swaps, respectively, and let $R$ be the number of reverse swaps.
The active $P$ values just identified give the exact aggregate

```math
T_+=S-\tfrac12S_F+S_R.
\tag{JP.20}
```

All these sums use the same fixed reference values at the selected physical
labels. They are not independent supplies. Expanding $1-a$ as
$\sum_i c_i\prod_{t>i}\theta_t$, with every suffix product at least $a$,
gives $aS\le1-a$. Since every reference value is at least $\xi$,
$S_R<R/(3\xi)$ when $R>0$, with the evident weak version when $R=0$.
The moment envelope therefore bounds every unchanged source by

```math
Y_j\le H\frac{T_+}{1-a}
\le H\left(\frac1a+\frac{R}{3\xi(1-a)}\right)
<(1+\eta)^2\left(6\xi+\frac{2R}{\eta}\right).
\tag{JP.21}
```

Here $a=(1+\eta)^{-1}$ and $H<6(1+\eta)\xi$ are the primary Q5
same-profile estimates, not a hypothetical peak cap. The source also gives
$\eta>733/640000$ and $\xi<480243$. Hence
$\eta^{-1}<1000$, $\xi<481000$, and
$(1+\eta)^2<(101/100)^2<21/20$. For $R\le452$ this proves, by exact
integer inequalities,

```math
Y_j<\frac{21}{20}
       \left(6\cdot481000+2\cdot452\cdot1000\right)
=3979500<4194304=2^{22}.
\tag{JP.22}
```

Thus every separated swap arrangement with TOTAL $m\le452$, of either or
both orientations, has all clean length-$22$ sources below $2^{22}$, while
$48+23m\le10444<10456$. It cannot have an ordinary integer fixed point.
This absorbs the weaker mixed-sign table ranges as selected guarantees.
The sharper weighted condition (JP.20), including its negative forward term,
is retained for a supplied arrangement; no optimization over missing Q5 sites
or unproved minimal-seam count is being inferred.

The mixed-sign conclusion does not need a common sign for the band offset
changes. Its input is the same positive affine correction already encoded by
the transport weights. It is a useful quantitative application of that
resource, not an independent charge or a claimed strict separation from the
strongest fixed-word priors.


## 9. Conditional bounded-local-code consequence

This is a short consequence of the same composition law, not a separate
claim of first controlling many bands. Consider the reviewed mechanical
reference family from frozen
[the frozen mechanical seam law](../2026-11-13-sr03-QUARTZ3-01-files/mechanical-seam-law.md):

```math
0<u<n,\quad\gcd(n,u)=1,\quad
0<n-u\log_2 3<1.
```

It has $p_V(k)=k+1$ for $1\le k<n$, a uniform bound $C\le C_0$, and
$H\le A(n+1)^d$ with constants fixed across the family. These follow from
its proved balanced-factor estimates and the adopted SRRP.LG license, with
one fixed $\sigma>0$, $\nu=4.1163051+\sigma$, and one unevaluated
$c_{\mathrm W}>0$. No coefficient-one separation estimate or effective
moderate-row onset is substituted.

Suppose a resulting word $W$ has BOTH following properties, uniformly in
the family:

1. A fixed binary local rule of memory $r_-$ and anticipation $r_+$ gives
   $W_j=F(V_{j-r_-},\ldots,V_{j+r_+})$, with fixed
   $r=r_-+r_+$. The code acts at every physical phase with the same rule.
2. This same word, with its actual occurrence labels, is realized by internal
   permutations of disjoint physical bands of length at most a fixed $L$,
   with untouched separators. In particular it preserves $(n,u)$.

A length-$k$ output factor is determined by one input factor of length
$k+r$. Therefore

```math
p_W(k)\le p_V(k+r)=k+r+1\qquad(k+r<n).
\tag{JP.23}
```

Independently, each band has at most $L+1$ seam factors, each in
$[C_0^{-1},C_0]$. Reset then gives a uniform global bound, for example
$K\le K_0:=C_0^{2(L+1)}$, independent of band count. The deliberately
loose constant suffices. Hence $\max Y\le K_0A(n+1)^d$.
Choose

```math
k_n=\max\left\{1,
\left\lceil\log_2(K_0A(n+1)^d)\right\rceil\right\}=O(\log n).
\tag{JP.24}
```

For sufficiently large rows, $k_n+r<n$ and $k_n+r+1<n$. An ordinary
integer fixed point would require $p_W(k_n)=n$ by native distinctness and
the lawful height cap, contradicting (JP.23). Thus no such coded
rearrangement is integral for all sufficiently large coprime rows in this
declared family.

The two hypotheses are separate: arbitrary selection of bounded disjoint
edit bands can encode additional information and need not be a fixed local
code. Conversely a local code need not preserve the signature or admit the
specified band permutation. Both must be proved for an application. The
conclusion has no evaluated onset because its imported separation constant
has none here. It is a complexity-plus-shape consequence of prior inputs and
the reset law, not a new universal many-band obstruction.

## 10. Additional repository comparison

AOP-R39 explicitly concerns stability of independent cylinder assignments and does not transport an actual recurrence or root. RWZ-R32/R33 already provide absolute mechanical fibers and their phase-cover consequences, including separated edit bands on their stated row. Thus no first many-band factor theorem is claimed here. The retained addition is the lawful phase-specific numerical envelope and its exact reset composition. The general local-code implication above is a derived consequence, with external priority unresolved.

## 11. Same-word scalar nonfiring control

The separate [Q5 local-rewrite proof](q5-local-rewrites.md), §8, now supplies an actual declared labeling on which the scalar $HK/c_k$ certificate fails at every height-admissible depth. It is the all-$010$ rewrite, with $K=2$, $c_k=n$ for $k\ge16$, and a fixed local output rule giving $p_W(23)\le56$. Its stronger factor-language rejection is distinct from the coarse guarantee table in §5. No failure of the strongest combined prior is claimed; the example identifies information discarded by one specific scalar projection.

## 12. An explicit mechanical family with linearly many genuine edits

The alternative helper's all-$010$ rule has a fully discharged instance on
these changing mechanical rows. This is a derived corollary of the preceding
mechanisms, not an additional independent theorem or novelty claim.
Restrict to $n\ge31$ and put

```math
\lambda=\log_2 3,\qquad
\delta=n-u\lambda\in(0,1),\qquad
\alpha=u/n,\qquad
\eta=2^\delta-1\in(0,1).
```

The row class is unbounded independently of integer-cycle existence: take any sufficiently large prime $u$ and $n=\lceil u\lambda\rceil$. Irrationality of $\lambda$ gives $0<\delta<1$, while $u<n<2u$ gives $\gcd(n,u)=1$.

The elementary bounds $3/2<\lambda<8/5$ imply

```math
\frac35<\frac58\left(1-\frac1n\right)
<\alpha<\frac23.
\tag{JP.25}
```

Every cyclic mechanical factor has count discrepancy strictly less than one.
Thus $00$ is forbidden because $2\alpha>1$; $111$ is forbidden because
$3\alpha<2$; and $01010$ is forbidden because $5\alpha>3$. The one-runs
therefore have length one or two, and every cyclic occurrence of $010$
marks a length-one one-run. If there are $m$ such runs and $b$ length-two
one-runs, then $m+b=n-u$ and $m+2b=u$, so

```math
\boxed{m=2n-3u
=\left(2-\frac3\lambda\right)n+\frac{3\delta}{\lambda}
=\Theta(n)>0.}
\tag{JP.26}
```

Two $010$ occurrences cannot have start separation $1$ by their bits,
$2$ because that would form $01010$, $3$ because it would form $00$,
or $4$ because the missing middle bit is forced by exclusion of $00$ and
would again form $01010$. Thus consecutive starts, including across the
cyclic cut, are separated by at least five positions.

Replace every $010$ by $100$, swapping its first two labeled bits and
leaving its last zero fixed. These are separated internal band permutations.
Equivalently, if $A_j$ indicates a reference $010$ starting at $j$, then

```math
W_j=V_j+A_j-A_{j-1}.
\tag{JP.27}
```

This binary rule preserves the weight and depends only on reference bits
$j-1,\ldots,j+2$. Hence

```math
p_W(k)\le p_V(k+3)=k+4\qquad(k+3<n).
\tag{JP.28}
```

The frozen mechanical proof's (MS.9) supplies the lower bound
$X_j>u/(6\eta)$ at EVERY cyclic source, by expanding positive suffix
contributions. In particular the conservative consequence

```math
X_j>\frac{u}{9\eta}>\frac n{15}>2
\tag{JP.29}
```

holds for all phases here. No canonical-root/minimum identification is used.
Thus every forward-swap seam excursion has range $[1,2]$. Since $m>0$,
reset gives $K=2$ exactly and $\max Y\le2H$.

Every selected cell has an unchanged preceding $1$ because $00$ is absent;
locally the change is $1010\to1100$. The separation of selected cells
ensures that their changed edges do not overlap. Consequently

```math
N_{00}(W)-N_{00}(V)=m,
\qquad N_{11}(W)-N_{11}(V)=m.
\tag{JP.30}
```

For ANY occurrence labeling producing this binary word, at least $m$ new
edges of each type are required. Therefore its minimum broken-adjacency
count obeys $s_{\min}\ge2m$. The specified labeling has exactly $3m$
broken adjacencies. Any history of $t$ arbitrary interval exchanges satisfies
$4t\ge s_{\min}$, so

```math
2m\le s_{\min}\le3m,
\qquad t\ge\lceil m/2\rceil.
\tag{JP.31}
```

These are genuine changes of the binary word, not excess seams created by
relabeling equal bits. Their number grows linearly while the height multiplier
stays $2$ and the factor complexity stays at most $k+4$.

Finally use the same fixed polynomial reference-height license in §9 and
choose $k=\max\{1,\lceil\log_2(2A(n+1)^d)\rceil\}$.
For all sufficiently large rows, $k+3<n$ and $k+4<n$; integrality would
require $n$ distinct length-$k$ factors below the lawful height scale, contrary
to (JP.28). Thus this explicit changing-row family has no ordinary integer
fixed point eventually. The threshold $n\ge31$ only licenses the elementary
pattern and source guards; it is NOT the unevaluated onset of the final
integer-exclusion statement. No new arithmetic resource or unrestricted
large-repair exclusion is inferred.
