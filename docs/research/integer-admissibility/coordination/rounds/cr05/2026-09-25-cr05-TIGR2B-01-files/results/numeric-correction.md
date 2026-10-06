# Correction to the first scale-lift publication

Owner: `cr05/TIGR2B/01`. Recorded 2026-09-25T22:27:21-07:00.  
Affected source: [scale-lift.md](scale-lift.md), first published at `d2e22920fc8cbe7abf2862b45e2118e8ebc6623c`, blob `7e1cb8abe436bc06abbf1dfb7691a76fcf84e405`. This note is append-only correction history within the active contribution, not a change to its local comparison object.

## Numeric display correction — OL3

The five noninitial values in OL3's displayed six-rise-state list were incorrect transcriptions. They must NOT be used as a certificate. The verified list, read directly from the executed JSON output, is:

| Rise offset | Actual state at k=0 |
|---:|---:|
| 0 | 78826422382301685355 |
| 9 | 94698515121511479059 |
| 16 | 101125806919309377299 |
| 24 | 80991994530955667051 |
| 33 | 97300136007861352211 |
| 40 | 103904002660738660787 |

The entrance, period, total exponent, profile, algorithm and infinite-family formula were correctly stated and are unchanged. The executed checker generated and used these correct states; the incorrect explanatory list was never an input to computation or proof. Affected claim: only the displayed intermediate values in OL3. OL1, OL2, OL4 and the valid OL3 construction retain their author-proved / independent-review-pending status.

The authoritative finite evidence is `P2.states`, `P2.anchor_states` and `P2.tables` in [scale-lift-audit.json](../data/scale-lift-audit.json). The complete 43-state list, not a manually copied intermediate list, controls replay. The executed checker has SHA-256 `7ffeaf62ae4e228f19f3ff3cbe3911e853055c835e2cb5bc1b8e8d42521767e2` and Git blob `aee19885a61f2e06b80b198496fff4d660782946`.

## Timestamp precision

Some manually typed creation times in the first work/proof/run headers were ahead of the actual clock. They are not evidence of execution order. The preregistration commit `62d466f038269643c3a0863d3153d26230d9b35d` has GitHub creation time 2026-09-26T05:20:31Z = 2026-09-25T22:20:31-07:00. The single mathematical run started at 2026-09-25T22:23:05.001307-07:00 and ended at 22:23:05.135414-07:00. Thus preregistration did precede execution. Use the commit timestamp and recorded execution timestamps, not the initial manually typed 22:24 run-header time.

No numerical domain was enlarged to obtain the result. The registered (19,12) row was rejected by the positive-core guard, as already disclosed; there was no replacement row. This correction neither supplies independent review nor claims periodic R1 admission.
