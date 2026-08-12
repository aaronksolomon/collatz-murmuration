# Fixed-Row Noncompression Proof Audit

Date: 2026-08-10

Status: completed claim-level verification for the Direction 10 reset; one
transfer-invariance scope qualification added 2026-08-11

## Sources Audited

- [`fixed-row analytic-limit return`](./snapshots/fixed-row-analytic-limit-theory-return-2026-08-10.txt)
- [`global separator or kernel-core return`](./snapshots/global-separator-or-kernel-core-theory-return-2026-08-10.txt)
- the canonical IA, SDP, APS, SZA, and SSR result files and indexes
- the exact SZA inverse-envelope and SSR QF0--QF1 reports and raw-artifact
  summaries

## Claim Disposition

| Claim | Status | Canonical disposition |
|---|---|---|
| Every nonempty proper cyclic superlevel mask has at least two boundary events; hence $B(L)=2\operatorname{rise}(L)\ge2H$ | proved | promoted as `SSR-R5` |
| Any activity set with at most one event per height has $|X|-B(L)\le-H<0$ | proved | promoted as `SSR-R5` |
| Exact QF0--QF1 endpoint, additive-order, and activity counts through $u+z\le18$ | exact finite census | promoted as `SSR-E1` |
| Fixed bounded-complement/bounded-seam inverse classifier has zero qualifying threshold on the declared four-row panel | exact finite census | promoted as `SZA-E1` |
| Legal flat-core closure is evaluation-kernel intersection | already proved | retain `SDP-R18.9` and `SDP-R18.13`; no duplicate result |
| Every transfer-compatible additive fixed-row modular invariant—equivalently, every additive invariant unchanged by adding an element of the transfer image—factors through one cyclic class | already proved consequence | retain `IA-R1.3`; this does not classify arbitrary additive or local bridge statistics |
| Current cycle lower bounds and legal-language entropy deficit | already proved | retain their existing source results |
| The endpoint map is asymptotically a sparse nearly injective hash | conjectural interpretation | work ledger/directions only |
| The entropy ratio makes expected terminal hits astronomically small | heuristic | not promoted; nonuniformity from `SZA-R1` blocks a random-hash inference |
| No analytic fixed-row proof can exist | not established | explicitly excluded |
| No Fourier proof can exist | not established | only the developed mechanisms are closed at their exact scopes |
| A positive cycle should exist | not supported | neither return supplies construction or probability law |

## Verification Of SSR-R5

Let $L$ be nonzero, rooted by $L_0=0$, with height $H$. Reaching a site of
height $H$ from the root requires at least $H$ permitted unit rises, so
$\operatorname{rise}(L)\ge H$. The already proved coarea identity gives

```math
\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L)
\ge2H.
```

For $X\subseteq\{1,\ldots,H\}$, $|X|\le H$, and therefore
$|X|-B(L)\le-H$. No computation is needed for this promotion. The finite
QF1 census independently agrees for its class, full-order, and residual
level signatures.

## Empirical Verification Boundary

The promoted empirical files reproduce the exact domains and totals from the
compact compute returns and link the durable CSV, checkpoint, event, summary,
and log artifacts. The numerical Fourier validation errors are recorded.
Neither census is extrapolated beyond its declared rows.

## Strategic Conclusion

The following is adopted as program direction, not theorem:

```math
\boxed{
\text{the developed fixed-row apparatus supplies exact representation}
\quad\text{but no known coercive separator}.}
```

It is therefore rational to close that apparatus as an open-ended primary
program and require a novelty gate for re-entry. The literal positive-row
zero fiber remains open. A surviving proof may still be analytic, but it must
introduce information not furnished by another equivalent fixed-row encoding
or satisfiable local constraint.
