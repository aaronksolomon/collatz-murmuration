# IA Cleanup Phase A Baseline

Added 2026-07-27.

Status: generated non-destructive inventory baseline

- Branch: `main`
- Starting commit: `1548ac26e3b8b55f70c7411b20c51294bd53952e`
- IA artifacts present: `397`
- Result-delta rows: `365`

## Non-Blocking Research Policy

Direction 05 RT/CTF research may continue while cleanup proceeds. This
baseline freezes only the inventory comparison point. New or modified
theorems are recorded as named deltas before canonical integration;
they do not block current work ledgers, proof audits, or result-file
updates.

Cleanup must not rewrite or relocate a file modified outside this
initiative. A later inventory regeneration is expected before any move.

## Inventory Worktree Snapshot

- ` M docs/research/integer-admissibility/README.md`
- ` M docs/research/integer-admissibility/canonical-results-consolidation/README.md`
- ` M docs/research/integer-admissibility/canonical-results-consolidation/canonical-historical-classification.csv`
- ` M docs/research/integer-admissibility/canonical-results-consolidation/canonical-historical-classification.md`
- ` M docs/research/integer-admissibility/canonical-results-consolidation/iah-family-register.md`
- ` M docs/research/integer-admissibility/cap-tower-first-return/cap-tower-first-return-results.md`
- ` M docs/research/integer-admissibility/cap-tower-first-return/cap-tower-first-return-work.md`
- ` M docs/research/integer-admissibility/cap-tower-first-return/snapshots/README.md`
- ` M docs/research/integer-admissibility/cleanup-canonicalization/README.md`
- ` M docs/research/integer-admissibility/cleanup-canonicalization/ia-artifact-inventory.csv`
- ` M docs/research/integer-admissibility/cleanup-canonicalization/ia-result-delta-inventory.csv`
- ` M docs/research/integer-admissibility/cleanup-canonicalization/phase-a-baseline.md`
- ` M docs/research/integer-admissibility/cleanup-canonicalization/phase-a-proposed-manifest.md`
- ` M docs/research/integer-admissibility/ia-canonical-historical-results.md`
- ` M docs/research/integer-admissibility/ia-canonical-results-provenance.md`
- ` M docs/research/integer-admissibility/ia-canonical-symbol-glossary.md`
- ` M docs/research/integer-admissibility/ia-historical-result-reference.md`
- ` M docs/research/integer-admissibility/ia-workspace-cleanup-and-canonicalization-todo.md`
- ` M docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- ` M docs/research/integer-admissibility/terminology-cleanup.md`
- ` M docs/research/symbol-glossary.md`
- ` M docs/research/theory-result-index.md`
- ` M tests/test_build_ia_cleanup_inventory.py`
- ` M tests/test_build_ia_historical_classification.py`
- ` M tests/test_ia_canonical_symbol_glossary.py`
- ` M tools/build_ia_cleanup_inventory.py`
- ` M tools/build_ia_historical_classification.py`
- `?? docs/research/integer-admissibility/canonical-results-consolidation/canonical-historical-symbol-translation.csv`
- `?? docs/research/integer-admissibility/canonical-results-consolidation/canonical-historical-symbol-translation.md`
- `?? docs/research/integer-admissibility/cap-tower-first-return/snapshots/positive-closure-theory-return-2026-07-28.txt`
- `?? tests/test_build_ia_historical_symbol_translation.py`
- `?? tools/build_ia_historical_symbol_translation.py`

## Artifact Disposition Counts

| Proposed disposition | Count |
|---|---:|
| `archive-candidate` | 108 |
| `keep-archive` | 39 |
| `keep-live` | 27 |
| `keep-source` | 90 |
| `remove-candidate` | 4 |
| `review` | 129 |

## Result Population Counts

| Population | Count |
|---|---:|
| `13-source-historical` | 13 |
| `47-IAH` | 47 |
| `62-live-numbered` | 62 |
| `post-baseline-source-delta` | 15 |
| `stable-inventory-other` | 228 |

## Generated Authorities

- `ia-artifact-inventory.csv`: file-level classification.
- `ia-result-delta-inventory.csv`: result-level join.
- `phase-a-proposed-manifest.md`: approval-gated candidate groups.
