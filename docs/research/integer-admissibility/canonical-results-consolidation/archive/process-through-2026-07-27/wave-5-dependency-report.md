# IA Canonical Results Consolidation — Wave 5 Dependency Report

Date: 2026-07-23

Status: eighteen-label rank-zero and singleton exclusion audit complete;
unnumbered canonical-family drafting pending

Wave 5 closes the rank-zero and complete singleton-exclusion chain. It
contains AB-R5--AB-R8, CC-R11, CB-R8, CRF-F5--CRF-F7, CRF-R34,
CRF-R37--CRF-R41, and CRF-R43--CRF-R45. The already admitted IA-R3.30
(CRF-R42) supplies the noncoprime singleton branch.

## Dependency Closure

```mermaid
flowchart TD
    AB[AB-R5--AB-R8] --> F5[CRF-F5]
    F5 --> F7[CRF-F7 zero bridge]
    F6[CRF-F6 primitivity] --> F7
    K[Imported Knight theorems] --> F7
    K --> R37[CRF-R37 reverse-root residual]
    R34[CRF-R34 cyclic singleton response] --> R37
    R37 --> R38[CRF-R38 Knight polynomial]
    R38 --> R39[CRF-R39 short-side polynomial]
    R38 --> R40[CRF-R40 delta-one exclusion]
    R38 --> R41[CRF-R41 resultants]
    R39 --> R41
    R41 --> R43[CRF-R43 nonzero bounded resultants]
    CC11[CC-R11 denominator lower bound] --> R44[CRF-R44 coprime exclusion]
    R43 --> R44
    CB8[CB-R8 finite front] --> R44
    R44 --> R45[CRF-R45 all-row singleton exclusion]
    IAR330[IA-R3.30 noncoprime singleton exclusion] --> R45
```

The Barina verification below $2^{71}$ remains an explicit imported premise
of CB-R8 and CRF-R44--CRF-R45. No empirical repository result is used as a
theorem dependency.

## Reciprocal Minimality

Wave 5 justifies a new canonical family. IA-R1--IA-R6
provide obstruction, bridge geometry, repayment, positive circuits,
low-height localization, and chord arithmetic, but none implies either the
rank-zero exclusion or the complete singleton exclusion. The missing content
is not a natural decimal connector: it is the distinct Knight
one-defect-to-resultant architecture plus a finite-front discharge.

AB-R5--AB-R8, CC-R11, CB-R8, and the imported Knight theorems remain named
foundations rather than being relabeled as IA results. The eventual canonical
family should compress
CRF-F5--CRF-F7 and CRF-R34/CRF-R37--CRF-R45 into:

1. a rank-zero exclusion;
2. a coprime singleton polynomial/resultant chain with exact constants;
3. the conditional complete coprime singleton exclusion; and
4. the all-row singleton corollary using IA-R3.30.

No result number is reserved at this stage. The family carries the semantic
token `family:rank-zero-singleton-exclusion` until the complete theoretical
map is clustered and ordered.

## Exact Boundary

CRF-R37--CRF-R39 and CRF-R41 are necessary filters, not exclusions.
CRF-R40 excludes only $\delta=1$. CRF-R44 and CRF-R45 depend on the imported
$2^{71}$ verified basin; their status must not be upgraded to unconditional.
Nothing in this wave excludes bridges of rank at least two.
