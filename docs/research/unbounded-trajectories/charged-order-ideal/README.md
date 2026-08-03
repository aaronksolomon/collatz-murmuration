# Charged Order-Ideal Bridge

Opened: 2026-08-03

Status: active cross-program theorem bridge; the opening unification round is
complete; neither cycle exclusion nor trajectory boundedness is claimed

Canonical location: this workspace is hosted under `unbounded-trajectories/`
because the charged first-crossing problem motivated it and UT is its primary
forward consumer. Its theorem scope remains cross-program, with explicit OAC
imports and IA navigation links retained.

This workspace isolates the exact structure shared by the cyclic
Order-Apéry Carry (`OAC`) program and the charged first-crossing part of the
unbounded-trajectory (`UT`) program.  The common object is a typed positive
order ideal together with its exact endpoint displacement $e$, not merely
the residue class $[2^ne]_D$.

The opening round establishes one charge-parameterized affine system:

```math
S(I_j)=G_e+jD,
\qquad
x=X_{\star,e}-4j,
```

and an all-row neutral-filter transport

```math
(j,x,x+e)
\longmapsto
(j-r,x+4r,x+4r+e).
```

Thus rung descent is exactly compensated by numerical ascent.  At $e=0$
the transported word is again closed, so period/rung minimality is
available.  At $e>0$ the operation produces only another finite segment;
it does not transport the original unbounded tail.  The shared algebra is
therefore exact, while the two counterexample classes remain dynamically
different.

## Documents

- [`charged-order-ideal-results.md`](./charged-order-ideal-results.md) —
  standalone results `COI-R1`--`COI-R5`: the affine charge leaf, all-row
  filter transport and ballot protection, fixed-endpoint Smith family,
  proper-power charge gate, and least-state cycle cut.
- [`charged-order-ideal-work.md`](./charged-order-ideal-work.md) — append-only
  development, audit, and disposition ledger.
- [`charged-order-ideal-proof-audit-2026-08-03.md`](./charged-order-ideal-proof-audit-2026-08-03.md)
  — theorem overlap, scope, singularity, and overstatement audit.
- [`charged-order-ideal-directions.md`](./charged-order-ideal-directions.md) —
  stable pointer to the current sequential bridge direction.
- [`sources.md`](./sources.md) — exact repository theorem-source map and
  attribution boundary.

No empirical-results file is created.  The round used exact algebra and
scope comparison, ran no probe, and produced no finite observation meeting
the empirical-promotion standard.

## Program Disposition

This workspace is a shared theorem layer, not a third primary closure
program.  The cycle front should continue to pursue OAC extremal rigidity
and monotone carry completion.  The unbounded front should continue to
pursue correction rescue, charged atoms/filters, sheet geometry, and the
infinite ballot branch, importing the all-row transport and protected-cell
criterion from here.

A combined closure program becomes justified only after a theorem connects a
charged child to the original trajectory—for example, by transporting the
unbounded-tail witness or by making ballot failure force an actual state
below the source root.  Charge and ideal shape alone do not currently supply
that connector.
