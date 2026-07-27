# IA Historical Family Register

Date: 2026-07-26

Status: initial semantic `IAH` organization complete; 47 addressable results in seven families; numeric `IAH-R*` labels deferred

This register implements the binary role decision for the completed 109-result family topology. A result is either:

- **live**, and therefore included in canonical symbol restructuring and later live `IA-R*` numbering; or
- **historical**, and therefore preserved here with its original source label and artifact-local notation.

Historical status changes research role, not truth status. Every listed result retains its exact proved, imported-proved, conditional-proved, or computer-assisted-proved scope from its source file. No source theorem is renumbered or superseded.

The machine-readable authority is [`canonical-family-topology.csv`](./canonical-family-topology.csv), with inherited child status in [`canonical-child-topology.csv`](./canonical-child-topology.csv).

## Historical Families

| Provisional IAH family key | Historical family | Results | Source labels |
|---|---|---:|---|
| `IAH:rho-cylinder-christoffel` | Mixed-radix rho cylinders and Christoffel residuals | 18 | CRF-R20, CRF-R23, CRF-R24, CRF-R28, SP-R1, SP-R5, CRF-R18, CRF-R22, CRF-R26, CRF-R30, CRF-F8, CRF-R19, CRF-R31, CRF-R33, WU-R16, WU-R17, WU-R18, CRF-R29 |
| `IAH:sturmian-determinant` | Sturmian determinant geometry | 9 | L1-R1, L1-R3, L1-R4, L2-R26, L1-R7, L1-R9, L1-R10, L1-R11, L1-R12 |
| `IAH:centered-damage-reset` | Centered-damage and reset geometry | 3 | SP-R12, SP-R36, SP-R37 |
| `IAH:run-skeleton-endpoint-clearance` | Run-skeleton and endpoint-clearance geometry | 8 | L2-R19, L2-R22, L2-R24, L2-R29, L2-R30, L2-R31, L2-R32, L2-R33 |
| `IAH:selector-terminal-arithmetic` | Selector and terminal arithmetic | 7 | SP-R17, SP-R20, SP-R22, SP-R13, SP-R26, SP-R27, SP-R29 |
| `IAH:universal-loss-counterfamily` | Universal-loss counterfamily | 1 | CBR-R1 |
| `IAH:span-pin-counterexample-certificate` | Span-pin counterexample certificate | 1 | CBR-C2 |

The family counts sum to

```math
18+9+3+8+7+1+1=47.
```

## Role Boundary

These families are excluded from:

- the canonical symbol glossary;
- further symbol-collision normalization;
- live display-equation migration;
- live `IA-R*` numbering; and
- the live theorem dependency graph.

Their existing notation remains a historical artifact local to the governing source files. Provenance and source links remain available through [`canonical-provenance-crosswalk.md`](./canonical-provenance-crosswalk.md) and [`../ia-historical-result-reference.md`](../ia-historical-result-reference.md).

A complete family may return to live status later if a new proved theorem imports it into a meaningful row-exclusion or row-conditioning chain. Such a return requires an explicit role change in the family topology; it does not require reconstructing or renumbering the preserved source results.

## Live Complement

The complementary live set contains 62 addressable results in nine nodes:

- closed IA-R1--IA-R6;
- direct AB row-floor bounds;
- boundary complexity and exclusion; and
- the external positive-cycle length bound.

Symbol restructuring continues only on that live complement.
