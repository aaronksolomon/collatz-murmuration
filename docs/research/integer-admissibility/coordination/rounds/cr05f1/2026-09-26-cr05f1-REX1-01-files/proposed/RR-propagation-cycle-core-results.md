# Propagation-closed cycle-core admission and exact resource codes

Date: 2026-09-26. Status: proposed canonical RR-R53 after independent CR05F1 verification.
Provenance: ORCA3 PF1–PF13; RABT3 CQ hierarchy. Independent cross-reviews: ORCA3/RABT3 and REX1/01.

## RR-R53.1 — source-faithful propagation hierarchy

Use PCF-R0. If a current carrier has common height \(h\) and actual mean integer state \(X\) at phase \(t\), the next OddNext state/height is
\[
X'=(3X+1)/2^{\nu_2(3X+1)},
\qquad
h'=h+1+a_t-\nu_2(3X+1).
\]
Out-of-range height rejects; otherwise conditioning the entire support on \(L_{t+1}=h'\) makes \(X'\) the actual common state there.

A carrier-fixed legal corridor between two certified integer endpoints has actual integer odd-unit states throughout by the two-ended power-of-two/power-of-three denominator argument.

Hence
\[
\mathscr R^{[1]}=\mathscr R^{\rm CR03-R1}
\supseteq
\mathscr R^{[2]}
\supseteq\cdots,
\]
and every genuine zero survives every depth. When every phase is certified/support-pinned, every nonempty admission is a deterministic zero.

## RR-R53.2 — exact primitive-block/resource representation

At a fixed depth, split every remaining non-rising region at certified positions. Each primitive block \(j\) has a finite exact local state set \(\Sigma_j\), innovation map \(\phi_j\), and additive resource vector \(r_j\).

The deterministic carrier is exactly the set of local tuples
\[
(\sigma_1,\ldots,\sigma_m),\qquad \sigma_j\in\Sigma_j,
\]
whose total resource vector belongs to the finite accepted set \(\mathcal B_{\theta,x}\), with local terminal clauses imposed on the appropriate block.

The resources include exact histogram, change count and DX-R17 effective-height counts. Root-pinned endpoint innovations remain tied to the same tuple. Thus the carrier is a finite union of exact additive-resource fibers; independently convexified expected resources form only an outer relaxation.

## RR-R53.3 — bridge peeling to the residual cycle core

For two profiles in the same carrier, block-by-height count differences have zero divergence at every block vertex and height vertex. They are integer circulations on the conservative block-height incidence graph.

Every graph bridge therefore has the same count in every profile. A primitive block all of whose incident edges are bridges has one fixed count vector; monotonicity reconstructs it and fixed-corridor saturation may certify its interior.

Iterating leaves an exact residual cycle core. Fixed blocks contribute constants to resources and innovations. A forest is deterministic.

## RR-R53.4 — exact allowed-syndrome resource code

Let
\[
\mathcal T
=
\left\{
\sum_jr_j(\sigma_j):\sigma_j\in\Sigma_j
\right\}
\]
be all attainable resource totals before terminal screens. Choose coordinate moduli larger than the coordinate widths of \(\mathcal T\), so coordinatewise reduction
\[
\psi:\mathbb Z^q\to G
\]
is injective on \(\mathcal T\). Define
\[
S_{\theta,x}
=
\psi(\mathcal B_{\theta,x}\cap\mathcal T).
\]

Then a deterministic local tuple is resource-admissible exactly when
\[
\sum_j\psi(r_j(\sigma_j))\in S_{\theta,x}.
\]

Let \(\mathcal C_{\psi,S}\) be the convex hull of the corresponding accepted one-hot tuples. A depth-\(k\) common support lift at the supplied root/tuple exists iff there is
\[
p\in\mathcal C_{\psi,S}
\]
such that
\[
\sum_{\sigma}p_{j,\sigma}\phi_j(\sigma)=d_j
\qquad\forall j,
\]
and the reconstructed mean source passes the unchanged frozen mean-level gates.

This is an exact marginal normal form for the additive resource coupling. A large modulus is a representation device, not automatically an efficient separator.

## RR-R53.5 — one-cut code-priced separators

Let
\[
\sum_{j,\sigma}c_{j,\sigma}p_{j,\sigma}\le\gamma
\]
be any valid inequality for the exact codeword polytope. For a resource price \(\lambda\), define
\[
m_j(\lambda,c_j;d_j)
=
\min
\left\{
\sum_\sigma p_\sigma
(c_{j,\sigma}+\lambda\cdot r_j(\sigma)):
p\in\Delta(\Sigma_j),\
\sum_\sigma p_\sigma\phi_j(\sigma)=d_j
\right\}.
\]
Every common PCF source satisfies
\[
\boxed{
\sum_jm_j(\lambda,c_j;d_j)
-
\max_{b\in\mathcal B_{\theta,x}}\lambda\cdot b
\le\gamma.
}
\tag{RR-R53.5}
\]
A strict reverse inequality rejects the entire common-source fiber at that root/tuple/depth.

The trivial code cut recovers the separable expected-resource price test. Nontrivial parity/modular cuts restore whole-profile information missing from that relaxation without requiring the full code description.

## RR-R53.6 — propagation-conditioned circulation codes

Choose a baseline profile. Residual block-height count differences \(\delta_{j,h}\) are integer circulations. Modulo any \(q\ge2\), these lie in
\[
\ker\left(
B_G:(\mathbb Z/q\mathbb Z)^E
\to(\mathbb Z/q\mathbb Z)^V
\right).
\]
At \(q=2\), incident odd-deviation edges have even parity, so their common-source odd probabilities satisfy the standard odd-set inequalities. These are valid RR-R53.5 code cuts.

The code constraints are necessary projections of exact legality; they need not be sufficient for the whole fiber.

## RR-R53.7 — pure splitting does not reduce conservative exchange rank

If a monotone residual interval \([a,b]\) is split at newly certified height \(c\) into
\[
[a,c]\quad\text{and}\quad[c,b]
\]
without any additional support-range deletion, each height cut formerly crossed by the parent is crossed by exactly one child. Thus all cut multiplicities and
\[
r_{\rm ex}=|E|-|V|+\operatorname{comp}(G)
\]
remain unchanged.

A strict rank drop requires an arithmetic support effect, range shrinkage, peeling/fixing, or rejection; propagation positions alone do not supply it.

## Scope

RR-R53 is an exact supplied-root/tuple admission framework. It does not provide root coverage, a universal small code, or a generic polynomial-time algorithm in the bit length of the row. Its purpose is to retain propagation, legal whole-profile resource coupling and common innovations in one object.
