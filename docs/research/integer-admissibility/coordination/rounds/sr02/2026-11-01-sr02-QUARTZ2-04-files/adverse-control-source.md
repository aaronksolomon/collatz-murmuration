# QZALT2 — A connected adverse control for the band mechanism

Date: 2026-11-01, America/Los_Angeles. Internal author-side comparison for
QUARTZ2/04; no new SR02 identity or external publication. No research run,
native trajectory execution, depth optimization or cap feedback was used.

**Pinned source:** TOPAZ2/04 Entry 5, Git blob
`4650f9718819bccc2d50366b9ff4ed431d4b39c1`, cached at
`resume04-sources/2026-11-01-sr02-TOPAZ2-04-work.md`, SHA-256
`1af6d8d552eebc8c44e3dd53ec07ce6e93a86bef62059d872e51b92b18beacc7`.
That entry links its complete connected-compensation source at SHA-256
`cc3007f575b4f9ae2dcbaa5522c609d06a89eb41af5a607c6f7ff921c436155f`
and reports noncoauthor acceptance. The cached work entry was read directly;
the linked full source/review were not separately fetched for this note.

Band comparison object: `qz04-band-capacity-v3.md`, SHA-256
`e8168df271a0e781e82177a72c08a55d095d8a7f2721675e4fbfbd4afee40bcd`.

## 1. The same rational profile passes the new numerical consequences

Use the fixed row `(n,u)=(10456,6597)`,
`lambda=log_2(3)`, `eta=2^n/3^u-1`, `D=2^n-3^u`, and
`f_t=floor(t lambda)`. TOPAZ supplies the single word

\[
p_0=0,\qquad p_1=1,\qquad p_t=f_t-1\quad(2\le t<u).
\tag{A.1}
\]

It is a full-first-hit word. Its exact rational fixed root is

\[
\xi=\frac{F}{2D}+\frac{5}{18\eta},
\qquad332049<\xi<480243.
\tag{A.2}
\]

Every proper affine state exceeds `xi`, and the word closes at `xi`.
Thus `xi` is its actual numerical minimum as an affine profile. It is also
the canonical root: every proper coefficient prefix has `j<a_j lambda`,
and hence `uj-na_j<0`, because `lambda<n/u`. All source states are below
`6(1+eta)xi<2^23`.

The odd-labeled source values at slots zero and one are

\[
X_0=\xi,\qquad X_1=\frac{3\xi+1}{2}<2\xi.
\]

For every `t>=2`, its source coefficient is

\[
\frac{3^t}{2^{p_t}}
=2\frac{3^t}{2^{f_t}}>2.
\]

The affine offset is positive, so `X_t>2xi`. Consequently this **one
joined rational profile**, counted by its odd-labeled source slots, has

\[
\boxed{h_{\mathbb Q}=6595.}
\tag{A.3}
\]

It passes the numerical high-tail conclusion `h>=885` and the new root
cap `xi<915479` simultaneously. It also passes the selected canonical
defect lower bound, rather than merely its final cap. Indeed, for the
canonical reference `b_t=floor(nt/u)`, one has `b_t>=f_t`; every slot
`t>=2` is advanced. The canonical weights exceed `1/6`, whence

\[
\Delta_C>\frac{6595}{12}
>\frac{853}{12}+
\frac{7\cdot853\cdot918}{243\cdot6597}.
\tag{A.4}
\]

The last comparison is very loose: its rank term is less than four,
so the right side is below 76, while `6595/12>500`.

Finally, the exact fixed-point equations give the required correction

\[
\sum_{t=0}^{u-1}\log\!\left(1+\frac1{3X_t}\right)
=\log(1+\eta).
\tag{A.5}
\]

Thus high visits can supply the full fixed-row correction on a connected
affine profile at these bounded heights. This is not an attained ordinary
integer cycle. Here “odd-labeled” denotes the prescribed branch, not an
assertion that the rational value has ordinary-integer parity.

The low-band odd-source string has length two; all other odd-labeled
sources are high. In particular its length-five internal-window count
is zero, so the new band-capacity consequence does not reject it. This
does not import native-cylinder hypotheses into a rational object.

## 2. The ordinary-integer attachment fails on that very word

TOPAZ's specific gate is the shifted mechanical core: it has length
10452, hence 10430 length-23 source windows, and at most 24 factor types.
If `xi` were an integer, full affine closure would force all prescribed
branches native. A first parity error would create a dyadic denominator
which subsequent branches cannot cancel, contradicting the integer final
endpoint. Equivalently, apply the exact native cylinder criterion.

The coprime counts force least period 10456 in that event. All source
integers would be distinct and below `2^23`. Two equal length-23 native
factors would force their starting values congruent modulo `2^23`, hence
equal, which is impossible. The 10430 windows cannot fit into 24 types.
Therefore `xi` is nonintegral.

This is the source's existing factor-injectivity obstruction, not a new
row exclusion. The word also belongs to the complete H1 language in
SRNP-R5, since `max(0,f_t-1)<=p_t<=f_t`; that canonical result supplies
another already licensed native exclusion at its full-first-hit scope.

The rational profile consequently demonstrates a precise boundary:
the new tail, defect and root-cap consequences can coexist with exact
affine connectivity and return, while the **same root's ordinary
integrality** still fails. It is not a survivor of the full native premise
set, nor an assertion that every integer-specific refinement must fail.

## 3. Native lifts: all finite-path joins, different height and closure

For the same word, let

\[
R=\frac{3^u}{2^n}=\frac1{1+\eta},\qquad
\sigma_1=\frac{\rho(W)}{3^u}=\eta\xi,\qquad
r=[-3^{-u}\rho(W)]_{2^n}.
\]

TOPAZ's native lifts are the ordinary integers

\[
x_k=r+2^n k,\qquad k\ge1.
\]

Every one realizes all `n` edges of the word natively, and its endpoint is

\[
y_k=R x_k+(1-R)\xi<x_k,
\qquad
y_k-x_k=-(1-R)(x_k-\xi).
\tag{A.6}
\]

Every proper intermediate state exceeds `x_k`. Therefore the minimum of
the **source segment** at times `0,...,n-1` is `x_k`, whereas the minimum
of the **complete finite path** at times `0,...,n` is `y_k`. Its first
numerical descent is time `n`, and its source peak is below
`6(x_k+sigma_1)`. A cyclic minimum or a later all-time minimum is not
asserted.

The same coefficient calculation gives exactly 6595 actual odd **source**
values above `2x_k`; the first two are `x_k` and `(3x_k+1)/2`.
The count also remains 6595 relative to `2y_k`. To check this additional
point without conflating the two minima, the accepted `eta<1/604` implies
`R>7/8`, and `x_k>2`. Hence

\[
2y_k>\frac74x_k>\frac{3x_k+1}{2}>x_k,
\]

while every source at odd slot `t>=2` is above `2x_k>2y_k`.
If the endpoint happens to be odd, it is one additional endpoint value,
not an additional source of the prescribed length-`n` word. No missing
edge from `y_k` to `x_k` is supplied by this observation.

If three-freeness of the whole finite path is desired, restrict to the
infinitely many `k` for which `3` does not divide `x_k`. Two of every three
consecutive lifts qualify because `2^n` is prime to three, and native
forward transitions preserve three-freeness after that choice.

These lifts lie far above the absolute root cap: `x_k>=2^n`, and also
`y_k>7x_k/8`. Their actual correction and its shortfall are

\[
\mathcal C(x_k)=\log(1+\eta\xi/x_k),\qquad
\log(1+\eta)-\mathcal C(x_k)=\log(x_k/y_k)>0.
\tag{A.7}
\]

Their absolute miss grows linearly with the entrance on this fixed row.
No positive uniform closest-return precision or all-time statement is
inferred. The small exactly returning rational root and the large native
lifts are different witnesses. Their favorable properties cannot be
combined into one bounded ordinary-integer return.

## 4. A useful generalization and its exact boundary

The shared-image band lemma extends without a numerical run to any
`J=[a,beta*a)` with `a>1` and `1<beta<=2`. Start from the reviewed map
`F_a` on `[a,2a)`. For a fixed length-`b` word, each iterate is affine and
increasing on its word cell. Intersecting that cell with the requirements
that all `b+1` visited states lie in `J` leaves an interval or the empty
set. There are still at most `b+1` surviving cells, and their images under
the same injective iterate are disjoint inside `J`.

Thus for distinct three-unit native starting states, the number `L_b(J)`
of internal windows satisfies

\[
\boxed{
L_b(J)<\frac{(\beta-1)a}{3^{b+1}}+\frac{4(b+1)}3.
}
\tag{A.8}
\]

When `a=m` is the global minimum, the complement consists only of states
at least `beta*m`, and the same cyclic union bound applies. For a band
with `a>m`, the complement also includes lower states; it must not be
called exclusively a high-state tail. No optimization of `beta`, depth,
or the resulting cap is performed here.

For `beta>2`, height alone no longer forces the same single real branch.
On the nonempty source interval

\[
\frac{4a-1}{3}\le x<\frac{2\beta a-1}{3},
\]

both `(3x+1)/2` and `(3x+1)/4` lie in `[a,beta*a)`.
The actual ordinary integer still has one forced native exponent, but
the band guards no longer determine it. The automatic one-map,
at-most-`b+1`-cell argument therefore does not extend by merely replacing
the number two by a larger band ratio. A different integer-specific
argument could still control those larger bands.

## Disposition

The rational control pays the same-word affine joins, bounded root, full
correction, high-tail count and selected canonical-defect consequence; it
fails the known ordinary-integer gate. The native lifts pay all finite
native edges and the high-tail count; they fail the target absolute height
and exact return. This is the actual remaining attachment identified by
the completed band mechanism, with no assertion of an attained integer
cycle or exhaustion of other methods.
