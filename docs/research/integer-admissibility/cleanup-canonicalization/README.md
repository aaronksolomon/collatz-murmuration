# IA Cleanup And Canonicalization Inventory

Added 2026-07-27.

Status: active non-destructive inventory workspace with completed Phase C/D result and symbol overlays

This folder began with Phase A of
[`ia-workspace-cleanup-and-canonicalization-todo.md`](../ia-workspace-cleanup-and-canonicalization-todo.md).
It records the moving repository baseline and now overlays the completed
Phase C historical-result treatment and Phase D typed symbol/RT/RE
dispositions while Direction 05 RT/CTF research continues independently.

The generated inventories are:

- `ia-artifact-inventory.csv` — one row per IA workspace file;
- `ia-result-delta-inventory.csv` — the frozen theoretical
  inventory joined to live numbering, the Phase C historical classification,
  and named post-baseline RE, RT, and CTF source-result deltas;
- `phase-a-baseline.md` — starting commit, dirty worktree, counts, and the
  non-blocking delta policy; and
- `phase-a-proposed-manifest.md` — proposed keep/archive/remove/review
  classifications only; and
- `phase-e-artifact-disposition.md` — executed governance cleanup, final
  retention decisions, duplicate audit, and approval-gated archive/removal
  batches.

Regenerate them with:

```bash
uv run python tools/build_ia_cleanup_inventory.py
```

No inventory row authorizes a move or deletion. Regenerate and review the
manifest after ongoing research changes and before any cleanup action.
