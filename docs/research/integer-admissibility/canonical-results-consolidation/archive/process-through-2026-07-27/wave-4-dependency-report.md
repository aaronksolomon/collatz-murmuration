# IA Canonical Results Consolidation — Wave 4 Dependency Report

Date: 2026-07-23

Status: three-label disposition and four-result noncoprime CRF dependency
audit complete; canonical IA-R3 absorption complete

This wave covers the remaining explicitly noncoprime CRF results:
CRF-R42, CRF-R46, CRF-R49, and CRF-R53. CRF-R48 was admitted in the pilot and
is a dependency rather than a new disposition. CRF-R49 also already has a
pilot disposition, retained there pending CRF-R46; Wave 4 closes that
dependency without creating a duplicate disposition row. The authoritative
new Wave 4 rows are therefore CRF-R42, CRF-R46, and CRF-R53.

## Dependency Closure

```mermaid
flowchart TD
    R46[CRF-R46 universal cofactor gate] --> R42[CRF-R42 singleton exclusion]
    R48[CRF-R48 block loss and Fourier decomposition] --> R49[CRF-R49 repeated-background exclusion]
    R46 --> R49
    R48 --> R53[CRF-R53 cyclotomic component gates]
    IAR3[IA-R3 noncoprime sheets] --> R46
    IAR3 --> R48
```

All dependencies are already proved and admitted. No empirical result enters
the chain.

## Reciprocal Minimality

No new `IA-R*` family is justified. These results all refine IA-R3's existing
noncoprime sheet object:

- CRF-R46 adds the universal legal-bridge cofactor gate outside the more
  structured CRF-R48 concatenated-block domain.
- CRF-R42 is its exact singleton discharge.
- CRF-R49 combines CRF-R46 and CRF-R48 to exclude identical unit-cell defects
  on every nonempty proper subset of repeated backgrounds.
- CRF-R53 decomposes the CRF-R48 Fourier gate into exact cyclotomic resultant
  conditions and a two-defect scalar condition.

No additional decimal source connector is needed; every implication is
proved inside CRF-R42, CRF-R46, CRF-R49, or CRF-R53.

## Exact Boundary

CRF-R46 is a necessary cofactor gate, not full admissibility. CRF-R53 is a
necessary gate architecture, not a general multi-defect exclusion. A zero
component resultant records an exact cyclotomic cancellation pattern, and a
nonzero divisible resultant may still survive. CRF-R49 requires one common
unit-cell increment and a proper subset of blocks; changing every block only
changes the repeated background.
