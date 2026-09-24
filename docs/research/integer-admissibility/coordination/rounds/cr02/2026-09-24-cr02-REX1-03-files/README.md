# CR-02 integration metadata package

Owner: `cr02/REX1/03`; [integration receipt](../2026-09-24-cr02-REX1-03-int.md).

The four canonical mathematical files are published in the integration commit. The central theory-index and three historical work-ledger additions are prepared here but are not applied to their targets by that commit. This package supplies the exact remaining mechanical edits without requiring their large original files to be reconstructed in an agent's context.

## Contents

- [metadata-plan.json](metadata-plan.json): exact source/result blob guards and four append-only payloads.
- [sync_metadata.py](code/sync_metadata.py): standard-library checker/applicator; preserves all original bytes and refuses unrecognized changes.
- [test_sync_metadata.py](code/test_sync_metadata.py): five focused tests of the metadata splice mechanism, not research computations.

The targets are `docs/research/theory-result-index.md`, GC `work/GC-work-02.md`, DX `work/DX-work-01.md`, and RR `work/relative-response-work.md`. The plan records the full repository paths and expected original Git blob hashes. Only these four files can be modified; the helper does not commit, push, access the network or invoke any model.

## Application from a checkout

From the repository root:

```bash
P=docs/research/integer-admissibility/coordination/rounds/cr02/2026-09-24-cr02-REX1-03-files
python "$P/code/sync_metadata.py" --check
python "$P/code/sync_metadata.py" --apply
python "$P/code/sync_metadata.py" --check
```

Check exit code 2 means additions are pending; 0 means they are already exactly applied. Exit code 1 identifies a mismatch or other error. `--apply` returns 0 only after verifying all four resulting files. An unexpected result-file hash or original-file change requires reconciliation, not bypassing the guard. Interrupted partial application can be inspected by rerunning `--check`; already-applied exact suffixes are recognized idempotently.

Inspect the resulting four-file diff, run focused repository integrity checks as appropriate, and commit only those intended metadata files. No full test suite or mathematical search is needed to apply the payloads. Post-integration mathematical/source verification remains a separately recorded responsibility.

## Validation actually performed

The helper's five tests passed under Python 3.13.5: original-prefix preservation and idempotence; rejection of unknown edits; rejection of changes after preflight; result-blob mismatch; and preflight failure without partial writes. The exact local code bytes match the uploaded Git blobs:

- `sync_metadata.py`: `e39845b2a4fb9bc69e1c9e00e098ca6bfa922dfd`
- `test_sync_metadata.py`: `051e579fcf7c49a9a414dd335b3327abcf247aff`
- `metadata-plan.json`: `734892fd53d4066d08e2aef752f3bb117cbc653e`

Nineteen relative links in the append payloads were checked against their intended existing or new repository paths. This is not a whole-repository link audit. To rerun the mechanism tests, change into this package's `code/` directory and run `python -m unittest -v test_sync_metadata.py`.

No new mathematical audit or research computation was run during integration. The independent analytic review and fixed-predicate checks from [REX1/02](../2026-09-24-cr02-REX1-02-rev.md) are reused. These metadata tests neither add to nor replace that mathematical evidence.
