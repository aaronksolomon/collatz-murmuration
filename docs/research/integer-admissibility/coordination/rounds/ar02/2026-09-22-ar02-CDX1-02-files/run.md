# AR-02 head-45 verification run

Status: completed; PASS, 2026-09-22 21:18:07 -07:00
Owner: `CDX1`
Environment: Apple Clang 17, C++17 unsigned `__int128`, Python 3
Session: `ia-ar02-head45`

## Domain and predicate

Verify every root

```math
x_i=737824103419+i2^{45},\qquad 0\le i<2^{30},
```

against the first-prefix predicate

```math
\exists N\le10000:\quad 65A_{x_i}(N)-41N\le0.
```

Require exact coverage of $2^{30}$ roots, maximum first failure 482, matching
complete histograms, and zero overflow and unresolved cases.

## Independent paths

1. Run the supplied exact radix/cylinder implementation once on the full domain.
2. Run the supplied flat implementation on 32 disjoint consecutive chunks of
   $2^{25}$ roots, aggregate their histograms, and compare the result to both the
   radix output and retained evidence.
3. Run the supplied arbitrary-precision default audit for reference arithmetic,
   exact thin classes, deterministic samples, seam control and stored-evidence
   consistency.

The chunked flat pass is mathematically identical to one flat pass: the chunks
partition indices $[0,2^{30})$ exactly. Chunk completion provides durable
progress and usable partial coverage if interrupted.

## Command and limits

```text
screen -dmS ia-ar02-head45 /bin/zsh \
  docs/research/integer-admissibility/coordination/\
2026-09-22-ar02-CDX1-02-files/code/run-full.zsh
```

- single process/checker at a time; no network or dependencies;
- target wall time: 10 minutes; terminate manually if still active at 20 minutes;
- target disk below 20 MiB and memory below 1 GiB;
- heartbeat every three seconds while a checker is active;
- stop as failure on compile error, nonzero exit, malformed JSON, coverage gap,
  histogram mismatch, overflow or unresolved case.

Status check:

```text
screen -ls
tail -f working_data/integer-admissibility/ar02-head45-verify/run.log
```

## Artifact map

- Original immutable package:
  `evidence/original-package/`
- Runtime workspace:
  `working_data/integer-admissibility/ar02-head45-verify/`
- Runtime log: `run.log`
- Radix output: `tree.json`
- Flat partial outputs: `flat-chunks/chunk-NN.json`
- Flat aggregate and comparison: `flat-aggregate.json`, `verification.json`
- Compact final review: `outcomes/verification.md`

## Terminal counters

Both implementations covered 1,073,741,824 roots with maximum first-failure
depth 482, zero overflow and zero unresolved cases. Their histograms agree with
each other and the retained package evidence. The flat pass completed all 32
disjoint $2^{25}$-root chunks. See `outcomes/verification.md`.
