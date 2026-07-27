# IA Canonical Live Layout And Numbering Proposal

Date: 2026-07-26

Status: accepted live-family layout and uniform decimal numbering policy; exact 62-row numbering map generated and verified

## Numbering Model

The live canonical presentation uses one file per family and reserves every bare `IA-Rk` code for the family namespace. Every addressed result has the uniform form `IA-Rk.q`, including the distinguished `.0` member:

1. `IA-R1.0`--`IA-R6.0` are the six existing proved master results;
2. `IA-R7.0` and `IA-R8.0` are the foundational first results of their cohesive families; and
3. `IA-R9.0` is the genuinely standalone imported theorem.

No umbrella theorem is invented for `IA-R7` or `IA-R8`; their `.0` members are actual retained results. The standalone external bound receives `.0` for address-shape consistency, not because it has dependent children.

The established `IA-Rk.x` display tags are retained as citable result components. Repository usage shows that `R` tags label equalities, inequalities, recurrences, congruences, structural identities, and other theorem components; they are not a separate equation-only namespace. Newly promoted results therefore continue after each family's highest occupied integer suffix rather than reusing or relabeling existing codes. Alphabetic refinements such as `IA-R2.10a` remain attached to their integer parent and do not consume a new integer slot.

## Family Layout

| Family | File | `.0` result | Promotion-queue results | Dependency position |
|---|---|---|---:|---|
| `IA-R1` — Cyclic transfer and obstruction | `ia-r1-cyclic-transfer-and-obstruction-results.md` | `IA-R1.0`, existing proved master | 2 | Foundation |
| `IA-R2` — Legal transfer, boundary, and Green geometry | `ia-r2-legal-transfer-boundary-and-green-results.md` | `IA-R2.0`, existing proved master | 32 | Depends on `IA-R1` |
| `IA-R3` — Integral repayment and noncoprime sheets | `ia-r3-integral-repayment-and-sheets-results.md` | `IA-R3.0`, existing proved master | 9 | Depends on `IA-R2` |
| `IA-R4` — Positive circuits and finite pin descent | `ia-r4-positive-circuits-and-pin-descent-results.md` | `IA-R4.0`, existing proved master | 0 | Depends on `IA-R1` |
| `IA-R5` — Low-height span circuits and closest-row localization | `ia-r5-low-height-span-and-localization-results.md` | `IA-R5.0`, existing proved master | 5 | Depends on `IA-R3`, `IA-R4` |
| `IA-R6` — Chord resonance and prime-depth span obstruction | `ia-r6-chord-resonance-and-prime-depth-results.md` | `IA-R6.0`, existing proved master | 3 | Depends on `IA-R5` |
| `IA-R7` — Direct row-floor bounds | `ia-r7-direct-row-floor-bounds-results.md` | `IA-R7.0`, foundational monotonicity result | 5 | Depends on `IA-R1` |
| `IA-R8` — Boundary complexity and exclusion | `ia-r8-boundary-complexity-and-exclusion-results.md` | `IA-R8.0`, foundational complexity result | 5 | Depends on `IA-R3` |
| `IA-R9` — External positive-cycle length bound | `ia-r9-external-cycle-length-bound-results.md` | `IA-R9.0`, standalone imported result | 1 | Independent |

The family order preserves the closed `IA-R1`--`IA-R6` block and then follows the induced live order of the completed topology. The independent external theorem is placed last so it remains visibly outside the internal transfer dependency chain.

## Accepted New-Family Result Codes

### `IA-R7` — Direct Row-Floor Bounds

| Canonical code | Source result | Canonical role |
|---|---|---|
| `IA-R7.0` | `CB-R1` | Strict one-count monotonicity at fixed row length |
| `IA-R7.1` | `CB-R3` | Direct row-uniform AB analytic envelope |
| `IA-R7.2` | `CB-R5` | Exact rational continued-fraction certificate |
| `IA-R7.3` | `CB-R7` | Exact finite top-row floor theorem |
| `IA-R7.4` | `CB-R9` | Next-semiconvergent endpoint and present-method boundary |

This order proceeds from the row reduction, through the analytic and exact-certificate machinery, to the finite theorem and its exact limitation.

### `IA-R8` — Boundary Complexity And Exclusion

| Canonical code | Source result | Canonical role |
|---|---|---|
| `IA-R8.0` | `CBR-R8` | Unit-free row-uniform support-height complexity |
| `IA-R8.1` | `RBN-R8` | Sparse repayment-span obstruction |
| `IA-R8.2` | `RBN-R9` | Quantitative Laurent/Gouillon sparse-repayment bound |
| `IA-R8.3` | `RBN-R11` | Endpoint compression and exact jump valuations |
| `IA-R8.4` | `RBN-R12c` | Exact all-row cyclotomic two-cap exclusion |

This order keeps the general complexity foundation first, the sparse positive chain next, the endpoint refinement after that chain, and the exceptional exact exclusion last.

### `IA-R9` — External Positive-Cycle Length Bound

| Canonical code | Source result | Canonical role |
|---|---|---|
| `IA-R9.0` | `CB-R11` | Strongest retained imported positive-cycle length bound, combining the exact Hercher theorem and Bařina verification scope |

`IA-R9` is the namespace for a one-result family. `IA-R9.0` is the standalone theorem.

## Existing-Family Decimal Rule

For `IA-R1`--`IA-R6`, the source-to-decimal assignment follows `family_child_order` in `canonical-child-topology.csv` without re-sorting and begins after the highest occupied integer suffix:

```math
\text{source result with family-child order }q
\longmapsto
\mathrm{IA\text{-}R}k.(b_k+q),
```

where $b_k$ is the existing integer-suffix boundary. Thus the accepted appended ranges are:

| Existing family | Existing integer range | Boundary $b_k$ | Accepted appended range |
|---|---|---:|---|
| `IA-R1` | Core `IA-R1.0`; components `IA-R1.1`--`IA-R1.6` | 6 | `IA-R1.7`--`IA-R1.8` |
| `IA-R2` | Core `IA-R2.0`; components `IA-R2.1`--`IA-R2.11`, including `IA-R2.10a` | 11 | `IA-R2.12`--`IA-R2.43` |
| `IA-R3` | Core `IA-R3.0`; components `IA-R3.1`--`IA-R3.33` | 33 | `IA-R3.34`--`IA-R3.42` |
| `IA-R4` | Core `IA-R4.0`; components `IA-R4.1`--`IA-R4.17`, including `IA-R4.8a`, `IA-R4.10a` | 17 | No promoted children |
| `IA-R5` | Core `IA-R5.0`; components `IA-R5.1`--`IA-R5.12` | 12 | `IA-R5.13`--`IA-R5.17` |
| `IA-R6` | Core `IA-R6.0`; components `IA-R6.1`--`IA-R6.19`, including five alphabetic refinements | 19 | `IA-R6.20`--`IA-R6.22` |

The exact source labels, canonical codes, and dependency reasons are recorded in the generated [`canonical-live-numbering.csv`](./canonical-live-numbering.csv). Its generator verifies the occupied `IA-R1.1`--`IA-R6.19` ranges and every decimal reference in `ia-canonical-results.md` before rendering the map.

## Adoption Sequence

The accepted implementation sequence is:

1. reserve the family namespaces `IA-R1`--`IA-R9` and the uniform `.0` policy;
2. rename the three semantic draft filenames to their numbered forms;
3. freeze and mechanically verify the existing `IA-R1.1`--`IA-R6.19` result-component labels and every reference to them, then assign `IA-R1.0`--`IA-R6.0` to the six master statements;
4. generate and audit the exact 62-row source-to-canonical numbering map using the appended ranges above;
5. build the historical-to-canonical symbol replacement map against those stable targets; and
6. open the family result files in dependency order.

Steps 1--4 are complete. The next operation is the historical-to-canonical symbol replacement map. No completed numbering step changes theorem status, source labels, or theorem text.
