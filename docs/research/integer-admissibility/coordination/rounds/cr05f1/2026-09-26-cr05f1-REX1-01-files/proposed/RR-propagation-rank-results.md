# Exchange-rank structure, propagation contraction and a depth-two control

Date: 2026-09-26. Status: proposed canonical RR-R54 after independent CR05F1 verification.
Primary provenance: ORCA3 PF14–PF17 and IBEX3 depth-two certificate. Independent review: REX1/01; bounded certificate additionally audited by ORCA3.

## RR-R54.1 — rank-one cycle-core synchronization

Suppose the post-peeling conservative residual graph has exchange rank
\[
r_{\rm ex}=1.
\]
There is one shared adjacent-height cut crossed by the two potentially varying blocks \(A,B\). Their high-side counts satisfy
\[
K_A+K_B=T.
\]
Thus one integer parameter \(s=K_A\) determines both block count vectors, and monotonicity reconstructs the profiles. The carrier is a finite family
\[
\mathcal C=\{L^{(s)}:s\in T_A\}.
\]

If \(\Phi(s)\) is the complete residual innovation vector, exact common-source admission is
\[
\boxed{
d\in\operatorname{conv}\{\Phi(s):s\in T_A\}.
}
\tag{RR-R54.1}
\]
The same distribution on \(s\) supplies all block marginals. Independent local innovation intervals can therefore be strictly weaker.

For any linear innovation functional, equality with an exposed support maximum restricts every representing distribution to the exposed parameter set; a unique maximizer makes the residual source deterministic.

## RR-R54.2 — fixed exchange rank bounds carrier cardinality

For any sound residual incidence graph of cycle rank
\[
r=|E|-|V|+\operatorname{comp}(G),
\]
choose the chord edges of a spanning forest. Count differences between profiles are integer circulations. Restriction of a circulation to the chord coordinates is injective: a circulation supported on a forest is zero.

If chord \(e\) belongs to a primitive block of length \(\ell_{j(e)}\),
\[
0\le c_e\le\ell_{j(e)}.
\]
Hence
\[
\boxed{
|\mathcal C^{[k]}|
\le
\prod_{e\in Q}(\ell_{j(e)}+1)
\le
(u+1)^r.
}
\tag{RR-R54.2}
\]
Monotone block counts reconstruct the profile; per-profile screens only reduce the set.

This bounds exact carrier cardinality, not its source affine dimension. In particular a rank-one carrier may have \(O(u)\) affinely independent source vertices.

## RR-R54.3 — propagation seed-gap contraction

Let \(I_k\) be the saturated certified integer/support-pinned phases after depth \(k\), and define
\[
\Delta_k
=
\max_t\min_{s\in I_k}[t-s]_u.
\]
If the next propagation round survives, every \(s\in I_k\) certifies \(s+1\), so
\[
\boxed{
\Delta_{k+1}\le\max\{\Delta_k-1,0\}.
}
\tag{RR-R54.3}
\]
Fixed-corridor saturation can only decrease it further.

If
\[
D_A
=
\max\{q-p:p<q\text{ consecutive original anchors}\},
\]
then depth-one seeds include each anchor and its successor, so
\[
\Delta_1\le\max\{D_A-2,0\}.
\]
Therefore
\[
\boxed{
\mathscr R^{[\max\{1,D_A-1\}]}(\theta,x)
=
\{\text{deterministic zeros matching }(\theta,x)\}.
}
\tag{RR-R54.4}
\]
Thus every class with a uniform bound on original-anchor gaps has a uniform finite propagation depth: candidates are rejected or determinized by that depth.

No theorem here forces hypothetical zeros into such a bounded-gap class.

## RR-R54.4 — bounded depth-two collapse on \((65,41)\), \(H\le2\)

Computer-assisted Bound Result. On the row
\[
(n,u)=(65,41)
\]
there is no PCF-R0 depth-two admission with global height \(H\le2\).

A sound outer depth-two graph covers every positive-rise PCF candidate in this sector. The exact exhaustive audit considered 156 root/terminal pairs, 250 nodes, 197 edges, 574 tested state candidates and 24,122 local profiles. Exactly one outer periodic return remains:
\[
H=2,\qquad g=1,\qquad x=703.
\]

On that path, depth-two propagation fixes the prefix through phase 6 at height two. There are no later rises, so phases 4–40 form one nonincreasing tail from height two to terminal height zero. A complete record histogram fixes the counts in this single tail and therefore reconstructs it uniquely.

The exact evidence enumerates 595 monotone tails and 562 terminal-PRE-allowed tails; all 562 have distinct histograms and none has the required terminal state 937. Hence the sole outer return cannot lift to one exact fixed-histogram PCF fiber.

The height-zero mechanical singleton is separately nonintegral. Therefore every \(H\le2\) PCF depth-two record on this row is empty.

IBEX3 supplied the preregistered exact execution; ORCA3 independently audited the outer inclusion and final histogram/fiber argument. This bounded calibration also removes the earlier CW1 depth-one false admission.

## Scope

RR-R54 gives structural smallness at fixed exchange rank and a deterministic contraction metric for propagation depth. It does not yield a universal exchange-rank bound, force bounded anchor gaps, or prove depth two sufficient beyond the displayed finite sector.
