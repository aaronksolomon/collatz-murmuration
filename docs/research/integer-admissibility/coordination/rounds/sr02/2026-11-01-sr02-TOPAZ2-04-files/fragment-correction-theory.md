# Native fragment correction capacity on the same cycle

Author: TOPAZ2 internal task `capacity_theory`, 2026-11-01.
Status: analytic candidate; noncoauthor review required. No research code,
trajectory execution, or numerical calibration was performed by this author.

## 1. Scope and relation to the earlier fragment theorem

Let one positive integer shortcut cycle have least period
\(N=10456\), \(u=6597\) odd sources, and actual global minimum \(m>2\).
Its inherited correction demand is

\[
E=N\log2-u\log3
=\sum_{j:X_j\text{ odd}}\log\left(1+\frac1{3X_j}\right)>0.
\tag{FC1}
\]

Fix ANY circular representation of its actual parity word by nonempty
fragments of \(A^\infty\), \(A=1110\), or \(B^\infty\), \(B=10\),
at arbitrary phases. The representation need not minimize fragment count,
and no upper bound on its count is assumed. Every binary word has such a
representation by one-bit fragments, so the statement below is a necessary
condition on every target, not an assumption that its word has few pieces.
It remains a restriction expressed through a chosen A/B representation;
it does not show that a target has a small number of short fragments.

The original joint forward/backward length gates and the at-least-31-circular-
fragment theorem are [TOPAZ2/02 Entries 6–7](../2026-10-31-sr02-TOPAZ2-02-work.md),
inspected at blob `a7b5e43f4b8027b44cd950b8b861cb1de642f6a9`.
That seven-exchange exclusion is unchanged. The present question concerns
how much of (FC1) long native fragments can actually supply at their
own numerical endpoints. It does not seek another exchange cutoff.

## 2. Exact phase potentials, with no remainder penalty

Write \(f_0(x)=x/2\) and \(f_1(x)=(3x+1)/2\). At successive phases
of A, assign positive shifts

\[
c_A=(19,23,29,38)/11.
\tag{FC2}
\]

Their corresponding outgoing bits are \(1,1,1,0\). They obey

\[
f_b(x)+c_{\rm next}=\frac{3^b}{2}(x+c_{\rm now}).
\tag{FC3}
\]

For example the three odd transitions send the shift numerators
\(19\to23\to29\to38\), and the even transition sends \(38\to19\).
At B's two phases assign shifts \(-1,-2\), with outgoing bits \(1,0\).
They satisfy the same equation (FC3).

For any native fragment of length \(h\), with actual endpoints
\(x\to y\), endpoint shifts \(s_{\rm in},s_{\rm out}\), and \(v\)
odd sources, multiplication of (FC3) gives

\[
\frac{y+s_{\rm out}}{x+s_{\rm in}}=\frac{3^v}{2^h}.
\]

Consequently the fragment's ACTUAL correction is exactly

\[
C=\sum_{\text{odd sources in the fragment}}
\log\left(1+\frac1{3X_j}\right)
=\log\left(1+\frac{s_{\rm in}}x\right)
-\log\left(1+\frac{s_{\rm out}}y\right).
\tag{FC4}
\]

This holds for incomplete periods as well as complete ones. In particular
there is no extra correction term for one, two, or three leftover bits.
Every endpoint belongs to the same actual cycle and is at least m.

For A, both shifts are positive, so

\[
0\le C<\log\left(1+\frac{c_{\rm in}}x\right)
\le H_A(m):=\log\left(1+\frac{38}{11m}\right).
\tag{FC5A}
\]

For B, put \(s_{\rm in}=-d_{\rm in}\),
\(s_{\rm out}=-d_{\rm out}\), where each d is 1 or 2. Since m>2,

\[
0\le C< -\log\left(1-\frac{d_{\rm out}}y\right)
\le H_B(m):=\log\frac m{m-2}.
\tag{FC5B}
\]

The strict signs are valid even for an all-even fragment, whose actual
correction is zero: the omitted A endpoint potential is positive and the
omitted B entrance potential is negative. All displayed upper capacities
are strictly positive.

These exact potentials are a factorization of the inherited product.
They cannot be added to (FC1) as another cost. For circular boundary states
\(x_i\), (FC4) sums to the explicit seam identity

\[
E=\sum_i\log\frac{x_i+s_i^{\rm in}}
 {x_i+s_{i-1}^{\rm out}}.
\tag{FC6}
\]

Thus numerical joins have not disappeared. Any negative seam contributions
must remain if (FC6) is used exactly. The inequalities below deliberately
relax some of that information; no second copy of E is charged.

## 3. Native length gates at those same endpoints

### 3.1 Forward A gate

Let an A fragment have length \(h=4r+t\), \(0\le t\le3\), and start
phase \(\rho=11c_{\rm in}\in\{19,23,29,38\}\). Its first 4r bits
are r repetitions of the corresponding rotated period. With \(z\) their
actual endpoint, the conjugacy gives

\[
16^r(11z+\rho)=27^r(11x+\rho).
\]

Because z is an integer and \(\gcd(16,27)=1\),

\[
16^r\mid 11x+\rho>0,
\qquad x\ge\frac{16^r-\rho}{11}.
\tag{FC7A}
\]

For r>=2 the uniform lower bound is positive. Combining it with (FC5A),

\[
C<\min\left\{H_A(m),\ G_A(r)\right\},\qquad
G_A(r):=\log\frac{16^r}{16^r-38}\quad(r\ge2).
\tag{FC8A}
\]

For r=0,1 define \(G_A(r)=+\infty\), retaining (FC5A). The r=1 native
gate itself remains valid; only this uniform positive lower-height
simplification is uninformative there.

### 3.2 Backward B gate

Let a B fragment have length \(h=2r+t\), \(0\le t\le1\). Decompose
it FROM ITS RIGHT. Its final 2r bits repeat the rotated B period whose
phase at the terminal endpoint is \(d=d_{\rm out}\in\{1,2\}\).
Writing z for the beginning of that suffix,

\[
4^r(y-d)=3^r(z-d).
\]

The two endpoints of a complete rotated B period have the same phase d.
Because z is an integer,

\[
3^r\mid y-d>0,
\qquad y\ge3^r+d.
\tag{FC7B}
\]

This argument uses the suffix, not a forward prefix with an incorrectly
transported phase. The possible one-bit prefix has no effect on the gate
at the actual endpoint y. Combining (FC7B) with (FC5B),

\[
C<\min\left\{H_B(m),\ G_B(r)\right\},\qquad
G_B(r):=\log\left(1+\frac2{3^r}\right),\quad r\ge0.
\tag{FC8B}
\]

### 3.3 Joint correction envelope

For the SAME labeled representation, with actual lengths h_i,

\[
\boxed{
E<
\sum_{i:A}\min\{H_A(m),G_A(\lfloor h_i/4\rfloor)\}
+\sum_{i:B}\min\{H_B(m),G_B(\lfloor h_i/2\rfloor)\}.}
\tag{FC9}
\]

Both m and the endpoints behind the native gates belong to the actual
cycle. This is the extra conjunction: a fragment cannot take its
length from one large entrance and its correction from another low one.
Neither least-period repetition nor a bound on every state is assumed;
least period is only part of the target's standing context. No first-hit
branch, low/high minimum alternative, or circular cut is omitted.

## 4. An effective 32-bit short-fragment obligation

Assume \(m>19/4\), as holds under the target's inherited minimum bound.
Direct cross multiplication gives \(H_B(m)<H_A(m)\). Put

\[
\gamma_m=H_A(m),\qquad
\gamma_{32}=G_B(16)=\log\left(1+\frac2{3^{16}}\right).
\tag{FC10}
\]

For an A fragment with h>=32, r>=8, hence

\[
C<G_A(8)\le G_B(16)=\gamma_{32}.
\]

The comparison is equivalent to
\(38\,3^{16}\le2(2^{32}-38)\); it is an exact integer comparison,
not an asymptotic approximation. A B fragment of length at least 32 also
has correction less than \(\gamma_{32}\). A fragment of length less
than 32 has correction less than \(\gamma_m\), irrespective of type.

Let s be the number of fragments with h<32 that contain at least one
odd source, and let ell be the number with h>=32 in the chosen circular
representation. Thus the s short pieces all supply strictly positive
correction. Short pieces with no odd source supply zero and are omitted
from s. The counted pieces' disjoint source slots still give
\(32\ell+s\le N\), since every counted short fragment is nonempty.
Consequently every representation satisfies

\[
\boxed{
E<s\gamma_m+\left\lfloor\frac{10456-s}{32}\right\rfloor\gamma_{32}.}
\tag{FC11}
\]

This statement is valid even if other short fragments have no odd source.
They contribute zero correction and consume additional slots, so ignoring
them preserves both inequalities. The final correction bound is strict
because E>0 ensures at least one piece with positive correction, and its
upper bound is strict. It is valid for every circular
representation, including one whose boundary is not the actual minimum;
all actual endpoint heights are nevertheless at least the SAME m.

The least integer s passing (FC11), once calibrated by rigorous intervals,
is a necessary count of short fragments that contain an odd source at the
chosen minimum height. A strict
comparison is required: equality in the right side does not pass.
No numerical threshold values are asserted in this analytic draft. The
root's separately preregistered bounded calibration will preserve the
precise fixed inputs, arithmetic bounds, and output.

One simpler consequence, without the length distinction, is

\[
E<aH_A(m)+bH_B(m)\le(a+b)H_A(m).
\tag{FC12}
\]

Its count/minimum trade-off alone discards the main new length information
in (FC9)–(FC11); it should not be the principal result.

## 5. Interpretation, adversarial boundary, and next discriminator

Long native A pieces must begin high, and long native B pieces must end
high. Their positive correction cannot remain at its low-height ceiling:
it decreases exponentially in the number of complete periods. Thus a
cycle's fixed demand must be carried by enough short pieces, with their
numerical endpoints and native gates kept on the same cycle. This concerns
the same correction E as the demand, unlike a capacity bound confined to
an unforced E64 height region. It does not by itself force an actual
visit below the E64 cutoff.

The endpoint anchors of these positive-correction pieces are fragment
records, not necessarily distinct
physical states: a B endpoint can be the following A entrance. One may
not turn s directly into s distinct low odd states. A statement about
distinct boundary states would need to handle this overlap and actual
height cutoffs explicitly.

The theorem does not exclude words with sufficiently many short pieces.
The universal one-bit representation illustrates the remaining freedom:
the length gates become trivial, and the short-piece ceiling is far too
large to contradict the row throughout its retained minimum range.
This is a relaxation boundary, not an attained native closed word. Nor
does an independently feasible scalar endpoint tuple supply the omitted
native joins.

There are two distinct next discriminators. First, retain the actual
signed seam sum (FC6), rather than separate maxima, and ask whether the
short correction carriers forced by (FC11) can occupy compatible native
joins at the same heights. Second, intersect (FC9) with the original
forward/backward cumulative length gates on one labeled representation.
Neither should be promoted to an additional copy of the product budget.

The complete contracting-block language reviewed in QUARTZ2/03 is a
different restriction: every interior block there is whole and strictly
contracting. It does not remove arbitrary phased fragment count here.
An arbitrary native path can use many one-bit pieces, and an unbounded
dictionary or a dictionary chosen separately for each target is outside
any fixed-dictionary uniformity inference.

## 6. Source and review boundary

Read for this derivation: SR02 direction03, blob
`5b2bea5da1f5cb8d0cb2406187b5c587a217c6ba`; TOPAZ2/02 Entries6–9 at
the blob in §1; AGATE2/03 §5, blob
`8744f5dbb1a9b6fa677f8b4055e806f5dcf5817d`, for A8's explicit
demand/capacity height mismatch. The phase identity and the native
correction envelope above were derived here. Their relationship to
canonical shifted-potential, local-minimum and mandatory-packet priors
must be distinguished by independent review; no external novelty is
claimed. No canonical adoption or full-row exclusion is asserted.
