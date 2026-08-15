# Catalan Cofactor Avoidance

Date opened: 2026-08-14

Status: active contained theorem workspace; complete exclusion proved only for
the row family $z=u-1$; no general positive-cycle exclusion claimed

This workspace contains the sharpened descendant of the Direction 10
full-Apéry resultant work. Its distinct center is the exact positive lift on
$z=u-1$, the resulting bounded-multiple separator, and the cyclotomic
cofactor problem left after the distinguished endpoint is removed.

## Current Artifacts

- [Results](./catalan-cofactor-avoidance-results.md) — standalone statements
  `CCA-R1`--`CCA-R8`.
- [Proof](./catalan-cofactor-avoidance-proof.md) — numbered derivation of the
  lift, row exclusion, cyclotomic decomposition, decoder, and single-$5$
  theorem.
- [Return audit](./CCA-theory-return-audit.md) — symbol reconciliation,
  overlap review, proof corrections, finite-check disposition, and promotion
  record.
- [Work ledger](./catalan-cofactor-avoidance-work.md) — append-only provenance,
  received strategy, and open debts.
- [Near-critical lift request](./prompts/2026-08-15-CCA-near-critical-lift.md) —
  compact compute-facing continuation with the latest higher-row outcomes.
- [Verbatim theory return](./snapshots/CCA-theory-return-20260814.txt) — preserved
  source with SHA-256
  `86ae2339c3694fbde06d5367e8477eab14b8987631df29d9bf3caaad0c482b99`.

## Scope Boundary

`CCA-R1` excludes every legal endpoint zero on $z=u-1$, so this entire
infinite primitive row family is closed for positive integer cycles. The
remaining cofactor-avoidance problem is narrower: it asks whether the paired
binary and ternary resultants can still form a complete false cover after the
true endpoint has already been excluded. It is not needed to exclude cycles
on this row family, but it remains a precise test of the resultant method and
a possible source of transferable structure.

No canonical IA directions, frozen state packet, or debt matrix is changed by
this integration.
