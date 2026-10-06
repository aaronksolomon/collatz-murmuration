# Catalan Cofactor Avoidance

Date opened: 2026-08-14; maintained through 2026-08-15

Status: active contained theorem workspace; complete exclusion proved only for
the row family $z=u-1$; near-critical record-row bounds and decoders proved,
but no further positive row excluded

This workspace contains the sharpened descendant of the Direction 10
full-Apéry resultant work. Its distinct center is the exact positive lift on
$z=u-1$, the resulting bounded-multiple separator, and the cyclotomic
cofactor problem left after the distinguished endpoint is removed.

## Current Artifacts

- [Results](../results/catalan-cofactor-avoidance-results.md) — standalone statements
  `CCA-R1`--`CCA-R14`.
- [Proof](../proofs/catalan-cofactor-avoidance-proof.md) — numbered derivation of the
  $z=u-1$ lift/exclusion package and the near-critical record-row lift,
  bounds, cap lattice, and decoder.
- [Initial return audit](../archive/audits/CCA-theory-return-audit.md) — symbol reconciliation,
  overlap review, proof corrections, finite-check disposition, and promotion
  record for `CCA-R1`--`CCA-R8`.
- [Near-critical return audit](../archive/audits/CCA-near-critical-audit.md) — verification,
  symbol reconciliation, overlap review, scope repairs, and promotion record
  for `CCA-R9`--`CCA-R14`.
- [Work ledger](../work/catalan-cofactor-avoidance-work.md) — append-only provenance,
  received strategy, and open debts.
- [Near-critical lift request](../prompts/2026-08-15-CCA-near-critical-lift.md) —
  compact compute-facing continuation with the latest higher-row outcomes.
- [Initial verbatim theory return](../snapshots/CCA-theory-return-20260814.txt) — preserved
  source with SHA-256
  `86ae2339c3694fbde06d5367e8477eab14b8987631df29d9bf3caaad0c482b99`.
- [Near-critical verbatim theory return](../snapshots/CCA-lift-return-20260815.txt) —
  preserved source with SHA-256
  `5a48d282b99e18305e15f90cd1791a77ceb47cfcac9a22ac227aef5c4446b022`.

## Scope Boundary

`CCA-R1` excludes every legal endpoint zero on $z=u-1$, so this entire
infinite primitive row family is closed for positive integer cycles. The
remaining cofactor-avoidance problem is narrower: it asks whether the paired
binary and ternary resultants can still form a complete false cover after the
true endpoint has already been excluded. It is not needed to exclude cycles
on this row family, but it remains a precise test of the resultant method and
a possible source of transferable structure.

On strict upper-record rows, `CCA-R9`--`CCA-R14` identify the canonical root
with the unique least state, sharpen the mechanical Archimedean envelope, and
give exact cap-lattice and finite-prefix decoder interfaces. On
$(217976794617,137528045312)$ they force $2^{71}\le x_{\min}<2^{75}$ and a
height-$80$ correction in a $2^{139}$-spaced bottom residue interval, but they
do not prove cap-residue avoidance, tail nonrealizability, or row exclusion.

No canonical IA directions, frozen state packet, or debt matrix is changed by
this integration.
