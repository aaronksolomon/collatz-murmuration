# IA Independent Result Family Organization

Date: 2026-07-24

Status: complete unnumbered organization and attachment pass; exact 117-result initial coverage; all ten audits and the final sixteen-node family DAG plus 109-child topological order complete

This document groups the flat promotion queue in [`independent-result-promotion-audit.md`](./independent-result-promotion-audit.md) before any final `IA-R*` numbering. The machine-checkable [`independent-result-family-plan.csv`](./independent-result-family-plan.csv) assigns each of the 59 audited provisional semantic families to exactly one of sixteen organization clusters. [`independent-result-attachment-passes.csv`](./independent-result-attachment-passes.csv) assigns those clusters to the ten ordered review passes. Because the provisional families cover all 117 retained independent results, this supplies complete queue coverage without repeating source-level statements here.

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
    N[Representative carry and lift]
    O[Cycle-facing low entry and overflow]
    P[RT closure companions]
    Q[Cycle-facing cylinder localization]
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
    B --> N
    C --> N
    D --> O
    I --> O
    N --> O
    C --> P
    E --> P
    G --> Q
    O --> Q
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
| 3 | `representative-carry-and-lift` | 3 | `integral-lift-rigidity`; `canonical-carry-compression`; `representative-lift-skew-product` | Attach physical lift rigidity, the exact gap-carry alphabet, and the quantized lift/cylinder skew product to the RT-R5 representative-transfer side rather than creating a detached carry family. |
| 4 | `mechanical-root-and-green-geometry` | 13 | `mechanical-root-bridge-geometry`; `reciprocal-cut-closure-geometry`; `green-floor-geometry`; `minimum-root-locking` | Fix the distinguished mechanical representative and its reciprocal, Green, plateau, and locking refinements. |
| 5 | `low-height-span-and-pin-geometry` | 5 | `low-height-localization` | Review the contracted low-height alphabet, span budget, incidence, and pin-localization stack against IA-R4--IA-R6. |
| 5 | `complexity-and-exclusion-arithmetic` | 9 | `prime-local-norm-arithmetic`; `quantitative-boundary-complexity`; `sparse-cap-complexity-exclusion`; `rank-zero-singleton-exclusion` | Keep prime-local norm gates, sparse repayment bounds, explicit linear-form imports, and singleton representative claims distinct until minimality is checked. |
| 5 | `cylinder-address-and-christoffel-geometry` | 15 | `first-loss-cylinder`; `contact-cut-completion`; `dual-rho-cylinder-address`; `mixed-radix-rho-cylinder-composition`; `christoffel-rho-cylinder-residual`; `cycle-facing-support-budget` | Assemble the exact binary/ternary address, completion, composition, residual, and conditional cycle-facing chain. |
| 5 | `sturmian-determinant-geometry` | 8 | `sturmian-wall-geometry`; `determinant-ray-geometry`; `determinant-ray-arrival`; `cf-small-determinant-classification`; `parent-anchor-endpoint-interface` | Assemble the Layer 1 wall, determinant-ray, continued-fraction arrival, and parent-anchor interface without importing Layer 2 conjectures. |
| 6 | `selector-and-terminal-arithmetic` | 12 | `parity-cylinder-shadow`; `selector-alignment-arithmetic`; `dyadic-deficit-arithmetic`; `centered-damage-localization`; `terminal-carry-dynamics`; `selector-reset-geometry`; `finite-terminal-certificate` | Separate exact digital addresses and arithmetic filters from local damage/reset geometry and the finite certificate. |
| 7 | `cycle-facing-low-entry-and-overflow` | 5 | `canonical-root-low-entry`; `canonical-root-lift-zero`; `terminal-overflow-geometry`; `ascent-weighted-overflow`; `global-carry-free-cycle-reduction` | Keep the selected-root cap and its overflow/loss consequences as a downstream cycle-facing specialization of representative transfer, not part of the abstract RT core. |
| 7 | `rt-closure-companions` | 2 | `legal-seam-dynamics`; `multiscale-repayment` | Attach RT-R11 and the proved RT-R15 core directly to the existing IA-R3/RT-R9--RT-R15 closure sequence as named companions. |
| 7 | `profile-run-and-endpoint-geometry` | 14 | `profile-green-response`; `profile-clearance-obstruction`; `two-arc-green-factorization`; `run-skeleton-minimum`; `ab-run-skeleton-bridge`; `endpoint-root-clearance` | Assemble the Layer 2 response, clearance, run-skeleton, and conditional endpoint-root results while leaving conjectural coding and row-uniform premises outside. |
| 8 | `cycle-facing-cylinder-localization` | 3 | `first-loss-cylinder-localization`; `partial-closure-budget` | Preserve the Hensel window, binary-to-ternary continuation cells, and prefix closure budget as a downstream cylinder family rather than treating them as RT seam statements. |
| 8 | `row-and-cycle-bounds` | 8 | `row-arithmetic-finite-bounds`; `external-cycle-length-bounds` | Separate direct AB/continued-fraction row bounds from externally imported cycle-length and verified-basin consequences. |
| 9 | `architectural-boundary-register` | 2 | `architectural-negative-boundaries` | Route CBR-R1 and CBR-C2 as separately citable negative results; do not manufacture a common positive theorem around them. |

The counts sum to 117. No empirical result, conjecture, historical-only result, or already absorbed corollary enters this map.

## Ten Attachment-Audit Passes

Every organization lane receives the same attachment and reciprocal-minimality audit. The dependency bands define ten ordered work passes:

1. Band 1 — affine-cycle foundation;
2. Band 2 — obstruction, carry classes, and representatives;
3. Band 3 — legal boundary/repayment/sheets together with the representative carry/lift lane;
4. Band 4 — mechanical-root and Green geometry;
5. Band 5 — the four parallel low-height, complexity, cylinder/Christoffel, and Sturmian/determinant lanes;
6. Band 6 — selector and terminal arithmetic;
7. Band 7A — representative-transfer consequences and direct RT closure companions;
8. Band 7B — profile, run-skeleton, and endpoint geometry;
9. Band 8 — downstream cylinder localization and row/cycle bounds; and
10. Band 9 — standalone architectural negative results.

For each pass, every independent result must be classified as an attachment to an existing IA/RT family, a result needing a natural decimal lemma in its owning source series, or a genuinely independent canonical family/standalone theorem. A repeated band is a separate audit lane, while the four parallel Band 5 clusters are reviewed together because none depends on another at the organization level.

Attachment means complete canonical compression. When an existing master theorem recovers a source result's full hypotheses and conclusion, the source result maps to that master code and receives no independent canonical number. Descriptive clauses and equation labels may preserve readability without creating `IA-Rk.x` results. A decimal result code is reserved for verified content that survives this full-statement subsumption test.

The audit therefore has three outcomes:

1. **Subsumed by the master:** the complete source theorem is a proved specialization, corollary, or equivalent clause of `IA-Rk`; no decimal result code is needed.
2. **Addressable family member:** the theorem shares the canonical object and logical family of `IA-Rk` but retains content not implied by the master; it receives a later `IA-Rk.x` code.
3. **Independent family or standalone theorem:** the theorem has a distinct canonical object, hypothesis architecture, or proof mechanism and cannot be placed coherently under an existing top-level family.

This preserves clean theorem addresses while minimizing only genuine top-level and theorem-level duplication.

## Next Family-Boundary Pass

For each cluster, the next pass must:

1. compare every retained statement with IA-R1--IA-R6 and identify complete attachment, partial overlap, or independence;
2. split a cluster wherever hypotheses, canonical objects, or proof mechanisms do not support one cohesive theorem family;
3. combine provisional families only when one common statement yields their complete results as direct children or corollaries;
4. rerun reciprocal minimality against natural decimal lemmas in the owning source series;
5. record the exact interfamily dependencies after the splits; and
6. leave the result codes unassigned.

Only after that pass fixes the complete unnumbered spine should the canonical IA symbol glossary be built.
