# IA Stable-Result Inventory And Coverage

Date: 2026-07-23

Status: frozen baseline plus named source delta; theoretical disposition coverage complete

Survey baseline commit: `29a30c5`.

Named source deltas: `f8e2309` (CC-R7a, CC-R7b, and CRF-R6a),
`1cba0f5` (CRF-F7.1), and `06d1497` (RBN-R8.6 and RBN-R9.5).

This report is generated from
[`stable-result-inventory.csv`](./stable-result-inventory.csv) by
`tools/build_ia_stable_result_inventory.py`. The inventory covers every
coded heading in the IA theorem and empirical results files plus the AB
minimax and cycle-bounds theorem foundations imported by IA.

## Classification

| Record kind | Count |
|---|---:|
| `disposition_theorem` | 311 |
| `empirical_result` | 22 |
| `family_container` | 7 |

## Coverage

| Coverage state | Count |
|---|---:|
| `disposed` | 311 |
| `excluded_empirical` | 22 |
| `resolved_container` | 7 |

Disposition-bearing coverage is `311` disposed and
`0` unresolved.

There are no unparsed coded candidates at this baseline.

Family containers, empirical-result labels, and conjectures are excluded
from the verified-result disposition equality. A mixed heading is counted
only for its proved portion; its conjectural tail must be routed to the
current Direction 05 conjecture dispositions. Local labels are normalized in
the `normalized_result` column without changing their source headings.

## Next Required Wave

Frozen-baseline theoretical coverage is complete through Wave 29.
The named low-rank delta is reconciled as CRF-F7.1, RBN-R8.6,
and RBN-R9.5; no known post-baseline theorem delta remains before
family clustering.
The original population remains frozen at the baseline commit;
post-baseline additions enter only through an explicit named delta.

## Unresolved Disposition-Bearing Labels

None.

## Coded Candidates Requiring Classification

None.
