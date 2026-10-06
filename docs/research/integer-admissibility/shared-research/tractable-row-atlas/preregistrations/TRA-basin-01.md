# TRA Basin 01 — Cheap Absorption Control

Date: 2026-09-10. Status: preregistered, within the user's authorized next
round. Strengthens TRA-budget-01's B1 comparison before interpretation.

## Predicate And Soundness

The budget audit completed with 60 immediately absorbed answers and ten
scalar survivors. Seven admit proper policies before their envelope/repeat
deadline; three do not. All ten active answers have one pin. Test whether
the seven advantages survive an inexpensive uniform arithmetic predicate,
not a lookup table of enumerated candidate basins.

For the positive shortcut map,

```math
T^r(2^r)=1,\qquad T(1)=2,\qquad T(2)=1
\quad(r\in\mathbb Z_{\ge0}).
```

A periodic positive trajectory containing a power of two is therefore the
$(n,u)=(2,1)$ cycle or its repetition. This is incompatible with a primitive
$(22,13)$ closure. At any already computed depth, reject a pin whose state
is a power of two. No further trajectory steps, precomputed finite basin,
full physical word or residue enumeration are charged or consulted.
Record membership in $\{1,2\}$ as a separately weaker control.

For each of the 72 saved pin occurrences, let $d$ be its original first
scalar failure and $p$ its first power-of-two depth (infinity if absent).
Replace $d$ by $\min(d,p)$; for a carrier, take the maximum over its pins
and then at least its original critical depth $k$. Reuse only the completed
policy horizons strictly below this new deadline. Since the ten previously
active carriers are singleton-pin, their games are unchanged while the pin
is alive. The two paired lists were already rejected by $k$. Thus no new
policy solve is necessary, and no multipin pruning gain is missed.

## Outcomes And Payloads

- All seven advantages disappear: retain original and strengthened
  deadlines, first captured state, winning horizons and exact inequalities.
  Terminal: no strict policy advantage over this stronger baseline in the
  tested finite alphabet. Do not substitute this for a general method limit.
- Some remain: preserve each original complete policy certificate and its
  new scalar-survivor inequalities. Export only this strengthened finite
  witness to the budgeted-certificate interface; no row enlargement follows.
- The control never fires: preserve all visited states and unchanged
  deadlines; the test is non-firing, not evidence of generic hardness.
- Missing/partial prior horizon, non-singleton active carrier, source or
  trajectory mismatch: preserve the failed control and stop. Do not infer
  minimum depth from an incomplete game domain.

Forecast: this control may absorb the apparent advantage; no surviving
advantage is presumed. It is a strengthening audit, not an independent
prospective forecast of the original panel.

## Operations

Replay the entire saved candidate-depth inventory, answer table, horizon
table and completed answer events from TRA-budget-01. Verify every saved
state/bit transition, original deadline and complete horizon interval;
require the terminal counts $(70,72,60,10,7,3)$ before reporting.
Outputs: `working_data/tractable-row-atlas/TRA-basin-01` candidate CSV,
answer CSV, events/checkpoint JSON and log. Use the existing shared manifest.
Tool `tools/probe_tra_basin.py`; runner `tools/run_tra_basin.zsh`.
Launch `screen -dmS tra-basin-01 /bin/zsh tools/run_tra_basin.zsh`.
Check `tail -n 2 working_data/tractable-row-atlas/TRA-basin-01.log`.
Caps: 60 seconds, 16 MiB, 3 GiB RSS; deterministic, no seed. Stream/fsync
and heartbeat at most every 1.5 seconds. Focused positive-cycle,
power-of-two and saved-game-boundary tests precede launch.
