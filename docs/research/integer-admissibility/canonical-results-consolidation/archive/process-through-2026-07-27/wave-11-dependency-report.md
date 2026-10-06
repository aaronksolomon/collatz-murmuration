# IA Canonical Results Consolidation — Wave 11 Dependency Report

Date: 2026-07-24

Status: ten-label reciprocal-band and local-norm audit complete; canonical
families remain unnumbered

Wave 11 covers RBN-R1--RBN-R6, RBN-R11, and RBN-R12a--RBN-R12c. RBN-R7 and
RBN-R12d were audited in the pilot, while RBN-R8--RBN-R10 were audited in
Wave 6.

## Dependency Closure

```mermaid
flowchart TD
    AB[AB mechanical floor] --> R1[RBN-R1 reciprocal-cut band]
    R1 --> R2[RBN-R2 positive closure measure]
    K[Knight congruences] --> R3[RBN-R3 tame norm decomposition]
    K --> R5[RBN-R5 diagonal/off-diagonal split]
    R3 --> R5
    R5 --> R4[RBN-R4 clean-killer corollary]
    K --> R6[RBN-R6 row-gate vacuity]
    R7[Pilot RBN-R7 integral repayment] --> R12A[RBN-R12a folded two-wall quotient]
    R7 --> R12B[RBN-R12b reciprocal representatives]
    R12B --> R12C[RBN-R12c exact two-cap exclusion]
    R9[Wave 6 RBN-R9 sparse-circuit inequality] --> R11[RBN-R11 endpoint cost]
    CRF[CRF-R50 endpoint relation] --> R11
```

RBN-R3 supplies the tame valuation decomposition used by RBN-R5, but RBN-R5's
common-factor and diagonal/off-diagonal assertions hold at every modulus
prime. RBN-R11's endpoint compression and exact coefficient valuations do
not require the unit hypothesis; only its RBN-R9 cost conclusion does.

## Reciprocal Minimality And Family Affinity

Two all-root geometric statements form
`family:reciprocal-cut-closure-geometry`:

1. RBN-R1 retains the phasewise orbit bound, complementary least-cylinder
   identities, and asymptotic reciprocal-cut band.
2. RBN-R2 retains the nonnegative closure measure and its exact cyclic window
   identities.

The prime-local statements form `family:prime-local-norm-arithmetic`.
RBN-R3, RBN-R5, and the RBN-R6 negative boundary remain independently
citable. RBN-R4 does not: RBN-R5.4 gives its exact common-factor criterion,
and the least-factor-degree implication is immediate from that criterion.
RBN-R6 is not a contradiction of the cap-specific criterion; it proves only
that the unmodified row-wide least-factor gate is vacuous at every modulus
prime.

RBN-R11 joins the existing `family:sparse-cap-complexity-exclusion`. Its
plateau-endpoint compression and exact $3$-adic jump formula survive
independently of the RBN-R9 inequality they feed.

RBN-R12a attaches to `family:integral-repayment` because it is an exact
folded realization of RBN-R7 with additional two-wall Smith and sign data.
RBN-R12b and RBN-R12c form
`family:reciprocal-repayment-representatives`. The former supplies general
positive reciprocal representatives and norm transformations. The latter is
retained—not marked as a mere corollary—because its exact cyclotomic
resultant computation and uniform legal-domain exclusion are additional
verified content not supplied by RBN-R12b or the large-row RBN-R10 theorem.

Thus nine of the ten reviewed statements require independent canonical
coverage. No new canonical number is reserved.

## Exact Boundary

- RBN-R1--RBN-R2 apply to hypothetical positive integer cycles; they do not
  turn arbitrary transfer solutions into legal orbit representatives.
- RBN-R3's norm-depth decomposition is tame. RBN-R5's common-factor split is
  all-prime, but its degree and valuation budgets remain tame.
- RBN-R6 blocks only the unmodified least-factor-degree row gate. A
  cap-specific clean killer or a criterion with the distinguished factor
  removed remains possible.
- RBN-R11 gives a cost theorem only when every nonzero compressed endpoint
  coefficient is a $3$-adic unit.
- RBN-R12a--RBN-R12c do not supply a reduction of all legal caps to the
  displayed folded or reciprocal representatives.
- None of these statements proves an all-length or all-cap cycle exclusion.
