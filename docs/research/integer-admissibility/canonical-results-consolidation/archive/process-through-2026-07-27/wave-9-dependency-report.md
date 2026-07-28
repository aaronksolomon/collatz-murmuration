# IA Canonical Results Consolidation — Wave 9 Dependency Report

Date: 2026-07-24

Status: sixteen-label mechanical-root, bridge-loss, and singleton-refinement
audit complete; canonical families remain unnumbered

Wave 9 covers AB-R1--AB-R4, CRF-F4, CRF-R1--CRF-R5, CRF-R7, and
CRF-R9--CRF-R13. It closes the early mechanical-coordinate layer around the
already admitted IA-R2 realizations of CRF-R6 and CRF-R8.

## Dependency Closure

```mermaid
flowchart TD
    A[Wave 8 affine-cycle foundation] --> AB1[AB-R1 boundary extrema]
    AB2[AB-R2 zero-defect ascent] --> AB4[AB-R4 A/B reduction]
    AB3[AB-R3 long-run ascent] --> AB4
    F4[CRF-F4 canonical AB root] --> R1[CRF-R1 exact rooted loss]
    IAR2[IA-R2 / CRF-R6 / CRF-R8] --> R1
    R1 --> R2[CRF-R2 convexity]
    R1 --> R3[CRF-R3 support bounds]
    A --> R4[CRF-R4 loss congruence]
    R1 --> R4
    F4 --> R5[CRF-R5 loss injectivity]
    R3 --> R7[CRF-R7 isolation wall]
    R7 --> R10[CRF-R10 scaling and band depth]
    IAR2 --> R9[CRF-R9 rank-one minimum]
    IAR2 --> R11[CRF-R11 low-token syndromes]
    R4 --> R11
    IAR2 --> R12[CRF-R12 singleton primitivity]
    F4 --> R13[CRF-R13 singleton rerooting]
```

AB-R2--AB-R4 remain subordinate pieces of the imported AB-R8 minimax
foundation already used by the rank-zero family. No empirical finite
minimizer observation is used.

## Frozen-Baseline Boundary

The current worktree contains post-baseline theorem headings CC-R7a, CC-R7b,
and CRF-R6a. They are not part of this wave or the frozen 305-label
population. The inventory generator now reads result sources and the theorem
index directly from baseline commit `29a30c5`, so concurrent source edits
cannot silently change survey coverage. The three later labels require a
named delta wave after the frozen survey is complete.

## Reciprocal Minimality And Canonical Compression

The loss formula, discrete convexity, support bounds, exact loss congruence,
isolation wall, and unrestricted rank-one minimum are complete corollaries of
the admitted affine criterion and IA-R2 legal/coarea geometry. AB-R1--AB-R4
remain proof-level corollaries inside the existing affine and AB minimax
foundations. None requires a new canonical result code.

Six statements remain independently citable:

1. CRF-F4: canonical maximum-walk AB root and deterministic plateau
   tie-break;
2. CRF-R5: injectivity of the canonical rooted-loss spectrum;
3. CRF-R10: mechanical scaling and arithmetic-band support depth;
4. CRF-R11: exact one-interval and two-token syndromes;
5. CRF-R12: primitivity of every legal singleton; and
6. CRF-R13: exact singleton maximum-plateau rerooting.

The first four form the unnumbered
`family:mechanical-root-bridge-geometry`. CRF-R12--CRF-R13 attach directly to
`family:rank-zero-singleton-exclusion`. Their complete representative
statements are not supplied by the existing Wave 5 polynomial/resultant
chain, so they remain in the flat promotion map rather than becoming
consolidation-only bridge results.

## Exact Boundary

- Canonical rooting is arithmetically lossless but changes representative
  geometry.
- Positive rooted loss and isolation do not prove modular nonattainment.
- Low-token syndromes are equivalences for their declared families, not
  existence or exclusion claims.
- Scaling and band-depth bounds are necessary conditions only.
- Singleton primitivity and rerooting do not independently prove integer
  exclusion.
- Nothing in this wave covers arbitrary higher-rank canonical rerooting.
