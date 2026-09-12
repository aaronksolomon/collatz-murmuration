# TRA Order 01

Date: 2026-09-08. Status: preregistered before whole-carrier order evaluation.
Authorization: four-step continuation, TRA-05/E3. E1 completed with all nine
canonical carriers empty; E2 controls have outside-hull targets. This phase
is finite geometry, not an unresolved target-exclusion test.

Domain: all 42 complete initial-state-surviving root carriers on
$(n,u)=(21,13),(22,13)$, comprising 109 positive hidden histories, with
23 proper carriers and 19 nonproper controls. Use the full saved positive
language and its separately saved all-state-window subset. Source pins:

- `TRA-hidden-01-paths.jsonl`:
  `e7314c57946a674deeb8a36f99e9bf823e28062b2c1aa92f5db35c1c3ffe27eb`;
- `TRA-hidden-01-cases.csv`:
  `89832f08356b3aa8077ff87bed40056d32cc44e936119796d97fb6efaaf72a48`.

For each ordered pair of distinct equal-composition hidden words, test
coordinatewise order of successive one positions. Count balanced excursions
as the nonzero intervals of the prefix one-count difference between its
successive returns to zero. For each word enumerate every strictly larger
compatible word, record the minimum excursion count and a minimizing
witness. Separately identify order covers and their arities. SC2 fails only
if some nonmaximal word's minimum is greater than two; a high-arity cover
alone is insufficient. Preserve all pairs/frontiers, not selected charts.

Replay actual positive paths, common terminals, complete population counts
and pointwise state domination for each ordered pair. Audit that a
window-surviving word has exactly the same upper cone and minimum escape
arity before and after filtering. Report empty/singleton/antichain cases as
null, not splitting successes. Also replay the one prior-rejected positive
history at $(100,63,71)$ from E1's durable entrance record, preserving its
first canonical failure; this is not an enlarged search.

Pass exports finite outgoing witnesses; failure exports a complete
bypass-resistant witness; null exports exact availability. All route E4
because the old targets already have forward rejections. A discrepancy
pauses for repair; a cap retains the exact unfinished pair domain.

Tool `tools/probe_tra_order.py`; no sampling. Cap 60 seconds, 32 MiB output,
3 GiB RSS. Stream pairs CSV, words JSONL, cases CSV and events/checkpoint
at most 1.5 seconds apart. Exclusive prefix `TRA-order-01` under the shared
output folder; session `tra-order-01`; launch
`screen -dmS tra-order-01 /bin/zsh tools/run_tra_order.zsh`.
Status `tail -n 3 working_data/tractable-row-atlas/TRA-order-01.log`.
Operational manifest `TRA-c01-01-summary.md` in the same folder.
