# QZNUM2 — Independent review of the connected finite-window extension

**Role:** independent noncoauthor reviewer of the extension by QUARTZ2 and
QZALT2. My earlier fork/realignment diagnostic is separate work and is not a
premise of this extension.

**Reviewed object:**
`/workspace/scratch/760141ad51ea/sr02-quartz2/resume-connected-appendix.md`.

**SHA256 of reviewed bytes:**
`656814c0354b132ba114357af65e5daece137001449cc8686bcf0d7cb7c12db8`.

**Method:** direct analytic review, with read-only source inspection and a
document-integrity hash. No numerical research, native trajectory execution,
search, installation, formal proof checker, remote write, or change to the
frozen QUARTZ2/01 package was performed.

## 1. Disposition

**ACCEPT the construction and estimates in sections 1–5 at their written
hypotheses. ACCEPT section 6's arithmetic-address formulation and its stated
scope restrictions. No mathematical repair remains necessary in these
reviewed bytes.**

The result realizes one positive native integer trajectory with the same
prescribed finite past word and future word at two distinct endpoints. Its
middle has its first coefficient contraction and first passage below its
entrance at the final boundary. For fixed windows, its relative peak is
uniformly bounded and its relative final drop tends to zero along the
specified nearcritical sequence.

The family chooses a large new root. It does not establish small absolute
error, exact return, a root under the SRNP cap, or an attained proper-hit
cycle connector. Its exact lower bound

\[
x-y>2ADL,\qquad L=2^h3^k,
\]

is particularly important: the absolute separation diverges with the odd
count even when the relative separation tends to zero.

Two points raised against the initial outline have been correctly resolved
in the reviewed appendix:

1. The whole head, as well as every shorter nonempty prefix, must expand.
   The appendix explicitly imposes this.
2. Q2-H originally used the suffix guard at most \(3/4\). Replacing this
   by a fixed \(\beta<R\) is a changed hypothesis. The appendix now proves
   the needed feasibility directly and does not attribute this generality
   to the unchanged earlier review.

## 2. Generalized first-hit completion — ACCEPT, including zero middle weight

Write

\[
b=A-a-k,\qquad e=N-h-t-b.
\]

The nonnegative count assumptions give \(N\ge h+t\). For \(b>0\), the
linear position bound at the first middle odd index is

\[
N-t-(A-k)+a=N-t-b=h+e\ge h.
\]

Full-head expansion gives \(h<a\lambda\), hence \(f_a\ge h\).
Therefore the first middle odd lies at or after the head. Both sequences
inside the componentwise minimum increase by at least one per index, so
their minimum is strictly increasing. At the last middle index its linear
bound is \(N-t-1\), strictly before every tail position. Thus the proposed
positions define an actual binary word with the specified disjoint head,
tail, length and weight.

Every middle position satisfies \(p_j\le f_j<j\lambda\) for \(j>0\).
At the boundary immediately before that odd input, the cumulative
coefficient is therefore greater than one. Between odd inputs coefficients
decrease only through even steps, so these deadline checks control all
intervening boundaries.

At any boundary at or inside the tail with a nonempty suffix \(S\)
remaining, the accumulated coefficient is exactly

\[
\frac{R}{C(S)}\ge\frac{R}{\beta}>1.
\]

In particular, the coefficient immediately before the whole tail exceeds
one. Any even run between the last middle odd and that boundary decreases
to an expanding value. All head boundaries expand by hypothesis. These
facts cover every proper nonempty prefix. Only the complete word has
coefficient \(R<1\).

If \(b=0\), the intermediate portion consists solely of \(e\) even
steps. It decreases from the expanding full-head coefficient to the
expanding pre-tail coefficient \(R/C(B)\). Hence every intermediate
boundary still expands. No middle-odd deadline argument is needed in this
case.

This proves the general \(\beta<R\) delta independently. It also proves
the deadline statement for every fixed tail odd position. The original
Q2-H formula is reused; no middle connection is inferred until the later
full-word cylinder is imposed.

**Why the full-head hypothesis matters.** With only proper-head expansion,
the outline would be false. For example, \(H=10\), \(B=0\),
\(A=2,N=4,\beta=1/2\) satisfy that weaker wording and the nonnegative
counts, but the head contracts at its full boundary. The final appendix
excludes this case explicitly. This observation is an analytic hypothesis
check, not a numerical experiment.

## 3. Uniform coefficient and affine-numerator bounds — ACCEPT

For every middle index \(j<A\),

\[
N-A+k+j-j\lambda
=(N-A\lambda)+(A-j)(\lambda-1)+k>0.
\]

Consequently its linear position bound is at least \(f_j-t\), and so is
the chosen minimum. Every tail odd position is at least \(N-t\), whereas
\(f_j\le N-1\); the same lower bound holds there.

Immediately after any odd input outside the head,

\[
\frac{3^{j+1}}{2^{p_j+1}}
\le 2^t\frac{3^{j+1}}{2^{f_j+1}}
=2^t\frac32\,2^{\{j\lambda\}}<3\,2^t.
\]

Even inputs only decrease coefficients. Together with the declared
\(K_H\), this proves \(C_s\le K=\max\{K_H,3\,2^t\}\) at every
boundary of the middle word. This is uniform in \(A\) with the windows
fixed; it is not a uniform bound over windows of growing length.

The exact affine expansion is

\[
T_{W_A[0:s]}(x)=C_s(x+\sigma_s),\qquad
\sigma_s=\sum_{j<a_s}\frac{2^{p_j}}{3^{j+1}}.
\]

Since \(p_j\le f_j\), every summand is at most \(1/3\), and every
summand with \(j\ge1\) is strictly smaller. If a prefix contains fewer
than \(A\) odd inputs, the bound is strict simply by its number of terms.
If it contains all \(A\), strictness follows from \(A\ge2\). Hence

\[
0\le\sigma_s<A/3,\qquad
0<\rho(W_A)=3^A\sigma_N<A3^{A-1}.
\]

The strict inequalities used later are justified, not merely weak bounds
promoted to strict ones.

## 4. Native connection, positivity and three-unit admission — ACCEPT

The forward residue modulo \(2^{N+h}\) is the full cylinder for
\(F_A=W_AH\). It therefore realizes every edge of the entire proposed
middle and the explicitly appended head. This is a full finite native
realization, not an extension of a formal word beyond its first parity
disagreement at a previously selected small root.

For either \(c=1\) or \(c=2\), the ternary condition gives

\[
z_B=\frac{2^t x-\rho(B)}{3^k}\in\mathbb Z,
\qquad z_B\equiv c\pmod3.
\]

Its modulus is coprime to the binary modulus, so CRT gives the stated
residue \(r\) and every lift by \(M\). The chosen \(x=r+AM\)
obeys \(AM\le x<(A+1)M\).

The prescribed affine composition along \(B\) sends the integer
\(z_B\) to the integer \(x\). This forces every branch to be native.
Indeed, a first wrong source parity creates a rational value with odd
numerator and denominator two. Subsequent prescribed shortcut branches
preserve oddness of that numerator while increasing its dyadic denominator,
so the final value could not be an integer.

For a nonempty suffix \(S\) of length \(\ell\), weight \(s\), the
initial state of that suffix is

\[
z_S=\frac{2^\ell x-\rho(S)}{3^s},\qquad
z_S-x=\frac{(2^\ell-3^s)x-\rho(S)}{3^s}.
\]

The suffix condition makes \(2^\ell-3^s\) a positive integer. If
\(s=0\), the numerator \(\rho(S)\) is zero. Otherwise the elementary
termwise estimate

\[
\rho(S)\le2^{\ell-1}\sum_{j=0}^{s-1}3^j
=2^{\ell-2}(3^s-1)<3^k2^{t-1}
\]

is more than sufficient. Since \(N\ge h+t\), in particular
\(N+h\ge t\), and

\[
x\ge M=2^{N+h}3^{k+1}>3^k2^{t-1},
\]

every \(z_S\) is strictly above \(x\). The entire past is positive.
Native forward steps preserve being prime to three: even division preserves
a three-unit, and an odd step produces a nonzero residue modulo three.
Thus the earliest past state's extra ternary digit pays this condition for
the entire displayed connected trajectory. The case \(k=0\) is covered
as stated.

## 5. Descent, peak and distinctness — ACCEPT

The numerator estimate and \(x\ge AM\) give

\[
0<\frac{\rho(W_A)}{2^Nx}<\frac{R}{3M}
\le\frac{R}{3\,2^N}<\frac{D}{3\,2^N}
=\frac\delta3,
\]

using \(R<1\le D\). The exact endpoint equation then yields

\[
\frac{x-y}{x}
=\delta-\frac{\rho(W_A)}{2^Nx}
\in(2\delta/3,\delta),\qquad Rx<y<x.
\]

Every noninitial proper middle state is above \(x\), because its
coefficient exceeds one and its affine offset is nonnegative. Therefore
time \(N\) is simultaneously the first coefficient contraction and the
first passage below the original entrance. It is not the first decreasing
individual step.

At every forward boundary,

\[
T^s(x)=C_s(x+\sigma_s)
<K(x+A/3)
\le K\left(1+\frac1{3M}\right)x.
\]

This proves exactly the stated maximum over \(0\le s\le N\).

If two states in this segment repeated before the final lower value, their
deterministic continuation would remain on a loop among values already
encountered, all at least \(x\), contradicting \(y<x\). The endpoint
cannot repeat an earlier state either. The source correctly makes no
distinctness claim for the continuation after \(y\).

## 6. Matching windows, quantized separation and asymptotic scope — ACCEPT

Both endpoints have future \(H\) on the same native trajectory; the
binary-cylinder equivalence gives \(x\equiv y\pmod{2^h}\). Both have
past \(B\), whose affine endpoint congruence gives
\(x\equiv y\pmod{3^k}\). Thus

\[
x-y\in L\mathbb Z_{>0},\qquad L=2^h3^k.
\]

The extra ternary digit chosen for the past at \(x\) need not be the
same digit for the past at \(y\). The justified common-window modulus
is \(L\), not automatically \(3L\); the appendix uses the correct
one.

Since \(M=3\,2^N L\), the strict relative-drop bound gives exactly

\[
x-y>\frac23\frac{D}{2^N}AM=2ADL.
\]

For fixed windows, both middle count inequalities hold for sufficiently
large \(A\). Along the specified nearcritical sequence, \(R\to1\),
so \(R>\beta\) eventually, \(\delta\to0\), and \(M\to\infty\).
The relative drop tends to zero while the relative forward peak stays
below \(K+o(1)\). Meanwhile \(D\ge1\) gives an absolute drop greater
than \(2AL\), tending to infinity.

The optional \(H=1110,B=0\) calculation is correct. Its first three
odd positions are \(0,1,2\), and the remaining positions are \(f_j\).
The head coefficient maximum is \(27/8\); all later odd-input peaks
are below three. All positions belong to H1: only the third odd is one
position earlier than its reference position. The revised text correctly
states that SRNP-R5 already excludes this word as a closed full-first-hit
SR02 integer target. It is only a large-root noncycle control. No new
short-address arithmetic is asserted or independently executed here.

## 7. Absolute-address question and strongest-prior disposition

For the fixed word, \(y<x\) is exactly equivalent to
\(x>X_A=\rho(W_A)/D\). If every prescribed past ancestor must also
exceed \(x\), the exact additional condition is

\[
x>X_B:=\max_{S\ne\varnothing\text{ suffix of }B}
\frac{\rho(S)}{2^{|S|}-3^{a(S)}}.
\]

Thus the revised same-word address test, with lower bound
\(\max\{X_A,X_B\}\) when required, is correct. For a polynomial
height bound and fixed windows, the full modulus eventually exceeds that
bound, so each of the two allowed extra ternary digits contributes at most
one positive candidate. Proving existence of such a candidate requires
arithmetic information about this full-word class; the large-lift
construction supplies none.

For a declared class of completions, the corresponding problem concerns
the union of their own full-word classes. Neither a polynomial upper bound
nor a universal exponential lower bound for that union follows from this
construction. The chosen large lift is sufficient, not proved necessary.

The independently inspected prior sources are:

| Source | Exact role and disposition |
|---|---|
| QUARTZ2/01, Q2-H, in `repo/docs/research/integer-admissibility/coordination/rounds/sr02/2026-10-30-sr02-QUARTZ2-01-work.md` | Supplies the fixed-window maximal-position formula at the original suffix guard (3/4). The generalized guard is proved above. |
| `resume-sources/SR01-native-placement-results.md`, common context and SRNP-R5 | Supplies exact native forward cylinders, first-hit deadlines, and the already adopted H1 target exclusion. No certificate was rerun. |
| `resume-sources/IA-temporal-information-results.md`, IATI-R8.B | Supplies exact two-sided congruences and finite-cylinder infrastructure. Its capped overlap-gluing conditions are not paid by these large endpoints. |
| `resume-sources/actual-orbit-packing-results.md`, AOP-R42 | Explicitly limits its completion to coefficient language. The present full-word cylinder supplies native recurrence at a newly chosen root; it does not upgrade an earlier bounded root. |

The appendix's comparisons with current fixed-root repair exclusions are
accepted only for the stated scope distinction: the present construction
changes the numerical root and does not provide a bounded-root closed
target. This review does not re-audit those separate TOPAZ2/02 or AGATE2/03
proofs or certify a broader novelty claim about them.

**Classification:** an assembled connected compensation control with a
reviewed generalized safe-suffix feasibility step. The affine residual,
mixed congruence and CRT lift are existing infrastructure, not new
independent phase costs. There is no row exclusion, canonical adoption,
formal verification, or numerical certificate attached to this review.
