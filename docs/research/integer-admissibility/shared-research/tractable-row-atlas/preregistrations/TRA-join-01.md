# TRA-Join-01 — Pinned-Prefix Policies

Date: 2026-09-06

Status: preregistered; user-authorized continuation at C2/C4. TRA-S7 supplies
the joined-state semantics and finite recurrence before execution.

## Locked Population And Queries

Use all 23 proper state-surviving root carriers from the completed
TRA-root-01 audit: 17 on $(21,13,8)$ and six on $(22,13,9)$. Pin that
stream and its completed checkpoint. Recover every physical member from
the pinned canonical source, preserving its initial root offset. The query
is an atomic critical single-root observation at any physical offset
$j\in\{0,\ldots,n-1\}$ relative to that initial root. Critical type may
differ between roots. No selector sees unqueried observations.

First audit every second-root answer fiber for every $j\ne0$. Then solve
the full finite proper-policy recursion of TRA-S7 on each initial carrier,
subject to the caps below. Exact physical carrier intersections determine
word, necklace and phase counts. Confirm all attainable root answers have
at most one integer candidate after their prefix windows; otherwise stop
this pinned-state model as inapplicable.

## State Semantics And Controls

Join the unique candidates' already-observed prefix states at physical
positions modulo $n$, including each prefix exit. Reject an empty individual
window, inconsistent values at a common physical position, or equal values
at distinct positions. The last test is the primitive-cycle distinctness
condition proved in TRA-S7; report any single-prefix instance separately
from new joint rejection. No unobserved edge or complete forward trajectory
is evaluated. Properness is assessed before accepting any rejecting leaf.

Memoize by the exact remaining physical-member mask and partial state
assignment. A query giving no change in either is uninformative. Every
nonrejecting informative successor decreases carrier size or increases
assigned positions. Replay every successful policy; for each losing state
preserve, for every query, a nonproper or recursively losing answer (or its
no-change disposition). Synthetic feasible joins, contradictory overlaps,
state equalities and transcript-reconstruction examples are focused tests.

## Outcomes And Operations

Proper conditional policy success exports the full tree and earliest
rejection; a proper rejection on only some answers is not policy success.
Exact policy failure exports the complete finite recurrence certificate,
initial physical carrier and surviving/no-progress states. A capped solve
preserves its frontier and gives no infeasibility claim. Independent-window
rejection, new transport rejection, new distinctness rejection, proper
survival and reconstruction are counted separately. A failed source,
singleton-regime or replay check invalidates affected decisions.

Tool: `tools/probe_tra_join.py`; tests: `tests/test_probe_tra_join.py`;
wrapper: `tools/run_tra_join.zsh`; session: `tra_join_01`.
Launch: `screen -dmS tra_join_01 /bin/zsh tools/run_tra_join.zsh`.
Status: `screen -ls tra_join_01` and prefix checkpoint/log.
Output prefix: `working_data/tractable-row-atlas/TRA-join-01`.
Caps: 120 seconds, 3 GiB RSS, 128 MiB new data, 20,000 memoized states per
initial carrier and 200,000 total. No random seed. Stream paired decisions,
states, policies, witnesses and counters; flush every 1.5 seconds. Partial
outputs remain interpretable after signals or caps. Share the existing
operational manifest and mathematical finite report.
