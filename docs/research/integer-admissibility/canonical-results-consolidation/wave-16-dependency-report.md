# IA Canonical Results Consolidation — Wave 16 Dependency Report

Date: 2026-07-24

Status: six-label first-loss and contact-cylinder audit complete; canonical
families remain unnumbered

Wave 16 covers CRF-R14--CRF-R19.

## Dependency Closure

```mermaid
flowchart TD
    L[Canonical rooted loss] --> R14[CRF-R14 total-loss split]
    R14 --> R15[CRF-R15 verified-basin wall]
    L --> R16[CRF-R16 first-defect valuation]
    B[CRF-R4 arithmetic band] --> R17[CRF-R17 dyadic cylinder]
    R16 --> R17
    C[Affine contact cut and suffix residue] --> R18[CRF-R18 unique completion]
    R16 --> R19[CRF-R19 local valuation]
    R18 --> R19
```

## Reciprocal Minimality And Family Affinity

CRF-R14--CRF-R15 form `family:root-competition-wall`. CRF-R14 is the exact
add-and-subtract decomposition of total loss, and CRF-R15 is its immediate
cycle-facing consequence after importing the verified $2^{71}$ basin. They
remain proof-surface corollaries rather than independently coded results.

CRF-R16--CRF-R17 form `family:first-loss-cylinder`. CRF-R16 retains the
universal first-defect valuation without a support or token-rank hypothesis.
CRF-R17 combines that valuation with the exact arithmetic band to select the
proper lift and pin an integer candidate to the mechanical dyadic prefix
cylinder. Both are independently reusable.

CRF-R18--CRF-R19 form `family:contact-cut-completion`. CRF-R18 retains the
unique prefix completion forced by a pinned suffix. CRF-R19 transfers the
first-defect valuation to the cut numerator and adds quantitative
support-rank reduction. Neither is subsumed by the abstract RT boundary
equation because each preserves the canonical cut, suffix residue, and
positive bridge representative.

Four of the six reviewed statements require independent canonical coverage:
CRF-R16--CRF-R19. No new canonical number is reserved.

## Exact Boundary

- CRF-R15 depends on the imported verified-basin statement.
- CRF-R17 pins a residue class but supplies no lower bound for its least
  nonnegative representative.
- CRF-R18 assumes a bridge has returned permanently to zero at the stated
  contact cut and assumes integer-cycle closure through the suffix.
- CRF-R19 reduces support rank only after the CRF-R18 contact cut is
  available.
- No result forces a contact cut or closes the remaining high-rank bridge
  population.
