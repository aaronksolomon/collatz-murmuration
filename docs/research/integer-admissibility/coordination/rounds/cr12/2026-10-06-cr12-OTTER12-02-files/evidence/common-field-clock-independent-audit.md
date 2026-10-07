# OTTER12/02 noncoauthor audit — common-field clock interior and ancestor-tail transfer

Disposition: **accept CR1--CR4 at their retained fixed-FR premises, with the
CR3 wording repairs now present in the saved source.** This is an independent
analytic review by the structure_explorer helper, not a coauthored extension.
No identity claim, remote write, research experiment, or numerical scan.

Reviewed source:
`otter12-02-common-field-clock-review.md`, local Git blob
`1c2080dfb143b13d1448d43710c3fe43da17fb49` after the repairs and the
subsequent CR5 seam-scope clarification. The clarification correctly limits
this packet's seam removal to its at-most-39-edge past transport; it does not
automatically remove seams from ELM's longer future-renewal path.
Also read the base
`otter12-02-common-field-transfer.md` and the relevant domain in
`otter12-difference-support-weighted-address-review.md`.
Directly checked MAPLE02/10's clock definitions and CI.3 in
`otter12-02-peer-maple10.md`, blob
`00bb31b924b93cd583c2e61e8b2c594e10b56afb` at main
`bfcaea2e92d084d30ef2d77bb48b1bb66ce76883`.

This receipt does not re-certify all imported OAK/FIR/CEDAR/FR01 population
premises, or independently review the source note's entire OAK18/ELM18
comparison. The positive audit below is conditional on the one original
actual OAK packet, its stated mass and address bounds, and the fixed-FR
canonical-height facts.

## AC1. One original packet and the exact trimming loss

Retain
~~~math
L=39,\quad 0\le h\le9,\quad1\le r\le42,\quad
W_P>W/16000>375000,
~~~
with every phase of P at the same canonical height h and the same exact
following exponent-one run length r. Let D be its ordered unequal
incoming-L-address pair set. The imported address bound is
~~~math
Q=\sum_{(s,t)\in D}w_sw_t>(1-2^{-12})W_P^2.
~~~
No address independence is needed.

Use the **inclusive** tail clock
~~~math
T_t=\sum_{j=t}^{u-1}w_j,\qquad
P_t=\sum_{j=0}^{t-1}w_j,\qquad P_t+T_t=W.
~~~
All original canonical weights lie in (0,1), including $w_0=1/\Lambda$.
The trimmed set is
~~~math
P^\circ=P\cap\{t\ge41,\ T_t\ge40\}.
~~~

There are 41 possible early phases $t<41$, whose combined weight is
strictly below 41. The condition $T_t<40$ defines a terminal suffix. If
its first index is v, its entire weight is $T_v<40$; if it is empty,
its weight is zero. Hence
~~~math
b=W(P\setminus P^\circ)<81.
~~~
An exclusive tail clock would not justify the same constant without an
additional endpoint allowance. The saved source uses the correct inclusive
definition.

Deleting all ordered pairs touching a removed endpoint costs at most
~~~math
W_P^2-(W_P-b)^2=2bW_P-b^2<162W_P.
~~~
It is valid to apply this bound to the unequal-address subset even though
some of the deleted Cartesian-square pairs are not in D. Thus
~~~math
Q^\circ>
\left(1-2^{-12}-162/W_P\right)W_P^2
>\frac{999}{1000}W_P^2.
~~~
The final strict comparison needs only
$2^{-12}<1/4000$ and $162/375000<1/2000$.
The denominator is the **original** $W_P^2$, not the trimmed packet's
squared weight. The proof does not assume that the original atom fraction
bound remains unchanged after renormalizing the trimmed packet.

## AC2. All relevant paths avoid the canonical seam

For an unequal incoming-39-address pair, the first differing backward
exponent is at distance $k=p+1\le39$, where $0\le p\le38$.
For each retained endpoint t,
~~~math
t-k\ge41-39=2.
~~~
Thus its forcing source is nonroot and its entire actual path to the
endpoint lies within the original chronological period. Its tail clock
is at least $T_t\ge40$.

Since every canonical weight is below one,
~~~math
40\le T_t<u-t,
~~~
and therefore $u-t\ge41$. A segment of at most 39 edges from the forcing
source or its immediate successor ends strictly before u. In the latest
possible case the successor is t and the segment ends at $t+39\le u-2$.
This verifies the source note's optional comparison-path seam guard as well.

The actual post-event path consists of p common exponents with sum E.
No seam factor remains:
~~~math
w_sw_t=w_iw_j\left(2^E/3^p\right)^2.
~~~
The original ordered-image fiber bound remains
~~~math
M_{39}(r)=\left\lceil39/(r+1)\right\rceil\le20.
~~~
For a fixed image, possible endpoint displacements lie in 39 consecutive
integers and distinct exact-r reset starts are separated by at least r+1.
No factor-two quotient into unordered pairs is taken.

## AC3. Conditional finite-prefix corridor absorption

At an actual nonroot source i, MAPLE's exact margins are
~~~math
3w_i(X_i-A_ix)=P_i,\qquad
3w_i(\Lambda A_ix-X_i)=T_i.
~~~
They use the original closed witness, including its original root x and
closure clock W. They are not assumed for a replacement orbit.

For a comparison word starting at the actual $X_i$, define
~~~math
\widehat A_{i+j}=A_i3^j2^{-E_j},\qquad
\widehat w_{i+j}=(\Lambda\widehat A_{i+j})^{-1},
~~~
and propagate its affine state $Y_j$. Multiplying each edge by its
comparison weight gives
~~~math
\widehat w_{i+j+1}Y_{j+1}
=\widehat w_{i+j}Y_j+\widehat w_{i+j}/3.
~~~
Therefore, for
$S_j=\sum_{v=0}^{j-1}\widehat w_{i+v}$,
~~~math
3\widehat w_{i+j}(Y_j-\widehat A_{i+j}x)=P_i+S_j,
~~~
~~~math
3\widehat w_{i+j}(\Lambda\widehat A_{i+j}x-Y_j)=T_i-S_j.
~~~
These are exactly CR7.

Conditional on the stated comparison-weight cap
$\widehat w_{i+v}<1$, every positive prefix of length $j\le39$ has
$0<S_j<j\le39<T_i$. Also $P_i>0$. Hence all the displayed comparison
prefix endpoints lie strictly inside their respective root corridors.
The original actual word satisfies the cap. A comparison word satisfying
the displayed mechanical-phase/nonnegative-height condition does too,
because its nonseam representative has
~~~math
\log_2\widehat w_t
=-\widehat L_t-q_t/u-(1-t/u)\log_2\Lambda<0.
~~~

The conclusion is conditional compatibility with these corridors. It does
not supply integral representatives, endpoint closure, a legal global field,
or a jointly realized set of replacement words.

One wording restriction was necessary and is now saved. The assumed final
weight cap itself implies
~~~math
2^{E_\ell}<3^\ell\Lambda A_i.
~~~
Thus the total exponent is bounded for each fixed actual source. The correct
statement is that **no additional exponent bound is needed beyond that cap**,
and the corridors add no further rejection among cap-satisfying comparison
words. There is no deduction that words of arbitrarily large gain exist.

## AC4. The endpoint-tagged ancestor tail uses one row budget

For integer D>1, let A_D be the retained endpoints t having at least one
ancestor $t-j$, $1\le j\le38$, at height at least $h+D-1$.
The exact height identity is
~~~math
L_{t-j}-h
=\sum_{v=t-j}^{t-1}(e_v-1)-\sum_{v=t-j}^{t-1}a_v,
\qquad a_v\in\{0,1\}.
~~~
Since each $g_v=e_v-1\ge0$, existence of such an ancestor implies
~~~math
\sum_{v=t-38}^{t-1}g_v\ge D-1.
~~~
Enlarging the shorter ancestor interval to all 38 incoming edges is valid
precisely because the gap summands are nonnegative. The statement requires
some ancestor within 38 steps, not necessarily the one exactly 38 steps
earlier.

For a fixed edge v, windows containing it have endpoints among
$v+1,\ldots,v+38$. Exact-r reset spacing gives overlap at most
~~~math
M_{38}(r)=\left\lceil38/(r+1)\right\rceil.
~~~
The same argument works on a cyclic interval; the original period is much
larger than 38. In the trimmed packet all displayed incoming intervals are
also ordinary nonwrapping intervals.

Summing the window inequalities and using the one original row sum
$\sum_vg_v=z$ yields
~~~math
|A_D|(D-1)\le M_{38}(r)z.
~~~
Every endpoint retains height h and weight $w_t<2^{-h}$, so
~~~math
W(A_D)\le
\frac{2^{-h}M_{38}(r)z}{D-1}.
~~~
CR9 is accepted, with D>1 essential for its denominator. It bounds original
endpoint weight tagged by a large ancestor. It is not a native ancestor
weight estimate, and it does not charge an independent row sum per pair.

## AC5. Ordered high-gain pairs and the resulting native transfer

The already reviewed common-affine relation for the p shared past edges is
~~~math
X_s=g^{-1}X_i+\beta,\qquad
X_t=g^{-1}X_j+\beta,\qquad
g=2^E/3^p,\quad0\le\beta\le(3/2)^p-1<x/2.
~~~
For $g>2^D$, both ancestors have height at least $h+D-1$.
The case p=0 has g=1 and cannot enter this tail. Thus p is in 1,...,38,
and **both** original endpoints belong to A_D:
~~~math
\mathcal D^\circ_{>2^D}\subseteq A_D\times A_D.
~~~
The weight of the Cartesian square is exactly $W(A_D)^2$, without any
independence assumption. Consequently
~~~math
Q^\circ_{>2^D}\le
\left[\frac{2^{-h}M_{38}(r)z}{D-1}\right]^2.
~~~

Subtracting this from the strict lower bound in AC1 bounds the low-gain pair
mass from below. Each distinct ordered post-event has at most $M_{39}(r)$
preimages, each with gain squared at most $4^D$. Hence, whenever its
numerator is positive,
~~~math
\sum_{F^+(\mathcal D^\circ_{\le2^D})}w_iw_j
>
\frac{
(999/1000)W_P^2-
[2^{-h}M_{38}(r)z/(D-1)]^2
}{
M_{39}(r)4^D
}.
~~~
This is exactly CR11. It is a valid finite ordinary-weight transfer on the
one original field. The exponential $4^D$ loss is retained, and this
receipt makes no claim that the bound has a useful numerical magnitude.

## Disposition and limits

- CR1--CR6: accepted with the original fixed-FR packet and clock premises.
- CR7: accepted conditionally on every required comparison weight being
  below one; the saved wording now states the correct implication.
- CR8--CR11: accepted for integer D>1, with the 38/39 indexing, ordered-image
  convention, and endpoint-tagged weight convention as written.
- No extension to a globally realized replacement word or a generic CR12
  row is accepted or asserted.
- No new capacity contradiction, positive high-gain realization, or
  re-certification of the full imported packet-selection chain is implied.

The source now states the necessary guards. This independent receipt is
complete and ready for root integration.
