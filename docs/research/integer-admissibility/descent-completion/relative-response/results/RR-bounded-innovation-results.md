# RR-R47 — SG4 exact bounded innovation image

Date: 2026-09-24. Status: Proved analytic results after independent REX1
mathematical review; placement under the maintainer-authorized CR03 integration.
No worldwide novelty certification.

This file follows the [results standard](../../../../results-file-standard.md).
[Independent verification and attribution](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-05-rev.md).

## Common Result Context

Use the frozen [CR03-R1 model](RR-screened-carrier-model.md). On RABT1's SG4
face there are $m\ge3$ active adjacent-level corridors. Each has one of three
local plateau states,

```math
(b_{j1},b_{j2})\in\{(0,0),(1,0),(1,1)\},
\qquad
\sum_j(b_{j1}+b_{j2})=m.
\tag{RR-R47.Ctx.1}
```

All vertices are genuine same-record screened legal profiles. Put

```math
p_j=1-b_{j1},\qquad q_j=b_{j2}.
\tag{RR-R47.Ctx.2}
```

At a deterministic profile the binary supports of $p,q$ are disjoint and have
equal cardinality. Relative to the reference innovation $I^c$, the local target
$d=I^*-I^c$ satisfies

```math
d_j=A_jp_j-B_jq_j,\qquad A_j,B_j>0,\qquad
B_j/A_j\in\{2/3,4/3\}.
\tag{RR-R47.Ctx.3}
```

## RR-R47.1 — exact parity-plus-balance hull

**Status: Proved.** Let

```math
E_m=\operatorname{conv}\left\{e\in\{0,1\}^m:
\sum_j e_j\text{ is even}\right\}.
\tag{RR-R47.1a}
```

The complete common legal pair-source hull is exactly

```math
\boxed{
p,q\ge0,\qquad
z:=p+q\in E_m,\qquad
\sum_jp_j=\sum_jq_j.}
\tag{RR-R47.1b}
```

The parity condition records which corridors are noncentral; the balance
condition records orientation of the zero-length versus two-length exchanges.
Parity alone is not sufficient. Equivalently,

```math
E_m=
\left\{
z\in[0,1]^m:
\|z-e\|_1\ge1\text{ for every odd binary }e
\right\}.
\tag{RR-R47.1c}
```

**Proof.** Each legal vertex has equally many zero- and two-length corridors,
so $z$ is even binary and the balance equation holds. Conversely, consider a
vertex of the right side in variables $(z,p)$ with $0\le p\le z$ and
$\sum p=\frac12\sum z$. If $z$ is a vertex of $E_m$, its coordinates are even
binary and the integral right side prevents a single fractional $p$ coordinate;
hence $p,q$ are disjoint binary vectors of equal size. If $z$ lies in an edge
of $E_m$, its endpoints differ in two coordinates; fixing the active bounds on
$p$ leaves either a nontrivial segment or an endpoint, so no new fractional
vertex occurs. Higher-dimensional faces likewise retain a feasible direction
after the one balance equation. Thus every vertex is a legal profile, proving
(RR-R47.1b). For (RR-R47.1c), even binary points have Hamming distance at least
one from every odd point. A fractional vertex of the displayed intersection
would lie in a cube face with too few independent active odd-distance
hyperplanes; hence all vertices are even binary.

## RR-R47.2 — exact innovation elimination

**Bound Result. Status: Proved.** For supplied target $d$, define

```math
L_j=\max\{d_j/A_j,-d_j/B_j,0\},\qquad
c_j=\frac{A_j-B_j}{A_j+B_j},\qquad
S(d)=\sum_j\frac{2d_j}{A_j+B_j}.
\tag{RR-R47.2a}
```

Solving (RR-R47.Ctx.3) together with $z_j=p_j+q_j$ gives

```math
p_j=\frac{d_j+B_jz_j}{A_j+B_j},\qquad
q_j=\frac{A_jz_j-d_j}{A_j+B_j}.
\tag{RR-R47.2b}
```

Hence exact membership in the SG4 innovation image is

```math
d\in I(Q_m)-I^c
\iff
\exists z\in E_m:
L_j\le z_j\le1\ (\forall j),\qquad
\sum_jc_jz_j=S(d).
\tag{RR-R47.2c}
```

The parity box is nonempty exactly when

```math
0\le L_j\le1\ (\forall j),\qquad
m\text{ odd}\Longrightarrow\sum_jL_j\le m-1.
\tag{RR-R47.2d}
```

Let $B_{\min}(L),B_{\max}(L)$ be the extrema of $c\cdot z$ on this parity
box. Then

```math
\boxed{
d\text{ is attainable}
\iff
B_{\min}(L)\le S(d)\le B_{\max}(L).}
\tag{RR-R47.2e}
```

**Proof.** Formula (RR-R47.2b) shows that nonnegativity is exactly
$z_j\ge L_j$ and balance is exactly $c\cdot z=S(d)$; apply RR-R47.1. If $m$
is even, the all-one vector proves nonemptiness of every valid box. If $m$ is
odd, its odd-set inequality requires $\sum L_j\le m-1$; conversely raise $L$
inside the box to sum $m-1$, where the resulting point is a convex combination
of the $m$ even binary vectors having one zero. Finally, the image of a compact
convex set under $c\cdot z$ is the closed interval between its extrema, proving
(RR-R47.2e). This is exact bounded-image membership, not a sufficient inner
box.

## RR-R47.3 — one parity repair per extremum

**Bound Result. Status: Proved.** Start from the ordinary box optimizer $v$.
Its distance $\delta_{\rm odd}$ to the nearest odd binary vector is obtained by
coordinatewise rounding and, if the rounded parity is even, flipping the
cheapest bit in Hamming distance. If $\delta_{\rm odd}\ge1$, the box optimizer
already lies in $E_m$.

Otherwise it violates a unique odd-parity inequality. Repair requires moving
total Hamming distance

```math
\kappa=1-\delta_{\rm odd}
\tag{RR-R47.3a}
```

away from that odd vertex. The optimal repair buys this motion from available
coordinates in increasing objective-cost order. For the mechanical ratios,

```math
c_j=1/5\quad(B_j/A_j=2/3),\qquad
c_j=-1/7\quad(B_j/A_j=4/3).
\tag{RR-R47.3b}
```

If $C_7$ is available repair capacity at cost $1/7$,

```math
C_{\rm repair}
=
\frac17\min\{\kappa,C_7\}
+\frac15\max\{0,\kappa-C_7\}.
\tag{RR-R47.3c}
```

Both exact extrema are therefore computable by linear scans in $m$ arithmetic
operations.

**Proof.** Distinct odd binary vertices have Hamming distance at least two, so
their open unit-distance neighborhoods are disjoint and at most one odd
inequality is violated. Movement toward its vertex worsens feasibility and the
objective, while movement away has linear cost $|c_j|$; the fractional-knapsack
choice is optimal. At repaired distance one, the triangle inequality gives
distance at least one from every other odd vertex. The two possible values in
(RR-R47.3b) yield (RR-R47.3c).

## RR-R47.4 — a strict bounded legality gap

**Bound Result. Status: Proved.** If the positive-cost index set $J_+$ has odd cardinality
and the negative-cost set is nonempty, take

```math
d_j=(A_j-B_j)/2\quad(j\in J_+),\qquad
d_j=0\quad(j\notin J_+).
\tag{RR-R47.4a}
```

Independent pair simplices and expected count balance pass, but the exact legal
hull does not:

```math
S(d)=|J_+|/5,\qquad
B_{\max}(L)=|J_+|/5-1/7.
\tag{RR-R47.4b}
```

**Proof.** Take $p_j=q_j=1/2$ on $J_+$ and zero elsewhere for the weaker
relaxation. The unconstrained exact objective maximum occurs at the odd vector
$\mathbf1_{J_+}$; a negative-cost coordinate exists and supplies the cheapest
unit parity repair, of cost $1/7$. Equation (RR-R47.4b) follows.

The missing $1/7$ is a genuine bounded parity/resource-fiber obstruction
invisible to the unbounded affine exchange lattice and the independently
convexified expected-resource relaxation. It is not by itself a full R1
record/root witness.

## RR-R47.5 — exact fixed-root lift on SG4

**Status: Proved.** At a candidate root $x\in J_\theta$ satisfying the face's
applicable R1 screens:

1. propagate through fixed-source arcs; on each active corridor the total
   transfer range is strictly below one odd-integer spacing, so there is at
   most one possible odd endpoint;
2. check all original positive/unit/observation/injection/neighbor clauses on
   that unique tuple;
3. compute the demanded active innovations $d$ and apply RR-R47.2–.3.

Then

```math
\boxed{
\mathscr R^{\rm CR03-R1}(\theta,x)
\cap\mathscr F_{\rm SG4}\ne\varnothing
\iff
\text{all three steps pass}.}
\tag{RR-R47.5}
```

**Proof.** Any source in the face supplies the unique tuple and an innovation
vector satisfying RR-R47.2, proving necessity. Conversely, the first two steps
fix a tuple satisfying the old integer and local clauses. The third supplies
$p,q$ by (RR-R47.2b); RR-R47.1 lifts them to one common distribution on actual
legal face vertices. The active and fixed innovations reproduce the tuple by
the cyclic Green equalities, and the face's fixed neighboring heights impose
the state-conditioned supports on every supporting profile. Hence the source
belongs to CR03-R1 on this face.

If the test passes, the formulas produce the common source means. If it fails,
the violated scalar envelope is an all-source rejection certificate for the
SG4 face at that root.

## Open boundary and source map

The exact bounded-image problem on this named face is solved. What remains is
the outer root problem: whether root-driven tuples pass or fail this criterion
uniformly on a growing family. Face rejection does not empty R1 outside the
face. No full-row exclusion, uniform positive R1 lift or general complexity
lower bound follows.

The SG4 face is RABT1/03 SG3–SG5, primary blob
`414c4dbf738dc0a59852ddca13b0f50b03c6eaaf` and screened-response proof blob
`4db821113cca2a16ad75b1639555aeec9ce1f260`. The exact parity/balance and
bounded-image elimination are TIGR1/02 BL-P/BL-I/BL-R/BL-C, primary blob
`c6dfdf7cae21c924948b93e0650e8620db2c1e7e`, correlated-lift blob
`4bf33742bb6a0d616b3b3147924a8f6b2feb2d6a`, and corridor-arithmetic blob
`37a1918dc0719f7413ff8eaade9511acb590ba9c`. REX1/05 independently reviewed
the combined result. [GC-R14](../../../direct-exclusion/geometric-complexity/results/GC-legal-admission-results.md)
is the general framework; its finite-group codes recover parity necessity but
not orientation/balance sufficiency or this two-envelope closed form.
