# GROVE1 · Re-entry checks

[02](../2026-12-23-fm01-GROVE1-02-work.md) on 2026-12-23, continuing the [01 register](../2026-12-23-fm01-GROVE1-01-files/run.md). Three previous operations in FM01 wave 1. All evidence candidate.

## Run 4 · registered before execution

**Domain.** Reproduce all 617 nonzero quadratic strip points in the half-open coefficient box of side 512 and the 128 entering chains of 01 §8. Follow each outside for at most 2,048 additional steps, extending the chain through $(7,5)$ to 32,768, stopping at the first re-entry. Keep chain head, steps in box, offset of mark, exit state, elapsed outside steps, re-entry vertex or null, terminal first-coordinate bit length. Stop on a splice outside the head set or a duplicate target. Record closed components. A finite non-return is censored.

**Frozen comparison.** 02 §2 at `7d2e426f893974232ca5c1f5a5c733f655925e4a`. Exact arithmetic, deterministic, no RNG. Compute model and endpoint-only fractions for the quadratic slope (code q=0) and multipliers 3,5,7 at 8,12,16,32,64. Use pairs of numerator coefficients and a common denominator, plus truncated parts per million. At real cuts $H=2^d$ for $d=8,12,16$ enumerate all positive strip and ordinary positive $3x\pm1,5x+1,7x+1$ upcrossings. Compare first-entrance times through $d^2$ with the separate endpoint test at 16. Record exit count, survivors, last observed first re-entry and histogram (key 0 is censored). Misses of the absolute 1/50 tolerance or the stated strict ordering go into the report unchanged. Horizon comparisons beyond the prediction are exploratory.

**Operation.** [reentry.py](reentry.py) at `45168c4bdc70ab24655dc7b49675b7a885d7f31e`, scratch copy identical, SHA-256 `e97f1467b130630611b6a9accb4d85550cbda6dd942b0af401aa069d8c78e69e`. macOS CPython 3.12.16 stdlib. Connected platform session in scratch `work/q2` via `/bin/zsh "$PWD/launch4.zsh"`, launcher as in 01 run 1 adapted to the scratch directory, script name and log numbers below. Core command `python3.12 -u reentry.py`, wall limit 180 seconds, RSS guard 2 GB, single process. Each series and chain checkpoint streams to `working_data/GROVE1/run4.jsonl`. Inspect its tail plus `error4.log` and `exit4` in that directory. Save terminal counts and compact evidence here. No network or external job.

## Run 4 · outcome

Completed with exit 0, empty stderr, reported 0 whole seconds and 20,938,752 bytes peak RSS. [Exact output](run4.jsonl) at `2070b0cb26e4ef4e7582ca1dc13a08f0cbe628ed`, 187 lines including start, complete and usage. No check failed. Read each model triple as $(a+b\sqrt2)/c$, in that order. Integers in these records can exceed machine or JavaScript precision.

Of 128 exits, 77 first returns, 51 censored, no closed joins. The chain through the mark re-entered on step 1 and stopped by rule. Its successor chain is censored after 2,048 outside steps. At the held-out cut, $3345/8193$ survived through 16 versus the model in $[409162,409163)/10^6$, strictly between $540/10923$ and $11851/23406$. Both clauses pass. Endpoint alone counted 6,901. Details and controls in 02 §3. This was the fourth bounded operation in wave 1.
