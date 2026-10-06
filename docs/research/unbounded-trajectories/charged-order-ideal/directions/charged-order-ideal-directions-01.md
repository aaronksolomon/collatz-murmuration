# Charged Order-Ideal Bridge Directions 01

Date: 2026-08-03

Status: current cross-program interface after the completed opening push;
not a proof claim and not a replacement for IA Direction 07 or UT Direction
02

Host: `unbounded-trajectories/charged-order-ideal/`; the location reflects
the motivating and primary consuming program, not a restriction of theorem
scope.

Governing results:
[`charged-order-ideal-results.md`](../charged-order-ideal-results.md)

Governing ledger:
[`charged-order-ideal-work.md`](../charged-order-ideal-work.md)

## 1. Outcome Of The Unification Test

The static problem unifies exactly.  For fixed row and exact endpoint
displacement $e$, every decoded realization lies on one affine leaf

```math
S(I_j)=G_e+jD,
\qquad
x+4j=X_{\star,e}.
```

A neutral filter of mass $rD$ lowers the rung by $r$ and translates both
physical endpoints upward by $4r$.  The row, $e$, residue charge, and affine
leaf remain fixed.  The first-crossing ballot condition is also all-row and
is exactly the requirement that a child retain a finite set of protected
height-one cells.

The counterexample descent does not unify.  At $e=0$, the translated child
is another closed word and period/rung minimality is well founded.  At
$e>0$, it is only another finite segment at a larger start.  Neither its
future tail nor membership in the selected unbounded orbit follows from the
charged ideal.

## 2. Established Shared Kernel

1. $[\mathrm P]$ `COI-R1` gives the lifted-charge leaf and proves that
   $e=0$ specializes exactly to the OAC ground/rung system on both gcd
   branches.
2. $[\mathrm P]$ `COI-R2` promotes neutral-filter translation and the ballot
   barrier to every typed positive row.  On noncoprime top rows every bottom
   seam cell is protected, so a ballot-safe neutral filter avoids the entire
   distinguished seam antichain.
3. $[\mathrm P]$ `COI-R3` separates free endpoints from fixed displacement:
   the former have trivial rectangular Smith cokernel, while every fixed-$e$
   system has Smith form $\operatorname{diag}(1,\ldots,1,D)$.  The matrix is
   uniform; the target and decoder stratum change at zero.
4. $[\mathrm P]$ `COI-R4` proves that the odd repetition cofactor of any
   proper-power realized segment divides its exact endpoint displacement.
   Physical rising crossings trigger the resulting small-rise gate; at
   endpoint zero the same cofactor instead cancels in period reduction.
5. $[\mathrm P]$ `COI-R5` cuts any least-period positive cycle at its first
   positive denominator.  The cut is either a rising charged first-crossing
   segment followed by a return continuation, or an endpoint-zero strict
   first-crossing loop.

## 3. Directional Consequence

Continue the two closure fronts separately while sharing `COI-R1`--`COI-R5`:

- **Cycle/OAC:** keep deletion of exact $rD$ filters, no-wrap extremal
  rigidity, exposed carry completion, and period reduction.  These use
  circle boundary data and the endpoint-zero target.
- **Unbounded/UT:** use the all-row protected ballot criterion, the
  no-proper-power gate, and the affine leaf inside the existing correction,
  wrap/atom, sheet, and infinite-ballot branches.  A useful child must still
  acquire original-tail meaning.

The shared edge is a gauge transport, not a scalar mismatch contraction:

```math
j\downarrow r
\quad\Longleftrightarrow\quad
x\uparrow4r,
\qquad
x+4j\text{ fixed}.
```

Any proposed master potential using only $x$, $e$, and $j$ must confront
this exact conservation law.  Shape, protected boundary, continuation, or
sheet data must enter nontrivially.

## 4. Re-entry Gate For A Unified Closure Program

Do not open a replacement combined program unless one of the following is
proved under exact physical hypotheses.

### COI-01/D1 — Boundary-Compatible Child

$[\mathrm O]$ Every exposed physical charged parent has a neutral child such
that either:

1. the child embeds as a certified segment of the same hypothetical
   counterexample tail; or
2. its first ballot failure forces an actual trajectory state below the
   original root.

Ballot failure merely exposing an earlier positive denominator is not yet
enough.

### COI-01/D2 — Reverse Completion With Tail Transport

$[\mathrm O]$ Construct a legal higher-rung realization at start $x-4r>0$
and prove that the original unbounded-continuation witness transfers to it,
or replace this by an internal-realization theorem on the original orbit.
The algebraic completion alone supplies neither fact.

### COI-01/D3 — Boundary-Marked Carry Completion

$[\mathrm O]$ If a common theorem is attempted, formulate it for a charged
ideal together with exact displacement, interval/circle boundary type,
protected ballot cells, and period/stabilizer data.  Residue charge alone is
insufficient because $[2^ne]_D=0$ means $D\mid e$, not that the chosen
segment closes.

## 5. Computation Gate

No probe is indicated by the opening round.  A future computation is useful
only after D1--D3 supplies a precise falsification predicate—for example, a
complete finite domain of decoded parents on which every neutral child can
be classified as protected, barrier-hitting, or tail-compatible.  It must
then follow the repository streaming, detached-session, artifact, and
summary rules.

## 6. Retained And Rejected Interpretations

- Retain one charge-parameterized weighted-ideal system.
- Retain exact displacement $e$ in addition to residue charge.
- Retain the first-positive-denominator cut as a common finite object.
- Reject “neutral child” as a synonym for numerical descent: the start rises.
- Reject charge-zero residue as a synonym for closure of the chosen
  representative.
- Reject transfer of cyclic cofactor divisibility or transverse-loss claims
  to physical positive charge.
- Reject the claim that ballot safety transports unbounded continuation.
- Keep IA Direction 07 and UT Direction 02 current until the re-entry gate is
  met.
