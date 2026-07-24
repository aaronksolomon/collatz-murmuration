# IA Canonical Results Consolidation — Wave 8 Dependency Report

Date: 2026-07-24

Status: twenty-one-label affine-cycle, denominator, and cyclic-lattice audit
complete; canonical foundation family remains unnumbered

Wave 8 covers CC-R1--CC-R10, ML-R1--ML-R8, and CRF-F1--CRF-F3. It separates
the live Collatz affine-cycle foundation from duplicate gap-word and
cyclic-lattice realizations and from valid generalized or combinatorial
results that have no surviving role in the IA dependency spine.

## Dependency Closure

```mermaid
flowchart TD
    C1[CC-R1 affine composition] --> C2[CC-R2 root recurrence]
    C1 --> C3[CC-R3 unique rational cycle]
    C3 --> C4[CC-R4 reduced denominator]
    C2 --> C5[CC-R5 integer criterion]
    C4 --> C5
    C1 --> C6[CC-R6 sign]
    C3 --> C7[CC-R7 primitive-necklace reduction]
    C2 --> C8[CC-R8 cyclic linear system]
    C5 --> C8
    C8 --> M1[ML-R1 determinant]
    M2[ML-R2 cofactor form] --> M3[ML-R3 unit penultimate divisor]
    M1 --> M4[ML-R4 cyclic SNF]
    M3 --> M4
    C5 --> M5[ML-R5 lattice obstruction]
    M4 --> M5
    M4 --> M6[ML-R6 cokernel character]
    C3 --> F1[CRF-F1 rational-cycle import]
    C5 --> F2[CRF-F2 gap-root criterion]
    M4 --> F3[CRF-F3 SNF import]
```

CC-R9's primitive rational-necklace count and CC-R10's weaker effective
denominator bound are not dependencies of this graph. ML-R7--ML-R8 concern
general odd-$m$, odd-$d$ maps rather than the active Collatz specialization.

## Reciprocal Minimality And Canonical Compression

The live scalar foundation is the unnumbered
`family:affine-cycle-foundations`. Three statements remain independently
citable:

1. CC-R1: exact affine numerator composition;
2. CC-R3: unique rational cycle for each parity word; and
3. CC-R5: the complete one-root integer-cycle criterion.

CC-R2, CC-R4, CC-R6--CC-R8, ML-R1--ML-R3, ML-R5, and CRF-F1--CRF-F2 are
direct consequences or coordinate realizations of those three statements.
ML-R4, ML-R6, and CRF-F3 are absorbed equivalent realizations of IA-R1's
single cyclic obstruction quotient and scalar character. No source-series
connector is needed: every implication is already explicit in the displayed
source proofs.

This family must precede transfer, bridge, repayment, and exclusion families
in the eventual dependency-ordered canonical numbering. It is not redundant
with IA-R1: IA-R1 begins with the transfer-circuit obstruction class, whereas
CC-R1, CC-R3, and CC-R5 define the underlying parity-word fixed point and the
meaning of integer admissibility.

## Historical Routing

Four verified results retain their original codes outside the live canonical
set:

- CC-R9 counts primitive rational parity necklaces but imposes no integer
  restriction.
- CC-R10 is a non-explicit effective denominator bound superseded on the
  positive-$D$ IA domain by the explicit CC-R11 import.
- ML-R7 and ML-R8 are exact generalized $mx+d$ criteria outside the active
  Collatz dependency graph.

These statements remain proved in `cycle-bounds-results.md` and indexed in
the repository theory-result index.

## Exact Boundary

- The scalar criterion $D\mid\rho$ is an equivalence for integer
  realizability, not a proof that nontrivial residues are nonzero.
- Smith normal form proves that the obstruction is one-dimensional; it does
  not strengthen the scalar obstruction.
- Rational-necklace counts do not count integer cycles.
- Denominator lower bounds do not by themselves exclude divisibility.
- Nothing in this wave supplies canonical rooting, legal-bridge geometry, or
  a nonattainment theorem.
