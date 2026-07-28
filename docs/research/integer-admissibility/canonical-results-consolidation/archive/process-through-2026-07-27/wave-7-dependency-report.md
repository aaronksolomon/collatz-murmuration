# IA Canonical Results Consolidation — Wave 7 Dependency Report

Date: 2026-07-24

Status: fourteen-label Green-floor and exact finite-diagnostic audit complete;
canonical family remains unnumbered

Wave 7 covers CRF-R36, WFE-W1--WFE-W10, CRF-C1--CRF-C2, and CBR-C1. The
eleven symbolic results form one dependency-closed Green-floor family. The
three exact censuses are verified finite results but are now
historical/diagnostic only: their source files explicitly limit them to
implementation or finite-template audits, and no live theorem depends on
their observations.

## Dependency Closure

```mermaid
flowchart TD
    G35[IA-R2 / CRF-R35] --> G36[CRF-R36 Green partition]
    G36 --> W1[WFE-W1 dyadic ceiling]
    G36 --> W8[WFE-W8 exact Green measure]
    W8 --> W9[WFE-W9 weighted localization]
    W2[WFE-W2 layer-cake identity] --> W6[WFE-W6 low-contact ceiling]
    W8 --> W6
    W5[WFE-W5 general block formula and ceiling] --> W3[WFE-W3 exact two-block floor]
    W5 --> W4[WFE-W4 two-block ceiling]
    W5 --> W7[WFE-W7 clumped endpoint]
    W8 --> W10[WFE-W10 block-to-dyadic bridge]
    W5 --> W10
```

WFE-W8 wholly strengthens WFE-W1's convenient row coefficient while
retaining its exact canonical-root floor comparison. WFE-W4 is the $k=2$
ceiling in WFE-W5. The exact block-boundary formula proved inside WFE-W5
specializes to WFE-W3 at $k=2$ and WFE-W7 at $k=1$. WFE-W6 is the direct
low-contact consequence of WFE-W2 and the strengthened WFE-W8 ceiling.

No empirical-results label enters this graph. The finite catalogs associated
with WFE-W7 remain deferred to empirical Pass 2.

## Reciprocal Minimality And Family Affinity

The symbolic population forms the cohesive unnumbered
`family:green-floor-geometry`. Five complete statements remain independently
citable within it:

1. CRF-R36: positive Green-column partition and singleton response bounds;
2. WFE-W5: arbitrary cyclic block formula and block-count ceiling;
3. WFE-W8: exact canonical Green measure and sharpened dyadic ceiling;
4. WFE-W9: two-sided weighted low-height localization; and
5. WFE-W10: exact block-to-dyadic compression.

WFE-W1--WFE-W4, WFE-W6, and WFE-W7 are complete corollaries of those five
members and require no independent canonical result code. This uses only
identities already proved in the WFE source series; no new connector lemma is
needed.

IA-R2 contains the Green equation and laminar coarea identity but not the
probability partition, canonical atom bounds, block-root selection, weighted
contact converse, or block-to-dyadic comparison. Those five statements
therefore cannot be reduced to notation changes or consolidation glue.

## Historical Routing

CRF-C1, CRF-C2, and CBR-C1 retain their original codes in
`../ia-historical-result-reference.md`. They remain exact, reproducible
finite results in their source files and theory index, but they are not live
canonical theorem dependencies:

- CRF-C1 is a low-order implementation and bridge-reconstruction audit.
- CRF-C2 records finite template frequencies and a bounded singleton
  minimizer pattern later overtaken by the complete symbolic singleton chain.
- CBR-C1 verifies several interfaces on a domain containing no nonzero
  admissible record, so its admissibility implications receive no nonvacuous
  test.

## Exact Boundary

- Green-floor ceilings are Archimedean necessary filters, not modular
  exclusions.
- Every finite-basin conclusion retains its displayed predicate involving
  $m_A$, $\Lambda_{n,u}$, or the basin threshold.
- Fixed or sublinear block count does not cover growing-block families.
- Weighted low-contact localization does not determine contact arrangement.
- Nothing in this wave proves general high-rank closure or global cycle
  exclusion.
