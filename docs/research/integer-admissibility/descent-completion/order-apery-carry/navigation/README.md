# Order-Apéry Carry

Opened: 2026-08-03

Status: active all-row positive-closure synthesis under IA Direction 07; no
complete positive-cycle exclusion claimed

This workspace is the common cyclic full-zero theorem and strategy layer
above the coprime
[`signed-descent-polygon`](../../signed-descent-polygon/navigation/README.md) (`SDP`) and
noncoprime [`signed-descent-noncoprime`](../../../shared-research/signed-descent-noncoprime/navigation/README.md)
(`SDN`) source workspaces. On the cyclic loss-ladder strip $0<z=n-u<u$ with
$D=2^n-3^u>1$, it organizes every positive row as one full-$D$ weighted
order-ideal problem while retaining sheet period, symmetry, and new decoding
as typed noncoprime data.

The top-level split is now

```math
\text{no-wrap extremal rigidity}
\qquad\text{versus}\qquad
\text{exposed monotone carry completion}.
```

The term **order-Apéry atom** means an inclusion-minimal nonzero full-zero
legal ideal. It is a common alias for the existing SDP zero atom and SDN
sheet zero atom. It implies cap-primitivity, but cap-primitivity alone is a
strictly weaker, cap-family condition.

## Documents

- [`order-apery-carry-results.md`](../results/order-apery-carry-results.md) —
  standalone proved synthesis, new first-crossing lemma, and the conditional
  ER/MCC closure criterion.
- [`order-apery-carry-work.md`](../work/order-apery-carry-work.md) — active
  append-only provenance and verification ledger.
- [`order-apery-unification-proof-audit-2026-08-03.md`](../archive/audits/order-apery-unification-proof-audit-2026-08-03.md)
  — claim, scope, dependency, overlap, and notation audit of the received
  synthesis.
- [`order-apery-carry-directions.md`](../directions/order-apery-carry-directions.md) —
  stable pointer to the one active sequential workspace direction epoch.
- [`sources.md`](../references/sources.md) — local theorem-source map, external
  bibliography, and attribution boundary.
- [`snapshots/`](../snapshots) — byte-exact received theory object and
  checksum.
- [`../../unbounded-trajectories/charged-order-ideal/`](../../../../unbounded-trajectories/charged-order-ideal) — UT-hosted cross-program
  lifted-charge family in which endpoint zero recovers this OAC ladder
  exactly, while open continuation remains separate.

No workspace empirical-results file is created at opening. The received push
supplied no new empirical finding meeting the promotion threshold in the
research results standard. Existing bounded panels remain governed by their
SDP/SDN workspaces and the repository empirical-result index.

## Exact Scope Boundary

The strict interiors of the coprime and noncoprime full-row triangles obey
the same reverse-product order and positive weight. A noncoprime row also has
the equality-seam antichain. This does **not** identify the full-row interior
with the smaller reduced-row coprime triangle: scaling creates additional
interior cells, and the sheet semimodule is still required to detect proper
periods, stabilizers, and genuinely new cofactor decodings.

The all-row scalar mass decides full-$D$ filter neutrality. It does not
reconstruct a filter from its mass, split $D_{\mathrm{red}}$ and
$D_{\mathrm{cof}}$ into independent CRT problems, or remove the transverse
sheet constraints.

The active master statements—extremal rigidity (`ER`) and monotone carry
completion (`MCC`)—are open. Their conjunction is proved sufficient for
positive closure in `OAC-R6`; neither statement is promoted as established.

Fixed-charge unbounded-trajectory rows are not cyclic OAC instances.
`UT-R30` gives $D_{\mathrm{cof}}\nmid S_c$ for its physical charged mass
$S_c$, so the cyclic transverse-loss theorem `SDN-R7c` does not transfer.
Closure-free bottom and mixed-radix decoder mechanics may be imported there
only through separately proved UT results.
