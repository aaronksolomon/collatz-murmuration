# Complete periodic R1 false admission and missing second-step compatibility

Date: 2026-09-26. Status: proposed canonical RR-R52 after independent CR05 verification.
Primary source: LYNX2 CW1–CW3. Independent semantic and exact-certificate review: HAWK2/08; final source/prior review: REX1/02.

## RR-R52.1 — a complete periodic false admission of frozen R1

On
\[
(n,u,z)=(65,41,24),\qquad
D=2^{65}-3^{41},
\]
there is a CR03-R1 record with
\[
H=2,\quad g=2,\quad R=3,\quad
(c_0,c_1,c_2)=(2,25,14),
\]
\[
O=\{1,3,11\},\qquad
A=\{0,1,2,3,4,11,12,40\}.
\]

Its entire deterministic carrier consists of exactly seven legal profiles \(L^{(k)}\), \(1\le k\le7\). The two nonincreasing height-two plateaus have counts \(k\) and \(14-k\), so the fixed histogram gives completeness analytically.

At root
\[
x=383
\]
the positive distribution on profiles \(k=2,4,6\)
\[
(\pi_2,\pi_4,\pi_6)
=
\frac{(48911658584,85136678725,60229486179)}
{194277823488}
\]
has mean numerator \(383D\) and one periodic Green response with original tuple
\[
(383,575,863,1295,1943,1039,1559,1021)
\]
at phases \(0,1,2,3,4,11,12,40\).

Every frozen R0/R1 clause passes simultaneously:

- exact same-record legal-source hull and histogram;
- PS root window and boundary pins;
- distinct positive odd-unit original states;
- actual observed cylinders and both injections;
- original PRE and one-generation SUC with joint support;
- metadata/root-loss/old scalar gates;
- G1/G17/G18 profile screens.

The specialized G25 table is inapplicable because \(g=2\).

However each of the seven deterministic profiles has
\[
\rho(L^{(k)})\not\equiv0\pmod D.
\]
Thus the complete record contains no deterministic zero at any root while frozen R1 admits a periodic common source at root 383.

This is a false admission of the relaxation, not a Collatz cycle.

## RR-R52.2 — same-tuple source freedom

The five jointly screened profiles \(k=2,\ldots,6\) admit two independent signed affine response relations. For any
\[
0<\epsilon,\eta\le1/100
\]
the weights
\[
p_3=\epsilon,\qquad p_5=\eta,
\]
\[
p_2=\pi_2-\frac{132\epsilon+72\eta}{119},
\quad
p_4=\pi_4+\frac{5(\epsilon+\eta)}7,
\quad
p_6=\pi_6-\frac{72\epsilon+132\eta}{119}
\]
remain positive, sum to one, and preserve the same root and complete original tuple.

Successive source differences among \(k=2,\ldots,6\) occur on four disjoint coordinate pairs and are linearly independent. Hence the admitted source set contains a genuine two-dimensional same-tuple family.

This is compatible with RR-R48's count-rank bounds: low count-exchange rank need not imply source atomicity or low affine source dimension.

## RR-R52.3 — the explicit missing second-step compatibility

Frozen R1 propagates only one OddNext generation from each original anchor. In the witness above, original anchor \(4\) has
\[
X_4=1943,\qquad h_4=2.
\]
R1's first successor is
\[
2915@2.
\]
A genuine second step requires
\[
h_6
=
2+1+a_5-\nu_2(3\cdot2915+1)
=3>H.
\]
The same defect occurs after original anchor 12.

More generally, on a genuine zero with global maximum \(H\), an original anchor at height \(H\) with
\[
(a_t,a_{t+1})=(0,1),\qquad x_t\equiv7\pmod8
\]
cannot occur: the first two odd valuations are both one and the second predicted height is \(H+1\).

Therefore the following diagnostic refinement is zero-sound: from every original tuple compute two successive OddNext heights and require them to remain in \([0,H]\). It is repeated known DX-R24 arithmetic, not a new transition law.

At the displayed record/root the original tuple is fixed, so this second-step cap rejects every R1 witness there, not merely the displayed source mixture.

## Verification support

HAWK2/08 independently reconstructed the complete carrier and every frozen R1 clause without using LYNX2's discovery implementation. Its preregistered checker completed 995 exact checks on the seven profiles and two displayed distributions with no discrepancy. Deterministic numerator residues and the second-step failures were independently regenerated.

The finite H<=1 rejection on the same row from LA1–LA4 remains useful supporting calibration but is deliberately not allocated another standing result ID in this integration.

## Scope

RR-R52 proves that frozen R1 is not exact, identifies genuine periodic same-tuple fractional freedom, and exposes one concrete zero-necessary compatibility omitted by the model. It does not prove depth two sufficient on arbitrary rows/heights, reject every root of the displayed record by that cap, or supply any positive integer cycle.
