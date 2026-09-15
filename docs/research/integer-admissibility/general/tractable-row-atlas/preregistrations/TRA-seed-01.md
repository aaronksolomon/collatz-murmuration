# Stabilized Seed Inventory 01

Date: 2026-09-10. Preregistered. Authorization: user requests remaining
valuable local computes before the theory handoff.

Exact obligation from TRA-S88: for every integer $1\le c\le441$, decode
$(c+7)3^{219}-7180\,8^{108}$ at length 334 and weight 219; test full
incoming order. Preserve every accepted/rejected candidate. No budget filter.
Compute surplus divisibility and negative capture. Independently replay
the numerator decoders, negative-prefix/deletion conditions, and extensions
at ranks $108,109,110,124,512$. Verify head-demand equality at slopes
$65/41,485/306,19/10$. Check whether every accepted gap already has the
rank-nine seed; this is a control, not an enumeration restriction.

Expected branch: the observed 21-gap set is complete. Payload: all 441
decisions and certificates, completing the exact finite inventory under
TRA-S88. Extra seeds instead preserve the revised complete set; they do
not negate the stabilization theorem. Missing expected seeds or identity
failures require audit before classification. A resource cap preserves the
next gap and gives only a partial inventory.

Tool `tools/probe_tra_seed.py`; runner `tools/run_tra_seed.zsh`.
Launch `screen -dmS tra-seed-01 /bin/zsh tools/run_tra_seed.zsh`.
Outputs under `working_data/tractable-row-atlas/TRA-seed-01`:
candidates CSV, events JSONL, checkpoint JSON and log. Exclusive creation;
120 s, 16 MiB, 3 GiB RSS. Flush/checkpoint at most every 1.5 s, checked
each 16 candidates. Deterministic, no seed. Pin sources before evaluation.
Status: `tail -n 2 working_data/tractable-row-atlas/TRA-seed-01.log`.
Shared operational manifest: `TRA-c01-01-summary.md` in the same data folder.
