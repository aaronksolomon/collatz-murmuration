# IA Stable-Result Inventory And Coverage

Date: 2026-07-23

Status: frozen baseline plus named source delta; canonical disposition coverage incomplete

Survey baseline commit: `29a30c5`.

Named source delta: `f8e2309` (CC-R7a, CC-R7b, and CRF-R6a).

This report is generated from
[`stable-result-inventory.csv`](./stable-result-inventory.csv) by
`tools/build_ia_stable_result_inventory.py`. The inventory covers every
coded heading in the IA theorem and empirical results files plus the AB
minimax and cycle-bounds theorem foundations imported by IA.

## Classification

| Record kind | Count |
|---|---:|
| `disposition_theorem` | 308 |
| `empirical_result` | 22 |
| `family_container` | 7 |

## Coverage

| Coverage state | Count |
|---|---:|
| `disposed` | 300 |
| `excluded_empirical` | 22 |
| `resolved_container` | 7 |
| `unresolved` | 8 |

Disposition-bearing coverage is `300` disposed and
`8` unresolved.

There are no unparsed coded candidates at this baseline.

Family containers, empirical-result labels, and conjectures are excluded
from the verified-result disposition equality. A mixed heading is counted
only for its proved portion; its conjectural tail must be split into the
separate canonical conjectures registry. Local labels are normalized in
the `normalized_result` column without changing their source headings.

## Next Required Wave

ABC Layer 2 run-skeleton machinery is audited through Wave 28.
The endpoint-root results L2-R26--L2-R33 are the remaining
theoretical disposition population.
The original population remains frozen at the baseline commit;
post-baseline additions enter only through an explicit named delta.

## Unresolved Disposition-Bearing Labels

- `L2-R26` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R27` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R28` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R29` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R30` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R31` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R32` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`
- `L2-R33` — `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`

## Coded Candidates Requiring Classification

None.
