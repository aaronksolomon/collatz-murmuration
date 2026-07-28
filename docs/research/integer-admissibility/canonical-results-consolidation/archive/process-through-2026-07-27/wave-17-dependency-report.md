# IA Canonical Results Consolidation — Wave 17 Dependency Report

Date: 2026-07-24

Status: seven-label dual and mixed-radix $\rho$-cylinder audit complete;
canonical families remain unnumbered

Wave 17 covers CRF-R20--CRF-R26.

## Dependency Closure

```mermaid
flowchart TD
    S[Mechanical suffix cuts] --> R20[CRF-R20 dual address]
    R20 --> R21[CRF-R21 zero-carry interval]
    R20 --> R22[CRF-R22 cross-radix pin]
    R21 --> R22
    R20 --> R23[CRF-R23 precision boundary]
    A[Affine word concatenation] --> R24[CRF-R24 cylinder composition]
    R24 --> R25[CRF-R25 no-lift factorization]
    C[CRF-R18--R19 contact completion] --> R26[CRF-R26 cross determinant]
    R25 --> R26
```

## Reciprocal Minimality And Family Affinity

CRF-R20--CRF-R23 form `family:dual-rho-cylinder-address`. CRF-R20 retains
the full binary-entrance/ternary-endpoint address and exact block recurrence.
CRF-R21 is the direct nonnegative-digit corollary that turns cap validity
into a zero-carry interval. CRF-R22 independently retains the exact
cross-radix singleton produced when ternary modulus domination meets the
binary range. CRF-R23 is a proved architectural boundary: the direct
backward recurrence requires full remaining ternary precision, without
claiming a lower bound for other representations.

CRF-R24--CRF-R26 form `family:mixed-radix-rho-cylinder-composition`.
CRF-R24 is the general cylinder-pair composition law. CRF-R25 is its complete
no-lift corollary under strict radix domination. CRF-R26 independently
retains the cycle-facing cross-determinant prefix completion and transfers
the contact-cut valuation, support, parity, and prefix tests to that forced
numerator.

Five of the seven reviewed statements require independent canonical
coverage: CRF-R20, CRF-R22--CRF-R24, and CRF-R26. No new canonical number is
reserved.

## Exact Boundary

- CRF-R21 requires cap validity and may produce an empty interval.
- CRF-R22 requires strict ternary-modulus domination.
- CRF-R23 constrains only direct modular evaluation of CRF-R20.
- CRF-R25 requires both a zero ternary quotient and strict radix domination.
- CRF-R26 assumes the cap-valid no-lift factorization and cyclic prefix
  closure; it does not prove that such a factorization occurs.
- No result yet excludes the residual standard-pair chain.
