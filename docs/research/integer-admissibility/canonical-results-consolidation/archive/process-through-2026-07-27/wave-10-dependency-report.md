# IA Canonical Results Consolidation — Wave 10 Dependency Report

Date: 2026-07-24

Status: ten-label row-arithmetic, exact-certificate, and external
cycle-length audit complete; canonical families remain unnumbered

Wave 10 covers CB-R1--CB-R7 and CB-R9--CB-R11. CB-R8 was already audited in
Wave 5 as the finite positive-cycle exclusion used by the singleton
resultant chain.

## Dependency Closure

```mermaid
flowchart TD
    C1[CB-R1 one-count monotonicity] --> C8[Wave 5 CB-R8 cycle exclusion]
    C2[CB-R2 top-row AB placement] --> C3[CB-R3 direct AB envelope]
    AB[AB-R8 minimax] --> C3
    C4[CB-R4 one-sided approximation] --> C5[CB-R5 exact certificate]
    C3 --> C6[CB-R6 threshold inequality]
    C5 --> C6
    C2 --> C7[CB-R7 finite row-floor bound]
    C6 --> C7
    C7 --> C8
    C5 --> C9[CB-R9 exact certificate endpoint]
    S[Simons--de Weger import] --> C10[CB-R10 unconditional length bound]
    H[Hercher theorem] --> C11[CB-R11 combined length bound]
    B[Barina verified basin] --> C11
```

CB-R7 is unconditional within its exact finite certificate. CB-R8 adds the
imported $2^{71}$ basin to convert the floor bound into cycle exclusion.
CB-R11 likewise retains its Hercher--Barina imported verification premise.
CB-R10 is independent of verified-basin computation.

## Reciprocal Minimality And Family Affinity

The direct architecture forms the unnumbered
`family:row-arithmetic-finite-bounds`. Six statements remain independently
citable:

1. CB-R1: strict row monotonicity in one-count;
2. CB-R3: the direct AB analytic envelope;
3. CB-R5: the exact continued-fraction certificate;
4. CB-R6: the certified $2^{71}$ top-row threshold;
5. CB-R7: the unconditional finite row-floor theorem; and
6. CB-R9: the exact endpoint and negative boundary of this certificate.

CB-R2 is an elementary domain corollary. CB-R4 is the standard
continued-fraction reduction instantiated by CB-R5. Neither requires an
independent canonical code.

CB-R10 and CB-R11 form the separate
`family:external-cycle-length-bounds`. They cannot be absorbed into CB-R8:
CB-R10 is unconditional and uses a different linear-forms argument, while
CB-R11 is stronger numerically and uses the Hercher--Barina interface. Both
remain independently citable canonical results.

## Exact Boundary

- The AB envelope is controlled by a one-sided Diophantine gap and is not
  uniformly small over all rows.
- CB-R9 limits only the present direct-envelope certificate, not the true AB
  floor or every possible certificate.
- A finite row-floor bound becomes a cycle exclusion only after a verified
  basin is imported.
- CB-R10 and CB-R11 are imported cycle-length theorems, not consequences of
  the resonant-transfer framework.
- None of these results proves an all-length cycle exclusion.
