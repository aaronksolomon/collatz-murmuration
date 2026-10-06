# EIS High-Row Local-Target Full-Panel Preregistration

Date: 2026-08-18

Status: authorized 24-row expansion after completed pilot gate; no asymptotic
closure claim

## Pilot Gate And Fixed Panel

The six-row pilot completed in $26.52$ seconds with exact valuation and
endpoint checks passing. Each of its $120$ sampled maximal chains retained an
independently verified order/chain-convexity witness, including all $60$ chains
at $n=1023$. Its $60{,}000$ sampled target pairs contained meet and join
failures on every row. The fixed expansion therefore uses the preregistered
budgets unchanged.

| $n$ | $u$ | $z$ | exact $q^e\parallel D$ |
|---:|---:|---:|---:|
| 101 | 59 | 42 | 5 |
| 101 | 58 | 43 | 7 |
| 101 | 54 | 47 | 17 |
| 127 | 77 | 50 | 5 |
| 127 | 74 | 53 | 7 |
| 127 | 75 | 52 | 23 |
| 191 | 113 | 78 | 125 |
| 191 | 112 | 79 | 7 |
| 191 | 116 | 75 | 23 |
| 255 | 149 | 106 | 5 |
| 255 | 146 | 109 | 17 |
| 255 | 157 | 98 | 23 |
| 1001 | 599 | 402 | 5 |
| 1001 | 604 | 397 | 7 |
| 1001 | 564 | 437 | 31 |
| 1023 | 613 | 410 | 5 |
| 1023 | 610 | 413 | 17 |
| 1023 | 619 | 404 | 29 |
| 1535 | 917 | 618 | 5 |
| 1535 | 922 | 613 | 7 |
| 1535 | 914 | 621 | 17 |
| 2047 | 1229 | 818 | 5 |
| 2047 | 1226 | 821 | 49 |
| 2047 | 1234 | 813 | 17 |

All row, positivity, coprimality, divisibility, and exact-valuation conditions
are recomputed before sampling.

## Fixed Methods And Budgets

The definitions, arithmetic model, verification steps, null calibration, and
scope boundary are those in
[`2026-08-18-EIS-hirow-prereg.md`](./2026-08-18-EIS-hirow-prereg.md).
For each of the $24$ rows:

- draw $5{,}000$ exact-uniform legal ideals and report the local-target rate
  with a $95\%$ Wilson interval against $1/q^e$;
- draw or enumerate up to $10{,}000$ unordered pairs from the sampled target
  pool and test meet and join closure; and
- generate $20$ complete reproducible random maximal chains and test
  order/chain convexity at every prefix.

Totals are $120{,}000$ uniform profiles and $480$ complete chains. The target
pair total is at most $240{,}000$ and may be lower when a target pool has fewer
than $142$ members. Every first row/predicate pair witness and every chain
witness is independently reconstructed and reevaluated.

One exact witness on one row falsifies only the corresponding displayed
finite-row closure assertion. Cross-row recurrence of witnesses is data, not
a scaling theorem. No-witness outcomes remain sample-limited.

## Outputs And Launch

Output prefix:
`working_data/endpoint-image-tractability/EIS-hirow-02`.

The streamed artifact schema and durability rules are unchanged from the
pilot. The operational manifest will cross-link the pilot and expansion.

- session: `eis_hirow_02`
- wrapper: `tools/run_eis_hirow_full.zsh`
- log: `working_data/endpoint-image-tractability/EIS-hirow-02.log`
- launch command:
  `screen -dmS eis_hirow_02 /bin/zsh tools/run_eis_hirow_full.zsh`
- launch status: authorized after pilot review; pending wrapper verification
