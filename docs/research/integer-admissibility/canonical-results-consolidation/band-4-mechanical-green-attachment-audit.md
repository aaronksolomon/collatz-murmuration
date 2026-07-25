# IA Independent Results — Band 4 Mechanical-Root And Green Attachment Audit

Date: 2026-07-24

Status: complete; one definitional result absorbed into IA-R2 scope; twelve results retained as addressable IA-R2 members; no new top-level family admitted

This audit covers reciprocal cuts, mechanical rooting, canonical rooted loss, minimum-root locking, Green response, low-rank interval syndromes, block-count ceilings, weighted localization, and plateau compression. Every theorem uses the canonical representative or its Green/physical profile, so IA-R2 is the natural top-level family. Family fit alone does not imply theorem subsumption.

## Definitional Compression

CRF-F4 fixes the canonical AB-floor root: root the centered gap walk at a cyclic maximum, then break a maximum plateau tie by minimizing the rooted numerator. This is canonical representative definition and scope, not a logically separate theorem in the consolidated framework.

CRF-F4 therefore moves into IA-R2's definitions and requires no `IA-R2.x` result code. Its source label remains in provenance. The coprime uniqueness theorem CRF-R6a is not definitional and remains addressable.

## Canonical Root And Physical Profile

| Result | Surviving content | Decision |
|---|---|---|
| CRF-R6a | Unique maximum-walk odd rooting on coprime rows. | Retain as an addressable IA-R2 decimal result. |
| CRF-R5 | Injectivity of canonical rooted AB loss as a lossless coordinate. | Retain as an addressable IA-R2 decimal result. |
| WU-R8 | Exact and gcd-sensitive thresholds forcing the physical minimum root into the canonical channel. | Retain as an addressable IA-R2 decimal result. |
| RBN-R1 | All-root orbit bound and reciprocal least-cylinder identities across a macroscopic cut band. | Retain as an addressable IA-R2 decimal result. |
| RBN-R2 | Positive phasewise closure measure and exact complement, mean, and sliding-window identities. | Retain as an addressable IA-R2 decimal result. |

These results share the canonical representative interface but none is implied by the root definition or IA-R2's abstract transfer equation.

## Rooted-Loss And Low-Rank Geometry

| Result | Surviving content | Decision |
|---|---|---|
| CRF-R10 | Two-sided mechanical scale, normalized wall depth, and arithmetic-band support law. | Retain as an addressable IA-R2 decimal result. |
| CRF-R11 | Complete legal rank-one and rank-two interval classification with exact loss congruences. | Retain as an addressable IA-R2 decimal result. |
| WFE-W5 | Rotation-invariant $k$-run numerator/floor ceiling from cyclic product balancing. | Retain as an addressable IA-R2 decimal result. |

WFE-W5 is not merely the rank-two case of CRF-R11: it treats arbitrary cyclic run count and selects a favorable root by a separate multiplicative-balancing argument.

## Green Geometry And Localization

| Result | Surviving content | Decision |
|---|---|---|
| CRF-R36 | Positive Green-column probability partition and singleton relative-floor formulas. | Retain as an addressable IA-R2 decimal result. |
| WFE-W8 | Exact canonical-root Green measure and sharpened gcd-sensitive atom ceiling for general legal bridges. | Retain as an addressable IA-R2 decimal result. |
| WFE-W9 | Exact weighted layer-cake identity, forward ceiling, converse contact-mass localization, and finite-row largest-atom refinement. | Retain as an addressable IA-R2 decimal result. |
| WFE-W10 | Exact plateau compression connecting block count to weighted and unweighted dyadic bridge mass. | Retain as an addressable IA-R2 decimal result. |

WFE-W8 is proved using CRF-R36, but it does not subsume CRF-R36's probability partition or singleton response formulas. Conversely, CRF-R36 does not supply WFE-W8's general bridge ceiling or gcd-sensitive atom bound. WFE-W9 and WFE-W10 add distinct two-sided localization and plateau identities. The four results therefore remain separately addressable inside one Green family.

## Dependency Shape

```mermaid
flowchart TD
    D[IA-R2 canonical-root definitions]
    U[CRF-R6a coprime root uniqueness]
    I[CRF-R5 loss injectivity]
    L[WU-R8 minimum-root locking]
    P[RBN-R1 reciprocal cuts]
    C[RBN-R2 closure measure]
    S[CRF-R10 scale and band depth]
    T[CRF-R11 interval syndromes]
    B[WFE-W5 block-count ceiling]
    G[CRF-R36 Green partition]
    E[WFE-W8 exact Green measure]
    H[WFE-W9 weighted localization]
    K[WFE-W10 plateau compression]

    D --> U
    D --> I
    D --> L
    D --> P
    P --> C
    D --> S
    D --> T
    D --> B
    D --> G
    G --> E
    E --> H
    B --> K
    E --> K
```

The arrows are dependencies, not subsumption claims.

## Reciprocal-Minimality Decision

Band 4 needs no new top-level family: all surviving theorems concern the canonical representative, its rooted loss, its physical reciprocal cuts, or its Green response and belong coherently under IA-R2. CRF-F4 alone is absorbed as definitional scope. The remaining twelve results retain later `IA-R2.x` addresses.

After Bands 1--4, six of the first 34 audited candidates have left the independent-code queue, 28 remain addressable family results, and 83 members of the initial 117-result queue remain unaudited.
