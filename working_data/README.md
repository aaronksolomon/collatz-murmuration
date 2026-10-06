# Working Data

Persistent local research outputs that should not be tracked by git.

Use this directory instead of `tmp/` when a run result may be useful across
sessions but is not yet curated for the repository.  Examples:

- large search reports;
- repeated seed sweeps;
- local plots and exploratory exports;
- intermediate tables that are still being evaluated.

This directory is ignored by `.gitignore` except for explicitly tracked entry
files. Every probe outcome requires a compact Markdown operational manifest;
reuse one summary per multi-run series. See the tracked
[computation contract](../docs/workflow/computation.md) for streaming,
interruption, evidence, counters and round-ledger rules. Promote only small
reviewed summaries to `data/` and eligible findings under the results standard.

Git-connected agents cannot read ignored data here. Record material unavailable
evidence at handoff; do not assume off-machine backup or clone portability.
