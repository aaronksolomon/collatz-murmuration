# IA Stable-Result Inventory And Coverage

Date: 2026-07-23

Status: frozen baseline inventory; canonical disposition coverage incomplete

Survey baseline commit: `29a30c5`.

This report is generated from
[`stable-result-inventory.csv`](./stable-result-inventory.csv) by
`tools/build_ia_stable_result_inventory.py`. The inventory covers every
coded heading in the IA theorem and empirical results files plus the AB
minimax and cycle-bounds theorem foundations imported by IA.

## Classification

| Record kind | Count |
|---|---:|
| `disposition_theorem` | 305 |
| `empirical_result` | 22 |
| `family_container` | 7 |

## Coverage

| Coverage state | Count |
|---|---:|
| `disposed` | 60 |
| `excluded_empirical` | 22 |
| `resolved_container` | 7 |
| `unresolved` | 245 |

Disposition-bearing coverage is `60` disposed and
`245` unresolved.

There are no unparsed coded candidates at this baseline.

Family containers and empirical-result labels are tracked but excluded from
the theorem-disposition equality. Local labels are normalized in the
`normalized_result` column without changing their source headings.

## Next Required Wave

RT-R9--RT-R15 and their theorem-level decimal children are the next
dependency-ordered disposition population. The inventory remains frozen at
the baseline commit; later theorem additions require a named delta wave.

## Unresolved Disposition-Bearing Labels

- `AB-R1` — `docs/research/ab-minimax/ab-minimax-results.md`
- `AB-R2` — `docs/research/ab-minimax/ab-minimax-results.md`
- `AB-R3` — `docs/research/ab-minimax/ab-minimax-results.md`
- `AB-R4` — `docs/research/ab-minimax/ab-minimax-results.md`
- `AB-R5` — `docs/research/ab-minimax/ab-minimax-results.md`
- `AB-R6` — `docs/research/ab-minimax/ab-minimax-results.md`
- `AB-R7` — `docs/research/ab-minimax/ab-minimax-results.md`
- `AB-R8` — `docs/research/ab-minimax/ab-minimax-results.md`
- `CB-R1` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CB-R10` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CB-R11` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CB-R2` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CB-R3` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CB-R4` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CB-R5` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CB-R6` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CB-R7` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CB-R8` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CB-R9` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CBR-C1` — `docs/research/integer-admissibility/central-bridge/central-bridge-results.md`
- `CBR-R1` — `docs/research/integer-admissibility/central-bridge/central-bridge-results.md`
- `CC-R1` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CC-R10` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CC-R11` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CC-R2` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CC-R3` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CC-R4` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CC-R5` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CC-R6` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CC-R7` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CC-R8` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CC-R9` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `CG-R1` — `docs/research/integer-admissibility/wall-unification/closure-gap-results.md`
- `CG-R2` — `docs/research/integer-admissibility/wall-unification/closure-gap-results.md`
- `CG-R3` — `docs/research/integer-admissibility/wall-unification/closure-gap-results.md`
- `CG-R4` — `docs/research/integer-admissibility/wall-unification/closure-gap-results.md`
- `CRF-C1` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-C2` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-F1` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-F2` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-F3` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-F4` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-F5` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-F6` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-F7` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-F8` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R1` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R10` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R11` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R12` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R13` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R14` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R15` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R16` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R17` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R18` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R19` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R2` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R20` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R21` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R22` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R23` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R24` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R25` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R26` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R28` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R29` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R3` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R30` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R31` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R32` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R33` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R34` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R36` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R37` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R38` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R39` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R4` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R40` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R41` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R42` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R43` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R44` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R45` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R46` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R5` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R51` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R52` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R53` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R54` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R7` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `CRF-R9` — `docs/research/integer-admissibility/constrained-rho-families/constrained-rho-families-results.md`
- `L0.1` — `docs/research/integer-admissibility/abc/layer0/abc-layer0-results.md`
- `L0.2` — `docs/research/integer-admissibility/abc/layer0/abc-layer0-results.md`
- `L0.3` — `docs/research/integer-admissibility/abc/layer0/abc-layer0-results.md`
- `L0.4` — `docs/research/integer-admissibility/abc/layer0/abc-layer0-results.md`
- `L1-R0` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R1` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R10` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R11` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R12` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R2` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R3` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R4` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R5` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R6` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R7` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R8` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L1-R9` — `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `L2-R1` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R10` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R11` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R12` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R13` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R14` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R15` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R16` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R17` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R18` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R19` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R2` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R20` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R21` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R22` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R23` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R24` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R25` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R26` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R27` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R28` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R29` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R3` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R30` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R31` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R32` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R33` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R4` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R4A` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R5` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R6` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R7` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R8` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R9` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `ML-R1` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `ML-R2` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `ML-R3` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `ML-R4` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `ML-R5` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `ML-R6` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `ML-R7` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `ML-R8` — `docs/research/cycle-bounds/cycle-bounds-results.md`
- `RBN-R1` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R10` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R11` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R12a` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R12b` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R12c` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R2` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R3` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R4` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R5` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R6` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R8` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RBN-R9` — `docs/research/integer-admissibility/reciprocal-band-norm/reciprocal-band-norm-results.md`
- `RT-R10` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R11` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R12` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R13.1` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R13.2` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R13.3` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R13.4` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R14` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R15` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R9.1` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R9.2` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R9.3` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `RT-R9.4` — `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- `SP-N1` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R1` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R10` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R11` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R12` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R13` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R14` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R15` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R16` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R17` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R18` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R19` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R2` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R20` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R21` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R22` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R23` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R24` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R25` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R26` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R27` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R28` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R29` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R3` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R30` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R31` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R32` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R33` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R34` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R35` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R36` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R37` — `docs/research/integer-admissibility/selector-phase/selector-phase-arithmetic-results.md`
- `SP-R4` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R5` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R6` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R7` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R8` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `SP-R9` — `docs/research/integer-admissibility/selector-phase/selector-phase-results.md`
- `WFE-W1` — `docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md`
- `WFE-W10` — `docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md`
- `WFE-W2` — `docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md`
- `WFE-W3` — `docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md`
- `WFE-W4` — `docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md`
- `WFE-W5` — `docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md`
- `WFE-W6` — `docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md`
- `WFE-W7` — `docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md`
- `WFE-W8` — `docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md`
- `WFE-W9` — `docs/research/integer-admissibility/word-floor-exclusion/word-floor-exclusion-results.md`
- `WU-R1` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R10` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R11` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R12` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R13` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R14` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R15` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R16` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R17` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R18` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R19` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R2` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R20` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R3` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R4` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R5` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R6` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R7` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R8` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`
- `WU-R9` — `docs/research/integer-admissibility/wall-unification/wall-unification-results.md`

## Coded Candidates Requiring Classification

None.
