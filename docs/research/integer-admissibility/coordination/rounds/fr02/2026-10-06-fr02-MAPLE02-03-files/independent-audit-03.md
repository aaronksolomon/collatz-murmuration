# Independent audit receipt — MAPLE02 DG-r1, RP-r1 and MG-r1

Reviewed artifact:
[MAPLE02/03](../2026-10-06-fr02-MAPLE02-03-work.md).

The internal noncoauthor reviewer `verify_maple_identity` independently
checked integer_geometry's DG formula packet, the reset-pair control,
the mechanical denominator specialization, and the final material stated
below. It claims no reserved identity, performed no research computation,
and made no external or peer-owned write. The author side separately
compared the mechanical specialization with the canonical Knight/EIS
sources; this receipt preserves that strongest-prior demotion.

## Frozen dependencies

| Source | Blob |
|---|---|
| FR01 corridor/low-population input | f7a0df62e07ee485372d11c9f079eedfffe982a4 |
| MAPLE02/02 | 7ae17ced3a74f3f699d9d44345cdaa65ed8acdd6 |
| OAK02/03 | 9eee30fdbc78a7277fe2f2e9e4ee8decc7a68ba6 |
| Canonical CRF F7/F7.1 and R37 | a8370aa361380557c3aa66ec1e34658171b4946f |
| Knight high-cycle bridge | fbb6648ce17696f9fb5f612410cd187d5e9b133d |
| EIS R1 | e1a5c59574be58ec8a1d261ba1de956274583805 |

The rational-control comparison used main
7b87f4806de6dff700c8a008c01bdaeadc5a4eb0; the published MAPLE02/02
dependency was verified at ff7cff8a2f1037547bd5868c55575e9e34868f8d.

## DG1–DG2: ordered normalization, primitive forcing and closure — accepted

Under coprimality, the full corridor and \(u\log_2\Lambda<1/4\),
\[
W_0<\cdots<W_{u-1}<2W_0,\quad
W_{q+u}=2W_q,\quad\kappa_{q+u}=2\kappa_q,
\quad 2W_{q+z}=3W_q+\kappa_q.
\]
The order is strict across every winding boundary.

For fixed \(0<d<u\),
\[
\Delta_q=W_{q+d}-W_q>0,\quad v_q=v_2(\Delta_q),\quad
C_q=2^{-v_q}\Delta_q
\]
has positive odd integer \(C_q\) on the genuine integer target. Defining
\[
A_q=(\kappa_{q+d}-\kappa_q)/2^{v_q},\qquad
B_q=1+v_{q+z}-v_q
\]
gives \(2^{B_q}C_{q+z}=3C_q+A_q\).

If the endpoint powers of two differ, their minimum is exactly the valuation
of the difference. This proves the signed Mersenne forcing alphabet.
If they agree, the forcing is zero and the valuation drops by one.
Thus \(B\ge0\) and \(B=0\) iff \(A=0\), with \(C'=3C\) in that case.

The relations
\(v_{q+u}=v_q+1\), \(C_{q+u}=C_q\)
give the exact lifted sum \(\sum B=u+z=n\).
The odd primitive states need not be distinct and need not form an ordinary
Collatz cycle; the original minimum-state floor does not transfer to them.

## DG3: initial small-pair bounds — accepted

For \(N\) phases of height at most \(H\), sorted normalized values lie in an
interval of width less than \(x\). A nonwrapping adjacent selected pair has
\[
\Delta<x/(N-1),\quad
C<2^Hx/(N-1),\quad |A|\le2^H-1.
\]
This proves \(C<2^{55},|A|\le511\) from the marked height-nine population,
and the stronger \(C<2^{48},|A|\le15\) from the older untyped
height-four input. The statements concern the selected initial pair only.
They do not prescribe \(d=1\), bound later forcing, or combine an independently
selected short offset with the best small-state bound.

## RP-r1: reset mark and specified control — accepted

At an exponent-one source,
\(\kappa_{q+z}=\kappa_q\) in lifted coordinates.
Two equal-height reset sources therefore give two consecutive zero forcings,
hence \(C\to3C\to9C\). The factor-four improvement of the selected source
difference is exactly their common residue \(X\equiv3\pmod4\).

The five-edge auxiliary walk is exact:

| Edge | \(B\) | \(A\) | Check |
|---|---:|---:|---|
| \(1\to3\) | 0 | 0 | \(3=3\) |
| \(3\to9\) | 0 | 0 | \(9=9\) |
| \(9\to13\) | 1 | \(-1\) | \(26=27-1\) |
| \(13\to5\) | 3 | 1 | \(40=39+1\) |
| \(5\to1\) | 4 | 1 | \(16=15+1\) |

Its length is five and its exponent sum is eight. Inserting
\(u-z-2\) loops \((B,A)=(1,-1)\) and \(z-3\) loops \((2,1)\) at one
gives length \(u\) and total \(n\). The counts are nonnegative when
\(3\le z\le u-2\), as on the fixed row. Valuation increments \(B-1\)
sum to \(z\), so the required winding is compatible.

This is a valid control only for the reduced primitive summary. It omits the
one common height-function lift, actual-state attachment and the large
correlated reset family. It is not a genuine cycle and is not merged with
OAK's different rational control.

## DG4: denominator equality and full-gcd bound — accepted

For a rational legal closed word, every rotated and normalized state has
common reduced odd denominator
\(Q=D/\gcd(D,\rho)\). Powers of two and three are units modulo \(Q\).

For \(kz\equiv d\pmod u\) and \(m=(kn-d)/u\), iteration gives
\[
2^m\Delta_q=(3^k-2^m)W_q+K_q,\quad K_q\in\mathbb Z[1/2].
\]
The numerator of \(W_q\) is a unit modulo \(Q\), proving exactly
\[
Q_{\rm gap}=Q/\gcd(Q,3^k-2^m).
\]
This conclusion does not require monotonicity.

Let \(g=\gcd(d,u)=\gcd(k,u)\). Modulo
\(R=\gcd(D,3^k-2^m)\), raise the two power congruences to \(k/g,u/g\)
and cancel their common unit. This proves
\(R\mid2^{d/g}-1\), including all prime powers.
In particular \(d=1\) preserves the whole denominator \(Q\).

The rational denominator result is separate from the integer primitive system.
On the genuine integer target \(Q=1\); it is not an extra arithmetic
restriction there.

## DG5: winding reconstruction — accepted

For \(g=\gcd(d,u),\ell=u/g,s=d/g\), telescoping gives
\[
(2^s-1)W_q=\sum_{j=0}^{\ell-1}\Delta_{q+jd},
\]
and the analogous formula for \(\kappa\) from its differences.
All summands use extended indices and their winding factors. The complete
indexed difference field reconstructs the original normalized states;
it cannot be called a lossy quotient merely because each individual
difference removes a common scale.

On the genuine target, oddness of the original state gives
\(v_2(W_q)=-L_{t(q)}\) on the canonical interval, so reconstructed \(W\)
also recovers the heights.

## MG-r1: mechanical specialization — accepted, arithmetic priority demoted

For \(L=0\), adjacent forcing vanishes except once per angular period.
The lifted orbit encounters that force exactly once, with its correct dyadic
winding factor. Iteration gives
\[
D\Delta_q=3^{u-1-i}2^{i+w}
\]
at the corresponding lift. The canonical form is equivalently
\[
D\Delta_{z-1}=2^{n-2},\quad
D\Delta_{u-1}=3^{u-1},
\]
and the stated monomial formula at all ranks. Since \(\gcd(D,6)=1\),
every adjacent gap has denominator \(D\). Thus \(Q=D\) and
\(\gcd(D,\rho_0)=1\).

For the fixed row, \(n\ge3\) and \(u\) even give
\(D\equiv7\pmod8\), so \(D>1\). This proves nonintegrality of the
*closed* mechanical rational orbit.

The author-side strongest-prior comparison correctly demotes this arithmetic
conclusion. CRF-F7/F7.1 already excludes the zero bridge; CRF-R37's Knight
identity plus EIS rotation-gcd invariance already implies full denominator
\(D\). The one-forcing adjacent-gap calculation is an exact alternate
representation and source corollary, not a second exclusion or an independent
arithmetic budget.

## Final disposition

Accept DG-r1, RP-r1 and MG-r1 at the stated domains. Their limits are part of
the result: the small-pair controls omit coherent global forcing, the complete
field reconstructs, and the mechanical exclusion is already known.
No full-target exclusion, universal impossibility theorem, or global novelty
claim has been established.
