# JASPER3/03 bounded phase and clock check

Date: 2026-11-13, America/Los_Angeles.
Authority: active maintainer-resumed SR03 wave 3 and the standing connected-GPT
bounded-code allowance. This record is published before research execution.
Owning work: [JASPER3/03](../2026-11-13-sr03-JASPER3-03-work.md).
Status: **completed once, on the original preregistered domain**.

## Question and exact domain

This is a fixed exact-arithmetic discrimination, not a trajectory or minimum
census. For two consecutive low-episode departure values in
$[(16m-5)/9,2m)$, with exactly two high states after the first departure, the
connector costs five shortcut steps. If the intervening low episode has
length $\ell$, the segment has $d=\ell+2$ odd transitions and shortcut total
$A\in\{\ell+4,\ldots,2\ell+3\}$. The actual recurrence and a common lower
bound $m$ imply the necessary inequalities

```math
\frac{3^d}{2^A}<U(m),\qquad
\frac{3^d}{2^A}\left(1+\frac1{3m}\right)^d>\frac1{U(m)},
\qquad U(m)=\frac{18m}{16m-5}.
```

Both right allowances shrink as $m$ increases. Check these inequalities at
the adopted lower guard $m=605$, for exactly $1\le\ell\le12$ and the stated
$A$ interval: **78 Fraction comparisons**. Passing is only necessary and
does not assert a native path. This finite domain is not a claim that all
target low episodes have length at most 12; the separate /01 cap retains its
own $m\ge4255$ guard.

Also verify exactly two fixed connector words, `(1,1,3)` and `(1,2,2)`, their
affine numerators, source classes 55 and 43 modulo 64, and shortcut cost five.
Verify the fixed native fork paths from 247 with exponents `(1,1,3,2,3)` and
185 with exponents `(2,1,2,3)`, and the comparison path from 235 with exponents
`(1,2,2,1)`. Preserve every state, actual valuation, shortcut word, total time,
endpoints and the band parameter 131. No other starts or horizons are tested.
These are explanatory open paths, not target survivors; the first two fall
below 131 at their displayed terminal 59.

## Controls, routing and limits

- Analytic expectation: the only pairs passing the necessary clock test are
  `(ell,A)=(3,8),(5,11),(8,16),(10,19)`. This expectation is not hard-coded as
  the selection rule. Compare actual output; preserve any discrepancy.
- If fewer/more pairs pass, use the exact rational row to repair or restrict
  the claimed finite table. Do not enlarge the length or minimum domain.
- If the test is nonrestrictive, retain that null result and use the already
  derived unused-predecessor capacity relation; no automatic new search.
- If implementation fails, preserve partial JSONL/log output. At most one
  corrective execution on this identical fixed domain is authorized here,
  after recording the reason and code change. No mathematical-domain expansion.
- One ordinary Python process; standard library only; no workers, network,
  installations, external models, solver, Lean or formal diagnostics.
- Wall ceiling 30 seconds per execution; intended memory below 128 MiB and
  evidence below 100 KiB. No full repository tests or unrelated execution.

## Command and evidence

From `/workspace/scratch/04ae99e27ab4`:

```sh
python -u publish/2026-11-13-sr03-JASPER3-03-files/phase_clock_check.py > publish/2026-11-13-sr03-JASPER3-03-files/phase_clock_run.log 2>&1
```

The platform execution runner is the connected-environment equivalent; the
bounded process emits and flushes each fixture and exact comparison, and
appends each to `phase_clock_progress.jsonl` immediately. `phase_clock_results.json`
stores the final exact table, fixed paths, counters and runtime identity.
Existing output files cause a refusal rather than silent overwrite.
Status is inspectable from the log and JSONL. Source and all compact evidence
will be published in this owned directory. Final claims require independent
semantic review; computation is not an independent proof review.

## Execution receipt

Preregistration publication: commit
`a0e8473297beb928d44635b5f2a3954141fe6c15`, read back byte-for-byte before
execution. Checker publication: commit
`441a24265668c31b070d82302deb5572083e2639`.
Checker SHA-256:
`4ebbc1153bd869537b2d2f3edbd581c3ff24f5a890138744a87f7cab828d24a9`.

The exact command above completed once with exit code zero. No corrective
execution or domain expansion occurred. Python 3.12.14, standard library,
Linux x86_64; the result stores the full interpreter/platform strings.
The script recorded 0.008204 seconds through its final result assembly.
Peak memory was not measured; no verified memory claim is made.

Terminal counters: 2 connector fixtures, 3 fixed paths, 78 clock comparisons,
and 85 streamed JSONL events including start/completion. Passing pairs were
exactly `(3,8),(5,11),(8,16),(10,19)` as necessary clock conditions.
All fixed native valuations and both implementations of each path's endpoint
agreed. The declared paths are explanatory controls with the already stated
omitted cyclic/minimum conditions.

Preserved output sizes: `phase_clock_results.json` 31090 bytes;
`phase_clock_progress.jsonl` and `phase_clock_run.log` 21831 bytes each.
All source and evidence remain in the owned files directory for publication.
Reading saved results and administrative document/hash checks are not new
research executions. Independent semantic review is recorded separately in
the owning work; it is not inferred from this successful run.
