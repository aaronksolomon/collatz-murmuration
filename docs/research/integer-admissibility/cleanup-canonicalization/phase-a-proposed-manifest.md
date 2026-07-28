# IA Cleanup Phase A Proposed Manifest

Added 2026-07-27.

Status: proposed classifications only; no move or deletion authorized

Every classification is regenerated from the current filesystem and
must be rechecked after ongoing RT/CTF work and before execution.

## keep-live

Count: `28`

- `direction05-active-module`: 10
- `governing-current`: 18

## keep-source

Count: `204`

- `canonical-build-input`: 10
- `canonicalization-authority`: 18
- `direction05-module-provenance`: 13
- `frozen-direction-epoch`: 4
- `frozen-source-workspace`: 69
- `retained-source-workspace`: 27
- `source-theorem-library`: 38
- `source-work-provenance`: 20
- `strategy-snapshot`: 5

## keep-archive

Count: `167`

- `existing-archive`: 167

## archive-candidate

Count: `0`


## remove-candidate

Count: `4`

- `.DS_Store` — Ignored system output; removal remains approval-gated.
- `manuscript/empirical/height-one-census/__pycache__/analysis.cpython-312.pyc` — Ignored system output; removal remains approval-gated.
- `manuscript/empirical/height-one-census/__pycache__/model.cpython-312.pyc` — Ignored system output; removal remains approval-gated.
- `manuscript/empirical/height-one-census/__pycache__/run_partial_485.cpython-312.pyc` — Ignored system output; removal remains approval-gated.

## review

Count: `2`

- `generated-artifact`: 1
- `unclassified-research`: 1

## Execution Gate

Before acting on this manifest:

1. regenerate it from the latest worktree;
2. review every inbound link and unique-content flag;
3. complete the canonical integration dependency for the target;
4. repair successor/archive navigation; and
5. obtain explicit user approval for every move or removal batch.
