# Cross-Row Structure

Opened: 2026-08-15

Status: verified theorem-source workspace; Groups B--D and the fixed-ray
Direction 11 refinement audited and promoted, with no positive-cycle
exclusion claimed

This workspace holds theory that compares distinct primitive positive rows.
The opening intake contains two architectures:

1. determinant-one Farey decomposition with a coupled positive seam defect;
2. shared determinant factors organized by canonical-unit order, together
   with transport of a fixed legal semimodule core.

They are stored together because both seek information unavailable to a
single fixed-row obstruction class, but they move in opposite arithmetic
directions. Farey neighbors have maximally separated obstruction moduli; the
shared-factor architecture deliberately selects rows on which part of the
old modulus survives.

## Current Files

- [Work ledger](./cross-row-structure-work.md) — append-only received theory,
  claim groups, verification history, overlaps, and proof debts.
- [Results](./cross-row-structure-results.md) — proved `XRS-R1`--`XRS-R18`
  arithmetic, legal-core transport, fixed-ray capacity, and Farey-defect
  statements.
- [Group B arithmetic audit](./XRS-arithmetic-audit.md) — determinant/order,
  unit transport, LTE, and torsion verification.
- [Group C legal-core audit](./XRS-core-transport-audit.md) — fixed-core,
  finiteness, resultant, and recurrence verification.
- [Group D Farey-defect audit](./XRS-farey-defect-audit.md) — coupled seam,
  bound, parent-lift, and overlap verification.
- [IA intake map](../theory-return-intake-2026-08-15.md) — claim-level routing,
  deduplication, and proposed verification groups across the three new
  returns.
- [Snapshot register](./snapshots/README.md) — byte-exact theory returns and
  checksums.

## Related Workspaces

- [Fixed-Row Noncompression](../fixed-row-noncompression/) supplies the
  boundary that motivates genuinely cross-row information.
- [Order-Apéry Carry](../order-apery-carry/) and the signed-descent flat-core
  results supply legal ideals, semimodules, and full-zero rungs.
- [Prime-Local Coordination](../prime-local-coordination/) supplies prior
  finite prime-power signatures and canonical local arithmetic.
- [Adversarial Pseudocycle](../adversarial-pseudocycle/) and
  [Cap-Tower First Return](../cap-tower-first-return/) contain existing seam,
  coupled-parent, and Farey mechanics that must be checked for overlap.

## Scope Boundary

The verified results do not prove parent-residue mismatch, legal repair of the
parity-illegal seam completion, a uniform closure-driven Farey bound,
row-scale moving-core exclusion, transport from one cycle to another, or
positive-cycle exclusion. Under
[IA Direction 11](../directions/ia-directions-11.md), `XRS-R18` closes the
fixed-ray fixed/sublinear-core branch; degree-$\Omega(n)$ fresh-cofactor
absorption remains active. The remaining cross-row layer is calibration
unless an anchored endpoint law supplies a parent-matching invariant. Frozen
State Packet 12.3 is unchanged.
