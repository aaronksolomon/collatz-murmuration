# TRA Hidden 01 — Initial Prehistory Replay

Date: 2026-09-07

Status: preregistered before implementation/predicate evaluation; authorized
by the user's request to run and adapt the current program. Local P0/P1 of
[TRA04-CDIR-04](../compute-directions/TRA04-CDIR-04.md).

## Frozen Domain And Predictions

Run all 42 retained single-root state carriers, with the 23 proper carriers
as the forecast panel and 19 nonproper carriers as controls. Preserve the
complete all-physical-root prior of the source, not a canonical-root subset.
Proper initial carrier IDs are:

- $(21,13)$: 13638, 17405, 17406, 23933, 23934, 41823, 41840, 64583,
  64584, 64598, 64848, 64936, 65381, 65462, 65463, 81957, 81958.
- $(22,13)$: 89966, 90014, 90079, 90080, 203983, 203984.

All retained nonproper source records are controls (12 and 7 respectively).
No sampling, seeds, new rows, or boundary extensions in this run.

SHA-256 pins:

| File | SHA-256 |
|---|---|
| `preregistrations/TRA04-forecast-01.md` | `626876e8a18fd82940dca87bc6f922390dbefac5db7722c130d7076fd4b9c818` |
| `working_data/tractable-row-atlas/TRA-root-01-witnesses.jsonl` | `a76396cab98f1c3937cc9641b8e5845bb4d38fe938f7bf49af560563af9a036a` |
| `working_data/tractable-row-atlas/TRA-root-01-necklaces.jsonl` | `373af0b1dae91695c7f7befe1ad67f0dcf931ab2ff9eb3be90485282299006bb` |

The forecast's HardCount and PruneCount predicates remain unchanged. Pin the
implementation and this preregistration in the event stream at launch.

## Exact Algorithm And Controls

Reconstruct each saved member's rooted word from the necklace table. Compare
the full hidden-word set with an independent inverse generator from TRA-S13,
then with fixed-weight word enumeration filtered by the ternary observation.
Check actual parity trajectories, numerator identity, original member labels,
state singleton, observed prefix, positivity and closure defect independently.
All initial incoming moduli are one; test nontrivial congruence filtering in
unit controls, not as evidence on this panel.

For every hidden word record entrance, all integer states, first window
violation (including entrance), window validity and exact closure difference.
Compare independently generated window-filtered and post-filtered families.
Record formula-envelope containment, exact-family hull containment, family
sizes, nearest signed differences and properness separately. Positive cycle
controls use the trivial cycle outside the primary row hypotheses. Tests also
cover empty words, zero weights, invalid weights, inadmissible odd inverse,
interior window violations and explicit prior/congruence rejection.

## Resources And Outputs

Tool `tools/probe_tra_hidden.py`; wrapper `tools/run_tra_hidden.zsh`;
session `tra-hidden-01`; launch `screen -dmS tra-hidden-01 /bin/zsh
tools/run_tra_hidden.zsh`. Output prefix
`working_data/tractable-row-atlas/TRA-hidden-01`:
`-cases.csv`, `-paths.jsonl`, `-events.jsonl`, `-checkpoint.json`, and `.log`.

Ceilings: 120 seconds, 64 MiB streamed data, 3 GiB RSS, at most 18,201,050
generator/word checks (shared Run guard). Flush progress and durable data at
least every 1.5 seconds and after each case; save inverse frontiers at each
depth. Existing paths must not be overwritten. Monitor with
`tail -n 3 working_data/tractable-row-atlas/TRA-hidden-01.log` and
`screen -ls`. Shared operational manifest: `TRA-c01-01-summary.md`.

## Branches

- Replay mismatch: preserve first discrepancy, mark invalid, repair S0; no
  forecast score or downstream run until resolved.
- Both forecast counts positive: preserve hard and pruned families, score
  separately; follow S1 boundary extension or S2 feasibility using the failed
  bound, not automatic row enlargement.
- HardCount zero: preserve empty-family/envelope certificates; T1 asks for
  their sufficient family law before transport.
- PruneCount zero: preserve exact unchanged families; T1 absorption question
  or S2 availability. This contradicts the pruning forecast.
- Match: preserve full word and states; independent cycle/model audit.
- Cap: preserve completed cases and unfinished inverse frontier; positive
  witnesses remain valid, zero counts remain unresolved. T1 compression debt.

Any boundary-extension or scale run receives a separate preregistration
before its new predicates are evaluated. Record forecast interpretation in
the append-only ledger, not the neutral finite report.
