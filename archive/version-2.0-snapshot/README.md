# Version 2.0 Snapshot

This directory preserves the old `v2.0` operational research state for review while keeping current
`main` as the active development line.

Source reference:

- Tag: `v2.0`
- Commit: `caa84cc`
- Purpose: older operational notebooks, symbolic coset work, and tree-display experiments.

Policy:

- Do not import code from this archive directly.
- Prefer current `main` implementations when paths collide.
- Mine this snapshot for research notes, examples, tests, and notebook cleanup decisions.
- Port useful code intentionally into `collatz_pkg/src/collatz` or the future `src/collatz`.

Current status:

- `PowerCosetSymbolic` is already present on `main`.
- `inv_collatz_map(m, k)` is already present on `main`.
- `Ctree` on `main` has the newer generalized `m,k` inverse-map support and single-HTML display behavior.
- Operational `v2.0` versions of differing active notebooks were promoted back into `notebooks/`.
- Promoted active notebooks were removed from this archive to avoid duplicate sources of truth.
- Remaining archived notebooks/files are either unique to `v2.0`, generated/support material, or pending review.
