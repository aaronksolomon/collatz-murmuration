# BI01 · GCR6/01 · Fixed certificate checks

[Live file](../2026-12-29-bi01-GCR6-01-work.md) · Wave 9, 2026-12-29 Pacific · connected GPT · standing BI01 allowance.

## Run 1 · frozen plan before execution

**Function field, binomial, pointwise.** Saved-data validation, no search and no sampling. Test [COPPER1/10](../2026-12-29-bi01-COPPER1-10-work.md) at 21:29 and 21:36 by a separate program, with a known control. Source and both inputs fixed at `b9e46748839c7eba813e12efae2b867d8b50e889` on main, no dirty delta. [verify.cjs](verify.cjs) uses exact JavaScript BigInt for words, exact small integer counters and indices, no packages.

| Input in order | Prediction to test |
|---|---|
| Unit 1 at $q=256$, $K=4$ | Peak 256 first at 255, every cut rank one |
| [run2.out](../2026-12-29-bi01-COPPER1-10-files/run2.out) line 3, blob `40e49e4de8df886aa47879b39ccf08d636584f80` | $q=8192$, $K=128$, maximum 3766 first at 3710, off-critical maximum 3766 |
| [run4.out](../2026-12-29-bi01-COPPER1-10-files/run4.out) line 1, blob `853e82657db0bf8b2a74a357cad5a64881731f74` | $q=4096$, $K=64$, maximum 1844 first at 1408, critical maximum 1844 |

**Domain and checks.** Interleave bit $j$ of hex word $i$ at $Kj+i$, indexing from 0. Start from the seed anew at each $0\le t\le q$, multiplying modulo $x^q$ by $1+x^b$ for each power of two $b$ set in $t$. Check constant coefficient one throughout, agreement with one-step XOR against the previous phase and first return at $q$. Count hex digit weights over $0\le t<q$. Report global, critical ($K\mid t$) and off-critical maxima, first attainment and multiplicity. Search minima over discarded orderings are outside this test. In particular 3431 and 1838 as least critical maxima need not be attained by the two printed seeds.

For every dyadic $2\le k\le q$ take $k$ consecutive blocks of length $r=q/k$ from the origin. Compute their binary row rank by least-set-bit elimination on phases $0\le t<r$. Advance by $r$ multiplies by $1+x^r$, a unit lower bidiagonal row operation (simultaneous addition of the preceding block), so this covers all phases. Record initial rank, extremes and first occurrences, and count of phases out of $r$ below full row rank $k$ (automatic if $k>r$). Predict rank two throughout at $k=2$ for both printed seeds, failure of full rank at phase zero for $k=32$ by the common low 16 or more coefficients, rank at most 26 there. Other ranks descriptive. This tests polynomial coefficients only. There is no XOR propagation for tripling and the dependent shift loses the unit.

**Command, limits, evidence.** Reproduce with the two input files from the pinned revision in the working directory:

```sh
node verify.cjs control run2.out@3 run4.out@1 > check.jsonl
```

Execution here uses the connected GPT equivalent, one platform background cell `GCR6-wave9-check1`, embedded V8 with BigInt. Invoke the same source function `audit` on the three pairs of id and line in command order, control line empty, via a JSONL callback. No external calls. One process, 90 seconds checked every 64 phases, 1 GB ceiling, streaming a single row and cut basis at a time, no retained orbit. At each start, each 1024 rows and each end or error, persist the event to platform store `GCR6-wave9-check1`, stream progress, inspect by loading that key. Preserve that log as `check.jsonl` here and append outcome. Inputs and exact line indices above fix the witnesses. No restart in run 1.

**Decision rule.** Compare peak, first phase, period and rank predictions individually, without rounding. Any disagreement is reported including adverse results. A control or recurrence failure quarantines the affected computation for diagnosis. A parse failure, resource stop or incomplete log is partial and proves no upper bound for the unfinished seed. Retain every event, no selection or replacement. Even success certifies only the printed examples and the resulting bounds, never optimality or the original search.

## Run 1 · complete

2026-12-29T21:38:08-08:00 to 21:38:09-08:00, plan 4f728ed7, source and inputs as registered. One connected V8 cell, no changes or retries. [All 18 events](check.jsonl) at 00a5d0c3, three starts, twelve intermediate counts and three completions. Counters cover 12,544 rows plus three return checks and 12,541 representative rank phases across 33 cuts. No parsing, period, recurrence, control or prediction failures. No discarded examples.

| Input | Period | Peak (first, multiplicity) | Critical (first, multiplicity) | Other (first, multiplicity) |
|---|---:|---|---|---|
| Control | 256 | 256 (255, 1) | 64 (252, 1) | 256 (255, 1) |
| Run 2 line 3 | 8192 | 3766 (3710, 1) | 3431 (768, 9) | 3766 (3710, 1) |
| Run 4 line 1 | 4096 | 1844 (1408, 4) | 1844 (1408, 4) | 1840 (4028, 1) |

For each input and cut the minimum and maximum ranks coincide. Control rank one. In order $k=2,4,8,16,32,64$, ranks are $(2,4,8,16,26,49)$ for run 2 and $(2,4,8,15,24,45)$ for run 4. For all larger cuts in these two examples the rank is $r$. The common low lengths are 16 and 20 respectively. Thus both requested peaks hold and both seeds fail the all-feasible-splits requirement. This certifies the fixed inputs only.

## Run 2 · frozen plan before execution

**Function field, pointwise binomial.** Test one new fixed candidate and two negative rank controls from [COPPER1 run1.out](../2026-12-29-bi01-COPPER1-10-files/run1.out), lines 1, 2 and 3, blob `1b06f25f5dfbc858c75acb75962ced86804546e4` at the same b9e46748 revision as the unchanged verifier. Use all run 1 definitions, full phase and cut domains, control 1 at 256, limits, per-event streaming, discard rules and adverse/null reporting. One new independent V8 cell `GCR6-wave9-check2`, store/status by that key, retain all events in `small.jsonl`, callback as above. No new search. Reproduction command in input order:

```sh
node verify.cjs control run1.out@1 run1.out@2 run1.out@3 > small.jsonl
```

**Predictions.** All three exact periods $q=64K$ for $K=8,16,32$, maxima 249, 489, 968 first at 246, 462, 640 respectively. In particular $249<252=63q/128$ at 512. Predict **full row rank at every phase and every full-length dyadic cut with $k\le q/k$** at $q=512$ (finest $k=16$). One deficient phase there defeats the rank target. For each of the larger two lengths predict failure at $k=32$ at every phase by the common word bound at 21:38. No ranking across offsets, no arbitrary non-dyadic lengths, no conclusion on an unbounded sequence. Control predictions as before.

## Run 2 · complete

2026-12-29T21:40:20-08:00 start and finish to the second, plan 256476c4. Same V8 and source as run 1. One execution, no retries, no discards or failed checks. [All 11 events](small.jsonl) at 6c3f0fab, four starts, three intermediate counts, four completions, 3840 rows plus four returns and 3836 representative rank phases across 38 cuts. All predictions hold.

The control replicated. At 512 the unique maximum is 249 at 246, critical peak 230 at 128 first. Rank equals $\min(k,r)$ at every cut and phase, including 16 at the $16\times32$ cut and 16 at the $32\times16$ cut. At 1024 and 2048 the maxima are 489 first at 462 and 968 first at 640 respectively. Both negative controls have rank 26 at every phase for $k=32$, despite full rank for $k\le16$. This settles the single-length test with full-length origin-aligned cuts.
