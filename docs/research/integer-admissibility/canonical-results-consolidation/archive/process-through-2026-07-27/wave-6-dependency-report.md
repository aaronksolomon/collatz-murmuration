# IA Canonical Results Consolidation — Wave 6 Dependency Report

Date: 2026-07-24

Status: six-label sparse-cap, quantitative-complexity, and higher-rank
exclusion audit complete; canonical family remains unnumbered

Wave 6 covers CRF-R51, CRF-R52, CRF-R54, and RBN-R8--RBN-R10. This is the
dependency-closed sparse-cap population: the exact legal height-one cap
language, its resultant gates, the general sparse repayment-span inequality,
the explicit row-uniform complexity comparison, and the complete one- and
two-Knight-interval exclusions.

## Dependency Closure

```mermaid
flowchart TD
    P[IA-R2 / CRF-R47 / CRF-R50] --> C51[CRF-R51 legal sparse caps]
    R7[RBN-R7 integral repayment] --> R8[RBN-R8 sparse repayment span]
    L[Imported Laurent and Gouillon bounds] --> R9[RBN-R9 row-uniform inequality]
    R8 --> R9
    C51 --> C54[CRF-R54 resultant and Mahler gates]
    C51 --> C52[CRF-R52 one-interval exclusion]
    W5[Wave 5 CRF-R44 and CB-R8] --> C52
    C51 --> R10[RBN-R10 two-interval exclusion]
    R9 --> R10
    H[Hercher and Barina imports] --> R10
```

No empirical repository result is a theorem dependency. CRF-R52 and the
hypothetical-cycle specialization of RBN-R10 retain their imported verified
basin hypotheses. RBN-R10's $u\ge15{,}430$ positive-$D$ row threshold is
unconditional within its declared coprime two-cap domain.

## Reciprocal Minimality And Family Affinity

The six statements form one cohesive candidate family,
`family:sparse-cap-complexity-exclusion`, but the family is not assigned a
number before full theoretical clustering.

CRF-R51, CRF-R52, CRF-R54, and RBN-R10 are direct members of that family:
cap encoding, general resultant gates, one-interval exclusion, and
two-interval/large-cycle consequences. RBN-R8 and RBN-R9 remain independently
citable within the same family because their complete statements apply to
general sparse unit-coefficient repayment circuits, not merely CRF-R51
height-one caps. They therefore enter the flat promotion queue with explicit
dependencies rather than receiving provisional top-level numbers.

The existing IA-R2 endpoint derivative does not subsume CRF-R51's exact
legal subset construction or monic signed polynomial. IA-R4's interval hull
does not imply the integral repayment-span or two-logarithm complexity
bounds. Wave 5's singleton resultant chain does not imply the arbitrary
low-rank-cap Mahler gate. No natural missing lemma in one source series would
make all six complete corollaries of IA-R1--IA-R6.

## Exact Boundary

- RBN-R8 and RBN-R9 require coefficientwise unit hypotheses, which are
  stronger than primitive content.
- CRF-R54 is a necessary resultant/size gate, not a general cap exclusion.
- CRF-R52 is coprime and one-interval only.
- RBN-R10 is coprime and two-interval only; its unconditional threshold and
  imported-basin cycle specialization must remain separate.
- None of these results excludes arbitrary interval count, higher bridge
  height, noncoprime cap families, or general high-rank legal bridges.
