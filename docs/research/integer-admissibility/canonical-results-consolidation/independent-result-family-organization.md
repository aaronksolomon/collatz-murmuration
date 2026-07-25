# IA Independent Result Family Organization

Date: 2026-07-24

Status: first complete unnumbered organization pass; exact 117-result coverage; family-boundary and reciprocal-minimality review next

This document groups the flat promotion queue in [`independent-result-promotion-audit.md`](./independent-result-promotion-audit.md) before any final `IA-R*` numbering. The machine-checkable [`independent-result-family-plan.csv`](./independent-result-family-plan.csv) assigns each of the 58 audited provisional semantic families to exactly one of thirteen organization clusters. Because the provisional families cover all 117 retained independent results, this supplies complete queue coverage without repeating source-level statements here.

An organization cluster is not automatically one canonical theorem family. It is the smallest useful review unit for deciding which statements form a cohesive family, which attach to IA-R1--IA-R6, and which remain standalone. In particular, the architectural-boundary register is a terminal review section, not a claim that its two counterresults share one theorem.

## Dependency Order

The first-pass partial order is:

```mermaid
flowchart TD
    A[Affine cycle foundation]
    B[Obstruction carry and representatives]
    C[Legal boundary repayment and sheets]
    D[Mechanical root and Green geometry]
    E[Low-height span and pin geometry]
    F[Complexity and exclusion arithmetic]
    G[Cylinder address and Christoffel geometry]
    H[Sturmian determinant geometry]
    I[Selector and terminal arithmetic]
    J[Closure carry and overflow]
    K[Profile run and endpoint geometry]
    L[Row and cycle bounds]
    M[Architectural boundary register]

    A --> B
    A --> C
    B --> C
    A --> D
    C --> D
    B --> F
    C --> F
    D --> F
    C --> E
    D --> E
    A --> G
    D --> G
    A --> H
    D --> H
    A --> I
    D --> I
    B --> J
    C --> J
    D --> J
    G --> J
    I --> J
    D --> K
    H --> K
    A --> L
    D --> L
    F --> L
    E --> M
    F --> M
```

The arrows state only known prerequisite direction among review clusters. They do not assert that every child in the target uses every source cluster, and they do not supply theorem implication or subsumption.

## Complete Organization Table

| Band | Organization cluster | Results | Imported provisional semantic families | Present review role |
|---:|---|---:|---|---|
| 1 | `affine-cycle-foundation` | 3 | `affine-cycle-foundations` | Scalar numerator composition, rational cyclic fixed points, and the one-root divisibility/realization criterion. |
| 2 | `obstruction-carry-and-representatives` | 5 | `rooted-obstruction-and-carry`; `integral-monodromy`; `finite-relation-lattices`; `class-representative-boundaries`; `representative-transfer` | Separate obstruction classes from bounded carries, filtered splittings, finite-support relations, and representative data. |
| 3 | `legal-boundary-repayment-and-sheets` | 10 | `legal-boundary-reconstruction`; `integral-repayment`; `repayment-complexity`; `reciprocal-repayment-representatives`; `noncoprime-sheet-algebra` | Preserve legality, positivity, support, Fourier data, reciprocal representatives, and noncoprime sheet structure around the repayment core. |
| 4 | `mechanical-root-and-green-geometry` | 13 | `mechanical-root-bridge-geometry`; `reciprocal-cut-closure-geometry`; `green-floor-geometry`; `minimum-root-locking` | Fix the distinguished mechanical representative and its reciprocal, Green, plateau, and locking refinements. |
| 5 | `low-height-span-and-pin-geometry` | 5 | `low-height-localization` | Review the contracted low-height alphabet, span budget, incidence, and pin-localization stack against IA-R4--IA-R6. |
| 5 | `complexity-and-exclusion-arithmetic` | 9 | `prime-local-norm-arithmetic`; `quantitative-boundary-complexity`; `sparse-cap-complexity-exclusion`; `rank-zero-singleton-exclusion` | Keep prime-local norm gates, sparse repayment bounds, explicit linear-form imports, and singleton representative claims distinct until minimality is checked. |
| 5 | `cylinder-address-and-christoffel-geometry` | 15 | `first-loss-cylinder`; `contact-cut-completion`; `dual-rho-cylinder-address`; `mixed-radix-rho-cylinder-composition`; `christoffel-rho-cylinder-residual`; `cycle-facing-support-budget` | Assemble the exact binary/ternary address, completion, composition, residual, and conditional cycle-facing chain. |
| 5 | `sturmian-determinant-geometry` | 8 | `sturmian-wall-geometry`; `determinant-ray-geometry`; `determinant-ray-arrival`; `cf-small-determinant-classification`; `parent-anchor-endpoint-interface` | Assemble the Layer 1 wall, determinant-ray, continued-fraction arrival, and parent-anchor interface without importing Layer 2 conjectures. |
| 6 | `selector-and-terminal-arithmetic` | 12 | `parity-cylinder-shadow`; `selector-alignment-arithmetic`; `dyadic-deficit-arithmetic`; `centered-damage-localization`; `terminal-carry-dynamics`; `selector-reset-geometry`; `finite-terminal-certificate` | Separate exact digital addresses and arithmetic filters from local damage/reset geometry and the finite certificate. |
| 7 | `closure-carry-and-overflow` | 13 | `integral-lift-rigidity`; `canonical-carry-compression`; `canonical-root-low-entry`; `canonical-root-lift-zero`; `terminal-overflow-geometry`; `ascent-weighted-overflow`; `first-loss-cylinder-localization`; `partial-closure-budget`; `legal-seam-dynamics`; `multiscale-repayment`; `global-carry-free-cycle-reduction` | Follow the representative carry and lift chain through first-loss localization, overflow, seams, multiscale peel, and the global carry-free reduction. |
| 7 | `profile-run-and-endpoint-geometry` | 14 | `profile-green-response`; `profile-clearance-obstruction`; `two-arc-green-factorization`; `run-skeleton-minimum`; `ab-run-skeleton-bridge`; `endpoint-root-clearance` | Assemble the Layer 2 response, clearance, run-skeleton, and conditional endpoint-root results while leaving conjectural coding and row-uniform premises outside. |
| 8 | `row-and-cycle-bounds` | 8 | `row-arithmetic-finite-bounds`; `external-cycle-length-bounds` | Separate direct AB/continued-fraction row bounds from externally imported cycle-length and verified-basin consequences. |
| 9 | `architectural-boundary-register` | 2 | `architectural-negative-boundaries` | Route CBR-R1 and CBR-C2 as separately citable negative results; do not manufacture a common positive theorem around them. |

The counts sum to 117. No empirical result, conjecture, historical-only result, or already absorbed corollary enters this map.

## Next Family-Boundary Pass

For each cluster, the next pass must:

1. compare every retained statement with IA-R1--IA-R6 and identify complete attachment, partial overlap, or independence;
2. split a cluster wherever hypotheses, canonical objects, or proof mechanisms do not support one cohesive theorem family;
3. combine provisional families only when one common statement yields their complete results as direct children or corollaries;
4. rerun reciprocal minimality against natural decimal lemmas in the owning source series;
5. record the exact interfamily dependencies after the splits; and
6. leave the result codes unassigned.

Only after that pass fixes the complete unnumbered spine should the canonical IA symbol glossary be built.
