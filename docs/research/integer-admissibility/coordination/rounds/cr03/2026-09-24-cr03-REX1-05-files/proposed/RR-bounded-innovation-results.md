# SG4 exact bounded innovation image

Date: 2026-09-24. Status: proposed RR-R47, independently reviewed as the specialized exact elimination underlying TED1's legality-first framework. Provenance: RABT1/03 SG3–SG5 and TIGR1/02 BL-P/BL-I/BL-R/BL-C.

## Context

Use frozen CR03-R1. On RABT1's SG4 face there are (m\ge3) active adjacent-level corridors. Each has one of three local plateau states, represented by
[
(b_{j1},b_{j2})\in\{(0,0),(1,0),(1,1)\},
qquad
\sum_j(b_{j1}+b_{j2})=m.
]
All vertices are genuine same-record screened legal profiles.

Put
[
p_j=1-b_{j1},qquad q_j=b_{j2},
]
so at a deterministic profile the binary supports of (p,q) are disjoint and have equal cardinality. The local innovation is
[
d_j=A_jp_j-B_jq_j,qquad A_j,B_j>0,
]
with the mechanical ratios (B_j/A_j\in\{2/3,4/3\}).

## RR-R47.1 — exact parity-plus-balance hull

Let
[
E_m=\operatorname{conv}\{e\in\{0,1\}^m:\sum e_j\text{ even}\}.
]
Then the complete common legal pair-source hull is exactly
[
\boxed{
p,q\ge0,qquad
z:=p+q\in E_m,qquad
\sum_jp_j=\sum_jq_j.}
]

The parity condition records which corridors are noncentral; the balance condition records orientation of the zero-length versus two-length exchanges. Parity alone is not sufficient.

Equivalently,
[
E_m=
\left\{
z\in[0,1]^m:
\|z-e\|_1\ge1
\text{ for every odd binary }e
\right\}.
]

## RR-R47.2 — exact innovation elimination

For supplied target (d), define
[
L_j=\max\{d_j/A_j,-d_j/B_j,0\},
qquad
c_j=\frac{A_j-B_j}{A_j+B_j},
qquad
S(d)=\sum_j\frac{2d_j}{A_j+B_j}.
]
Solving (d_j=A_jp_j-B_jq_j) and (z_j=p_j+q_j) gives
[
p_j=\frac{d_j+B_jz_j}{A_j+B_j},
qquad
q_j=\frac{A_jz_j-d_j}{A_j+B_j}.
]
Hence exact membership is
[
d\in\mathcal I(Q_m)-I^c
\iff
\exists z\in E_m:
L_j\le z_j\le1,quad
\sum_jc_jz_j=S(d).
]

The parity box is nonempty iff (0\le L_j\le1) and, when (m) is odd,
[
\sum_jL_j\le m-1.
]
Let (B_{\min}(L),B_{\max}(L)) be the extrema of (c\cdot z) on this parity box. Then
[
\boxed{
d\text{ is attainable}
\iff
B_{\min}(L)\le S(d)\le B_{\max}(L).}
]

This is exact bounded-image membership, not a sufficient inner box.

## RR-R47.3 — one parity repair per extremum

Start from the ordinary box optimizer (v). Its distance to the nearest odd binary vector is obtained by coordinatewise rounding and, if the rounded parity is even, flipping the cheapest bit in Hamming distance. If that distance is at least one, the box optimizer already lies in (E_m).

Otherwise it violates a unique odd-parity inequality. Repair requires moving total Hamming distance
[
\kappa=1-\delta_{\rm odd}
]
away from that odd vertex. The optimal repair buys this motion from available coordinates in increasing objective-cost order.

For the actual mechanical ratios,
[
c_j=1/5\quad(B_j/A_j=2/3),
qquad
c_j=-1/7\quad(B_j/A_j=4/3),
]
so only two repair costs occur. If (C_7) is available repair capacity at cost (1/7),
[
C_{\rm repair}
=
\frac17\min(\kappa,C_7)
+
\frac15\max(0,\kappa-C_7).
]
Thus both exact extrema are computable by linear scans in (m) arithmetic operations.

## RR-R47.4 — a strict bounded legality gap

If the positive-cost index set has odd cardinality and the negative-cost set is nonempty, take
[
d_j=(A_j-B_j)/2
]
on the positive-cost indices and (d_j=0) elsewhere. Independent pair simplices and expected count balance pass, but the exact legal hull does not:
[
S(d)=|J_+|/5,
qquad
B_{\max}=|J_+|/5-1/7.
]
The missing (1/7) is a genuine bounded parity/resource-fiber obstruction invisible to the unbounded affine exchange lattice and the independently convexified expected-resource relaxation.

This is not by itself a full R1 record/root witness.

## RR-R47.5 — exact fixed-root lift on SG4

At a candidate root (x\in J_\theta) satisfying the face's applicable R1 screens:

1. propagate through fixed-source arcs; on each active corridor the total transfer range is strictly below one odd-integer spacing, so there is at most one possible odd endpoint;
2. check all original positive/unit/observation/injection/neighbor clauses on that unique tuple;
3. compute the demanded active innovations (d) and apply RR-R47.2–.3.

Then
[
\boxed{
\mathscr R^{\rm CR03-R1}(\theta,x)
\cap\mathscr F_{\rm SG4}\ne\varnothing
\iff
\text{all three steps pass}.}
]

If the image test passes, the formulas above produce the common source means and RR-R47.1 supplies one common distribution on actual legal face vertices. If it fails, the violated scalar envelope is an all-source rejection certificate for the SG4 face at that root.

## Boundary

The exact bounded-image problem on this named face is solved. What remains is the outer root problem: whether root-driven tuples pass or fail this criterion uniformly on a growing family. Face rejection does not empty R1 outside the face. No full-row exclusion, uniform positive R1 lift or general complexity lower bound follows.

RR-R47 is the explicit special case motivating GC-R14. GC-R14's generic finite-group codes recover the parity necessity, but not the orientation/balance sufficiency or the two-envelope closed form proved here.
