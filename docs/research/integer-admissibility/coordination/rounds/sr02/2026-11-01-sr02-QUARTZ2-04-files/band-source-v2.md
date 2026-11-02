# QUARTZ2 / QZALT2 — Native numerical-band capacity and the same-root closing budget, revision 2

Date: 2026-11-01. Internal analytic collaborator under QUARTZ2/04; no SR02
identity or publication is claimed. QUARTZ2 materially coauthored the
dyadic-modulus rounding, rank-weight pricing and refined high-root split;
QZALT2 developed the numerical-band map and rank-localized coupling.
Direction: `sr02-direct-03.md`, fixed
row `(n,u,z)=(10456,6597,3859)`, with all proper/full first-hit and low/high
minimum alternatives retained. **Status: author candidate, independent
review pending.** Revision 1 is preserved unchanged as
`qz04-compensation-draft.md`, SHA-256
`8ff2ac66f102bbeeac96c803be1ece77759045b66ee967ee495b29e9d46ab9a8`.
This revision strengthens its capacity and numerator estimates without
altering the actual band-map proof. No research program, numerical search, native iteration,
import, compilation, or external publication was executed for this note.
All unsubscripted logarithms below are natural logarithms.

## Orientation

The useful new transfer is from an **actual numerical band** to a small
language of native odd-to-odd histories. It is not an assumed word grammar.
On one positive primitive integer cycle, at least 673 of the 6597 odd states
must be at least twice its global minimum, using the previously reviewed
QUARTZ2/02 cap. At a sufficiently high canonical root, unadvanced high
visits can occur at only 32 specified canonical ranks. Removing those ranks
leaves at least 641 advanced high visits, whose distinct remaining ranks
give an additional weight estimate. Consequently the same canonical
numerator pays

\[
\Delta_C>\frac{641}{12}
+\frac{7\cdot641\cdot706}{243\cdot6597},
\]

yielding the
candidate uniform cap

\[
\boxed{m\le c\le927023.}
\tag{B.0}
\]

This is a single-pass consequence of the stated imported cap. The new
bound is not fed back into its capacity premise. Revision 1 retains a
weaker `c<=930179` variant using only canonical SRNP premises, and its
original `c<=930079` estimate; those frozen computations are superseded
where the selected QUARTZ2/02 cap is used here.

The result constrains compensation but does not exclude the row. It pays
the height demand and its numerator cost on the **same cycle**. It does not
assert a new native cycle, supply a missing return connector, or show that
the surviving numerical range is impossible.

## 1. One actual cycle and a forced map inside its lowest dyadic band

Let `x_0,...,x_{u-1}` be the odd states in cyclic temporal order of a positive
integer cycle of least shortcut period `n`. Write

\[
x_{t+1}=\frac{3x_t+1}{2^{e_t}},\qquad
e_t=v_2(3x_t+1)\ge1,
\qquad\sum_te_t=n.
\tag{B.1}
\]

The odd states are distinct. For the nontrivial target, all are prime to
three; SRNP-R1 proves this without a basin or external period import. Let
`m=min_t x_t>1`, and put

\[
I=[m,2m),\qquad
h=\#\{t:x_t\ge2m\},\qquad
a=\frac{m-1}{3},\qquad c_*=m+a=\frac{4m-1}{3}.
\]

Suppose two consecutive odd states `x,x'` both lie in `I`. Their exponent
cannot be at least three, because

\[
x'<\frac{6m+1}{8}<m\qquad(m>1).
\]

Thus `e` is one or two. The actual band endpoints force the domain split:

\[
e=1\Longrightarrow x<c_*,\qquad
e=2\Longrightarrow x\ge c_*.
\]

For the first implication, `x'=(3x+1)/2<2m`; for the second,
`x'=(3x+1)/4>=m`. Therefore every actual transition staying in `I` follows
the same real map

\[
F_m(x)=
\begin{cases}
(3x+1)/2,&m\le x<c_*,\\
(3x+1)/4,&c_*\le x<2m.
\end{cases}
\tag{B.2}
\]

This is a map of `I` into `I`. Its lower source branch maps increasingly
onto `[(3m+1)/2,2m)`, and its upper source branch maps increasingly onto
`[m,(6m+1)/4)`. The image gap has width `1/4`. Both the **domain separation**
and the **image separation** matter; separated images alone would not
establish preservation of circular order.

No assertion is made that every real point of `I` is a native integer
source. The direction used is actual internal transition implies (B.2).

## 2. At most b+1 length-b internal exponent words

Use coordinates `s=x-m` on `[0,m)`. A lift of the circle map (B.2) is

\[
G_m(s)=
\begin{cases}
(m+1+3s)/2,&0\le s<a,\\
(3m+1+3s)/4,&a\le s<m,
\end{cases}
\qquad G_m(s+m)=G_m(s)+m.
\tag{B.3}
\]

The two expressions agree at `a`, with value `m`. At the period seam,
`G_m(m-)=3m/2+1/4`, while `G_m(0)+m=3m/2+1/2`. Thus the extended lift is
strictly increasing and right-continuous, with a positive seam jump. Its
reduction modulo `m` is an injective map preserving circular order.

If `s_j=F_m^j(x)-m`, and `g_j=e_j-1` is the branch label zero or one, then

\[
G_m(s_j)=s_{j+1}+m g_j,
\qquad
G_m^k(s_0)=s_k+m\sum_{j=0}^{k-1}g_j.
\]

Consequently

\[
\sum_{j=0}^{k-1}g_j
=\left\lfloor\frac{G_m^k(s_0)}m\right\rfloor.
\tag{B.4}
\]

For each fixed `k>=1`, strict monotonicity and the degree-one property give

\[
G_m^k(0)\le G_m^k(s)<G_m^k(m)=G_m^k(0)+m
\qquad(0\le s<m).
\]

The floor in (B.4) therefore takes at most two consecutive integer values,
with at most one threshold in the initial coordinate `s`. The vector of
the first `b` cumulative floors changes at at most `b` thresholds. Right
continuity assigns a threshold to its right-hand value, so no isolated
third pattern is introduced. The exponent word is recovered by successive
differences of these cumulative floors. Hence

\[
\boxed{\#\{
\text{length-b exponent words of paths staying in }I
\}\le b+1.}
\tag{B.5}
\]

This proves the language bound for the actual band, including the `+1`
in every native odd transition. It does not substitute a homogeneous
multiplicative rotation for the Collatz map.

## 3. Exact endpoint admission and occupancy of one internal word

Fix an exponent word `(e_0,...,e_{b-1})` occurring with all `b+1` odd states
in `I`, and put `E=sum e_j`. Its shortcut source word consists of one odd
bit followed by `e_j-1` even bits for each transition, together with the
last endpoint's odd bit. This length-`E+1` parity word has exactly one
entrance class modulo

\[
M=2^{E+1}.
\tag{B.6}
\]

The final odd bit is essential: retaining merely integrality of the
endpoint would lose a factor of two. This is the exact native cylinder
equivalence in the SRNP common context / IATI-R8.B, not a separate choice
of the next parity.

Affine composition gives

\[
2^E x_b=3^b x_0+\rho,\qquad \rho>0.
\]

Since `x_0>=m` and `x_b<2m`,

\[
2^E>\frac{3^b}{2},\qquad M>3^b.
\tag{B.7}
\]

Because `M` is a power of two, (B.7) gives the stronger integral lower bound

\[
M\ge M_b:=2^{\lceil\log_2(3^b)\rceil}.
\tag{B.7a}
\]

There is no equality of powers of two and three for `b>=1`, so the displayed
ceiling is unambiguous. One residue class of step `M` has at most
`ceil(m/M)` representatives in the half-open interval `I`, and therefore
at most

\[
K_b(m)=\left\lceil\frac m{M_b}\right\rceil
\]

representatives. They have consecutive progression indices. Since
`3` does not divide `M`, any three consecutive representatives contain a
multiple of three. Thus the number eligible for the cycle is at most

\[
T_b(m)=K_b(m)-\left\lfloor\frac{K_b(m)}3\right\rfloor.
\tag{B.8}
\]

This counts possible ordinary integers in one common interval. It is not
an independently assignable collection of real observations. Least period
ensures that distinct cycle phases cannot reuse a representative.

## 4. Cyclic window counting: a necessary actual height tail

Take `1<=b<u`. There are `u` cyclic starts of windows of `b` odd transitions,
each observing `b+1` odd states. Each of the `h` high states lies in exactly
`b+1` such windows. The union bound, allowing every overlap, shows that at
least `u-(b+1)h` starts have their entire window in `I`.

By (B.5) and (B.8), all these actual starts together number at most
`(b+1)T_b(m)`. Therefore

\[
\boxed{
u\le(b+1)\bigl(h+T_b(m)\bigr),\qquad
h\ge\max\left\{0,
\left\lceil\frac u{b+1}\right\rceil-T_b(m)\right\}.
}
\tag{B.9}
\]

The argument requires neither a full first hit nor a proper one. It covers
both cases on the same primitive cycle. It does not assume another minimum,
a neutral seam, a bounded peak, or a specific periodic word.

For the row, choose `b=7`. Then

\[
2048<3^7=2187<4096,
\quad M_7=4096,
\quad\left\lceil\frac{6597}{8}\right\rceil=825.
\]

The reviewed QUARTZ2/02 cap `m<=c<=933143` gives `K_7<=228`, since

\[
227\cdot4096=929792<933143<933888=228\cdot4096.
\]

Therefore `T_7<=228-76=152` and

\[
\boxed{h\ge825-152=673.}
\tag{B.9a}
\]

For comparison, the same rounded-modulus bound at `b=8` gives
`M_8=8192`, `K_8<=114`, `T_8<=76` and `h>=733-76=657`.
This absorbs the unrounded `b=8` count in revision 1, but not its proof
history. No exhaustive depth optimization is claimed.

These are elementary displayed integer comparisons, not an executed depth
optimization.

## 5. Transfer the high visits to the SAME canonical numerator

Retain the canonical root `c` of SRNP-R2 and its own rotated full word. Let

\[
b_j=\left\lfloor\frac{nj}u\right\rfloor,\quad
p_j\le b_j,\quad d_j=b_j-p_j,\quad
r_j=nj-u b_j\in\{0,\ldots,u-1\},
\]

\[
C=\sum_{j=0}^{u-1}3^{u-1-j}2^{b_j},\qquad
q_j=\frac{2^{b_j}}{3^{j+1}},\qquad
\Delta_C=\frac{C-\rho}{3^u}
=\sum_jq_j(1-2^{-d_j}).
\tag{B.10}
\]

The residues `r_j` form a permutation because `gcd(n,u)=1`. Put
`epsilon=n-u log_2(3)>0`, `Lambda=2^n/3^u`, and `eta=Lambda-1`.

Two exact imported SRNP facts suffice:

\[
\frac CD<960484,\qquad
\left\lceil\frac{3^u-2^u}{D}\right\rceil=605.
\]

The second implies

\[
604<\frac{1-(2/3)^u}{\eta}<\frac1\eta,
\qquad 0<\eta<\frac1{604},\qquad
\Lambda<\frac{605}{604}.
\tag{B.11}
\]

For the actual state at odd slot `j` of this canonical word,

\[
X_j=\frac{3^j}{2^{p_j}}(c+s_j),\qquad
s_j=\sum_{t<j}\frac{2^{p_t}}{3^{t+1}}.
\tag{B.12}
\]

Since `p_t<=b_t`,

\[
0\le s_j<\frac{u\Lambda}{3}<2203,
\quad
q_j=\frac13\,2^{j\epsilon/u-r_j/u}>\frac16.
\tag{B.13}
\]

The bound `u Lambda/3<2203` follows from
`u/3=2199` and `2199*(605/604)<2203`.

Call a slot clean here if `d_j=0`, and advanced otherwise. This use of
clean concerns the **canonical** reference `b_j`; it is not a relabeling
of the first-hit reference `f_j` in QUARTZ2/02. At a clean slot,

\[
X_j=2^{r_j/u-j\epsilon/u}(c+s_j)
<2^{r_j/u}(c+2203).
\tag{B.14}
\]

For every retained branch,

\[
m\ge c-980.
\tag{B.15}
\]

Indeed `c=m` in full and late proper cases; in an early proper case,
`c=y=m+d` and SRNP-R8 gives `d<=980`.

Assume `c>=925000`. If a clean slot is also one of the high visits
`X_j>=2m`, then (B.14)--(B.15) give

\[
u-r_j
<u\log_2\!\left(\frac{c+2203}{c-980}\right)
\le u\log_2\!\left(1+\frac{3183}{924020}\right)<33.
\tag{B.16}
\]

Here is a completely rational certificate for the last estimate. The
integral expansion

\[
\log2=2\int_0^{1/3}\frac{dt}{1-t^2}
>\frac23+\frac2{81}=\frac{56}{81}
\]

and `log(1+x)<x` give `log_2(1+x)<81x/56`. Finally

\[
6597\cdot81\cdot3183=1700858331
<1707588960=33\cdot56\cdot924020.
\]

Define the positive rank `s(j)=u-r_j`. The ranks form a permutation of
`1,...,u`. Formula (B.16) says more than a cardinality bound: **every clean
high visit has rank in `{1,...,32}`**.

Remove all 32 of these exceptional ranks, regardless of whether their
actual slots are clean, advanced, high or low. Among the at least 673 high
visits, at least `k=641` remain. Every remaining high visit is advanced and
has a distinct rank at least 33. It is not necessary to assume that all
32 exceptional ranks were occupied by clean high visits.

For an advanced slot of rank `s`, its contribution to (B.10) satisfies

\[
q_j(1-2^{-d_j})\ge\frac{q_j}{2}
=\frac1{12}\,2^{(s+j\epsilon)/u}
>\frac1{12}+\frac{\log2}{12u}s.
\tag{B.17a}
\]

The strict inequality uses `exp(t)>1+t` for `t>0` and `j epsilon>=0`.
The smallest possible sum of 641 distinct integer ranks at least 33 is

\[
33+34+\cdots+673=\frac{641\cdot706}{2}.
\]

All other slot contributions are nonnegative. Using `log2>56/81`, the
same actual high visits therefore force

\[
\boxed{
\Delta_C>
\frac{641}{12}
+\frac{(\log2)641\cdot706}{24u}
>
\frac{641}{12}
+\frac{7\cdot641\cdot706}{243\cdot6597}.
}
\tag{B.17}
\]

Without localizing the ranks, `k` arbitrary advanced slots would only give
`Delta_C>k/12+7k(k+1)/(243u)`. The improvement here comes from keeping the
location of the 32-rank exception. The linear and rank terms in (B.17) are
one lower bound for the same slot contributions, not independent losses.

This is the binding transfer. It is not the addition of a product identity
to an existing loss. It lower-bounds the one canonical numerator defect
already present in the actual closing equation.

## 6. Exact new cap and its scope

Actual return at the canonical root gives

\[
c=\frac\rho D=\frac CD-\frac{\Delta_C}{\eta}.
\tag{B.18}
\]

For `c>=925000`, (B.11), (B.17) and (B.18) give

\[
c<960484-604\left(
\frac{641}{12}+
\frac{7\cdot641\cdot706}{243\cdot6597}\right).
\tag{B.19}
\]

The exact rational comparison needed for an integer ceiling is

\[
604\left(\frac{641}{12}+
\frac{7\cdot641\cdot706}{243\cdot6597}\right)-33457
=\frac{1099284}{4809213}>0.
\]

Thus `c<960484-33457=927027`. Since `c` is an ordinary integer congruent
to 7 or 11 modulo 12, the largest permitted integer below 927027 is 927023:

\[
\boxed{m\le c\le927023.}
\tag{B.20}
\]

The other case `c<925000` already satisfies this conclusion. No proper
orientation is discarded, and no bound on every other cycle state is
asserted. The new cap leaves all previously live proper/full alternatives
unexcluded. The explicit QUARTZ2/02 scalar point `m=68059,y=68063` is still
below the cap; this observation does not assign it a band itinerary or an
attained advanced-position profile.

The original cap is used only to obtain a conservative capacity. The
new defect is not added to the earlier first-hit defect floor or to the
mechanical-head first-loss amount. Each already prices some of the same
actual positional loss. The calculation retains one common canonical word
and one ordinary integer root throughout.

## 7. Useful connected refinement: the number of band excursions

The language proof also gives a trade-off with actual excursion count.
Suppose `0<h<u`, and let `ell_1,...,ell_q` be the lengths of the maximal
cyclic strings of consecutive odd states in `I`. Thus

\[
\sum_{i=1}^q\ell_i=u-h.
\]

Exactly `max(ell_i-b,0)` windows of `b` transitions lie wholly inside the
ith string. The same cylinder capacity proves

\[
\boxed{
\sum_{i=1}^q(\ell_i-b)_+\le(b+1)T_b(m),\qquad
u-h\le bq+(b+1)T_b(m).
}
\tag{B.21}
\]

This retains the actual temporal clustering of the high visits. It does
not treat 673 high visits as 673 freely permutable observations. Each high
episode starts with an actual odd transition from the lower band, whose
exponent must be one, and ends with an actual return transition of exponent
at least two. In particular `q<=h` and `q<=z`. These are necessary counts
of the same connected path, not additional correction charges.

The case `h=0` is handled directly by (B.9), rather than assigning an
arbitrary linear seam to a whole-band cyclic string. The case `h=u` has no
low string. No claim is made that the permitted episode counts or numerical
band inventories can be realized by a native cycle.

## 8. Strongest-prior comparison and remaining compensation freedom

Sources read directly for this claim:

* `resume04-sources/sr02-direct-03.md`, shared/local operating rules, current
  board and prior map: target and unchanged no-basin scope.
* `resume04-sources/SR01-native-placement-results.md`, common context and
  SRNP-R1/R2/R4/R8: actual minimum/canonical distinction, all first-hit
  branches, native cylinders, coprimality, caps and proper gap width.
* `resume04-sources/2026-10-31-sr02-QUARTZ2-02-work.md`, Entries 2--8:
  connected high-lift controls, factor-capacity mechanism, selected cap,
  and the precisely relaxed scalar witness.
* `resume04-sources/2026-10-31-sr02-AGATE2-03-work.md`, A8: the earlier
  mismatch between useful correction demand and the E64 covered height.
* `resume-sources/actual-orbit-packing-results.md`, AOP-R3/R13/R20/R44--46:
  exact odd-run correction, adjacent native cylinders and the accounting
  rule that successor/product identities are not separate costs.

The generic factor-count plus native-cylinder argument is existing
infrastructure, prominently used in QUARTZ2/02 and IATI. The new candidate
delta is (B.2)--(B.5): every actual orbit segment in a numerical factor-two
band automatically has the stated low-complexity language. Neither a
mechanical word nor a fixed finite dictionary is assumed for the target.
The same actual band visits then transfer to the canonical defect through
the permutation of canonical phases in (B.16) and the localized rank
weight in (B.17). This is what repairs the
domain mismatch for this particular coupling.

The prior-audit collaborator's focused cached-primary search of AOP,
canonical IA, RR, CBR, IATI, SRNP and SRAT found no explicit numerical-band
to rank-rotation statement. That is a scoped repository comparison, not
external novelty certification. Independent proof review of the full note
is still required; the prior search is not that review.

The route still leaves considerable compensation freedom. Visits above
`2m` may occur in many short episodes or in fewer longer excursions,
subject to (B.21). The new cap does not resolve their numerical joining or
the required discrete closing numerator. Higher visits are neither ruled
out nor proved sufficient. At low surviving roots the old scalar point
remains a useful adversary, but it cannot lend this proof an unprovided
native band history.

A useful next discriminator would retain the actual address classes of
the `b+1` band words in their **one common interval**, or a sharper joint
occupation/episode distribution, and compare it against the same canonical
phase loss. This note executes neither an address census nor a depth/root
feedback optimization. The new result is a target-valid necessary trade-off
and cap improvement, not a full-return impossibility theorem.
