# EIS High-Row Local-Target Pilot Preregistration

Date: 2026-08-18

Status: authorized six-row pilot; no high-row closure claim

## Question And Fixed Rows

Test whether the small-row failures of meet closure, join closure, and
order/chain convexity have exact witnesses at row sizes $n\asymp10^2$ and
$n\asymp10^3$. Exhaustive ideal enumeration is not attempted.

The fixed pilot rows are:

| $n$ | $u$ | $z$ | exact $q^e\parallel D$ |
|---:|---:|---:|---:|
| 127 | 77 | 50 | 5 |
| 127 | 74 | 53 | 7 |
| 127 | 75 | 52 | 23 |
| 1023 | 613 | 410 | 5 |
| 1023 | 610 | 413 | 17 |
| 1023 | 619 | 404 | 29 |

For every row, $D=2^n-3^u>1$, $0<z<u$, and $\gcd(u,z)=1$. The probe
recomputes and verifies the exact valuation $q^e\parallel D$ rather than
accepting the table unchecked.

Define the local target set

```math
Z_{q^e}:=\{I\in\mathcal J_{u,z}:E_{q^e}(I)=0\}.
```

The flat endpoint is evaluated directly modulo $q^e$ from the canonical
bridge-height representation. Every retained witness is independently
reconstructed as a gap ideal and reevaluated before it is written.

## Uniform Control

Draw $5{,}000$ exact-uniform legal ideals per row using uniform weak
compositions followed by the unique coprime maximum-walk root. Record every
sample's target indicator and ideal size. Report

```math
\widehat p_q=\frac{\#\{I:E_{q^e}(I)=0\}}{5000}
```

with a $95\%$ Wilson interval and the calibration value $1/q^e$. This is a
finite sampling statement only.

From the observed target ideals, draw up to $10{,}000$ reproducible unordered
pairs per row, with replacement when the available pair universe exceeds the
budget. Test exactly whether their componentwise bridge minimum and maximum
remain in $Z_{q^e}$. Retain the first meet and join failures with complete
bridge data. Pair failure rates are conditional discovery statistics from the
sampled target pool, not population estimates over all target pairs.

## Maximal-Chain Discovery

Generate $20$ reproducible random linear extensions of the complete numerical
gap poset per row. Each prefix is a legal ideal, so every extension gives a
maximal chain from $\varnothing$ to the full gap ideal. Update the flat
endpoint modulo $q^e$ exactly after each added gap.

If target positions $a<b$ occur with a non-target position $c$ between them,
retain

```math
I_a\subset I_c\subset I_b,
\qquad
I_a,I_b\in Z_{q^e},
\qquad
I_c\notin Z_{q^e}.
```

Store the row, chain seed, positions, complete lower/middle/upper bridge
heights, and independently reevaluated endpoints. Chain target counts are
discovery counters; the random-extension procedure is not asserted to be
uniform on all linear extensions.

## Predictions And Falsification Boundary

- Generic modular mixing calibrates uniform target frequency against $1/q^e$
  and predicts that long discovery chains will usually revisit the target.
- Eventual or row-stratified closure permits the six rows to have no retained
  failure, even though small rows fail.
- One exact witness at $n=1023$ falsifies closure on that displayed high row.
  It does not by itself prove an infinite witness family or exclude closure
  beyond some larger threshold.
- No-witness outcomes are sample-limited and make no closure claim.

## Outputs And Launch

Output prefix:
`working_data/endpoint-image-tractability/EIS-hirow-01`.

The probe streams and flushes `*-profiles.csv`, `*-pairs.csv`, `*-chains.csv`,
`*-witnesses.jsonl`, `*-rows.jsonl`, `*-events.jsonl`, `*-checkpoint.json`,
and `*-summary.md`. Seeds, active row/mode, accepted samples, tested pairs,
completed chains, target counts, witnesses, and terminal state are durable.
The probe refuses to overwrite any output.

- session: `eis_hirow_01`
- wrapper: `tools/run_eis_hirow_pilot.zsh`
- log: `working_data/endpoint-image-tractability/EIS-hirow-01.log`
- launch command:
  `screen -dmS eis_hirow_01 /bin/zsh tools/run_eis_hirow_pilot.zsh`
- launch status: authorized; pending implementation verification

The 24-row expansion is not part of this pilot output prefix. Its fixed panel
and budgets will be launched only after the pilot's terminal timing and
correctness checks are reviewed.
