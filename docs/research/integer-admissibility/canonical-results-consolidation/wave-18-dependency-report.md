# IA Canonical Results Consolidation — Wave 18 Dependency Report

Date: 2026-07-24

Status: six-label Christoffel residual and cycle-facing support audit complete;
canonical families remain unnumbered

Wave 18 covers CRF-R28--CRF-R33. CRF-R27 does not occur in the frozen result
population.

## Dependency Closure

```mermaid
flowchart TD
    G[Ordered word concatenation] --> R28[CRF-R28 determinant recurrence]
    N[CRF-R25 no-lift factorization] --> R29[CRF-R29 favorable exclusion]
    R28 --> R29
    R28 --> R30[CRF-R30 grammar incompatibility]
    N --> R31[CRF-R31 residual confinement]
    R29 --> R31
    R30 --> R31
    R29 --> R33[CRF-R33 divisibility filter]
    R30 --> R33
    R31 --> R33
    W[CRF-R3 positive loss weights] --> R32[CRF-R32 support budget]
    T[CRF-R14--R15 total wall] --> R32
```

## Reciprocal Minimality And Family Affinity

CRF-R28--CRF-R31 and CRF-R33 form
`family:christoffel-rho-cylinder-residual`. CRF-R28 retains the exact ordered
cross-determinant recurrence. CRF-R29 gives a substantive conditional
no-lift exclusion at favorable nodes. CRF-R30 is the proved negative
boundary showing that this favorable criterion misses the neighboring
standard-pair trace. CRF-R31 replaces that failed route with exact
one-ternary-digit residual confinement, and CRF-R33 sharpens the confined
residual to a divisibility and sign filter. These results are complementary,
not duplicate bridges.

CRF-R32 forms `family:cycle-facing-support-budget`. It retains the weighted
bridge-support inequality and strict rank thresholds obtained by combining
positive rooted-loss weights with the externally verified basin wall. This
is more than the total-wall scalar inequality, but its external premise
remains explicit.

All six reviewed statements require independent canonical coverage. No new
canonical number is reserved.

## Exact Boundary

- CRF-R29 applies only at nodes satisfying all no-lift, size, and valuation
  hypotheses and imports the mechanical-child exclusions.
- CRF-R30 proves that the CRF-R29 favorable criterion has no coverage on the
  neighboring standard-pair grammar; it does not rule out another grammar or
  obstruction.
- CRF-R31 confines the residual but does not determine its sign.
- CRF-R33 supplies a necessary divisibility filter, not its impossibility.
- CRF-R32 depends on the imported verified basin.
- The chain does not close the residual standard-pair divisibility globally.
