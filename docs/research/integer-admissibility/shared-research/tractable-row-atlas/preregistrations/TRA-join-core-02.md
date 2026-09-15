# TRA-Join-Core-02 — One-Split Closure

Date: 2026-09-06

Status: preregistered authorized C4 continuation. The first core audit
compressed 19 of 21 negative cases; two negatives retain admissible splits.

Reaudit all 23 initial cases. First join every constant admissible query.
For each admissible splitting query, test every physical child against the
constant-core criterion, retaining the parent's full constant assignment.
If every such query has a consistent closed-core child, any proper policy
can be defeated at its first split; arbitrary preceding constant queries
are already included. Preserve each query's child/core witness. This is
stronger than checking only the DP-selected paths.

Success compresses the two remaining negative cases. Failure preserves
the first uncovered split and its children; the complete TRA-S7 game
certificate remains authoritative, with no automatic deeper expansion.
Compare with all positive policy controls; disagreement invalidates the
compression. No new row or observation primitive is introduced.

Tool: `tools/audit_tra_join.py --one-split`; same focused test file, with
a one-split fixture. Wrapper: `tools/run_tra_join_core2.zsh`;
session: `tra_join_core2`; launch:
`screen -dmS tra_join_core2 /bin/zsh tools/run_tra_join_core2.zsh`.
Outputs: `working_data/tractable-row-atlas/TRA-join-core-02-*`.
Source pinning, 30-second/3-GiB/16-MiB caps, 1.5-second streaming interval,
exclusive creation and partial-output rules are unchanged. No random seed.
