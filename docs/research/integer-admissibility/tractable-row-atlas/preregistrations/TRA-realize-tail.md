# TRA Realize Tail — Early Canonical Pruning

Date: 2026-09-07

Status: authorized contained S2/T1 continuation, before revised-generator
evaluation. Source scope: the 11 capped and two realized nonproper cases of
TRA-realize-02; no new row or candidate. Exact $(n,u,x)$ cases:
$(149,94,703/1055/1583/2111)$, $(100,63,31/47/71/91/103)$,
$(73,46,103/155)$, $(65,41,703)$, $(46,29,167)$.

The slash notation lists distinct candidate integers on the same row.
Pins: use the original TRA-horizon-01 source hash from TRA-realize-01;
record completed TRA-realize-02 output hashes and implementation at launch.

## Exact Connector

In a full weight-$u$ word, a reverse suffix of length $d$ and weight $b$
leaves prefix walk $n(u-b)-u(n-d)=ud-nb$. Therefore canonical maximum-walk
legality permits a reverse path only if $ud\ge nb$ at every suffix depth.
Together with the already-valid observed prefix, these inequalities are
equivalent to the full canonical prior, not an added zero assumption.
Apply them at generation, not only to terminal words. This is a direct
translation of CRF-R6/R6a, not a new asymptotic theorem.

Replay the two complete known canonical families exactly; compare the pruned
generator against post-filtering on small exhaustive unit domains. Then
retry all 11 caps with the same 4000-frontier/20,000-node limits. Preserve
full surviving frontier before a cap. Global limits: 120 seconds, 64 MiB,
3 GiB RSS. No budget expansion to manufacture a complete result.

For these same 13 candidates, independently continue the deterministic
forward conditioned-bound test to its first rejection (or full row length).
This is a matched generation-versus-rejection cost control, not a new
proper-carrier scaling panel or complexity lower bound. Known control
rejections are not new forecast successes.

## Outputs And Dispositions

Tool `tools/probe_tra_realize_tail.py`, wrapper `tools/run_tra_realize_tail.zsh`,
session `tra-realize-tail`. Output prefix
`working_data/tractable-row-atlas/TRA-realize-tail`: `-cases.csv`,
`-words.jsonl`, `-events.jsonl`, `-checkpoint.json`, `.log`.
Stream every depth/case, heartbeat at least every 1.5 seconds. Keep the shared
manifest; launch `screen -dmS tra-realize-tail /bin/zsh
tools/run_tra_realize_tail.zsh`.

- Proper realization: retain two necklace/phase witnesses and complete family
  if exhausted; a future P3 panel needs a separate forecast before evaluation.
- Empty/nonproper: preserve exact canonical exhaustion; finite availability
  boundary, not a general reconstruction theorem.
- Cap despite early exact-prior pruning: retain recurrence/frontier and matched
  forward certificate; terminal for this bounded realization attempt. T1 debt
  is a count/predicate-preserving compression or a proved proper-family
  construction on these specified rows; no further budget increase by default.
- Forward short rejection with reverse cap: record the cost separation only
  for these two algorithms; no generic intractability claim.
- Mismatch or closure: preserve first witness, stop for independent audit.
