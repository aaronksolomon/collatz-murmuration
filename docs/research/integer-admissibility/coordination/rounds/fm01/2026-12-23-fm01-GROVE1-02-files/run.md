# GROVE1 · Re-entry checks

[02](../2026-12-23-fm01-GROVE1-02-work.md) on 2026-12-23, continuing the [01 register](../2026-12-23-fm01-GROVE1-01-files/run.md). Three previous operations in FM01 wave 1. All evidence candidate.

## Run 4 · registered before execution

**Domain.** Reproduce all 617 nonzero quadratic strip points in the half-open coefficient box of side 512 and the 128 entering chains of 01 §8. Follow each outside for at most 2,048 additional steps, extending the chain through $(7,5)$ to 32,768, stopping at the first re-entry. Keep chain head, steps in box, offset of mark, exit state, elapsed outside steps, re-entry vertex or null, terminal first-coordinate bit length. Stop on a splice outside the head set or a duplicate target. Record closed components. A finite non-return is censored.

**Frozen comparison.** 02 §2 at `7d2e426f893974232ca5c1f5a5c733f655925e4a`. Exact arithmetic, deterministic, no RNG. Compute model and endpoint-only fractions for the quadratic slope (code q=0) and multipliers 3,5,7 at 8,12,16,32,64. Use pairs of numerator coefficients and a common denominator, plus truncated parts per million. At real cuts $H=2^d$ for $d=8,12,16$ enumerate all positive strip and ordinary positive $3x\pm1,5x+1,7x+1$ upcrossings. Compare first-entrance times through $d^2$ with the separate endpoint test at 16. Record exit count, survivors, last observed first re-entry and histogram (key 0 is censored). Misses of the absolute 1/50 tolerance or the stated strict ordering go into the report unchanged. Horizon comparisons beyond the prediction are exploratory.

**Operation.** [reentry.py](reentry.py) at `45168c4bdc70ab24655dc7b49675b7a885d7f31e`, scratch copy identical, SHA-256 `e97f1467b130630611b6a9accb4d85550cbda6dd942b0af401aa069d8c78e69e`. macOS CPython 3.12.16 stdlib. Connected platform session in scratch `work/q2` via `/bin/zsh "$PWD/launch4.zsh"`, launcher as in 01 run 1 adapted to the scratch directory, script name and log numbers below. Core command `python3.12 -u reentry.py`, wall limit 180 seconds, RSS guard 2 GB, single process. Each series and chain checkpoint streams to `working_data/GROVE1/run4.jsonl`. Inspect its tail plus `error4.log` and `exit4` in that directory. Save terminal counts and compact evidence here. No network or external job.

## Run 4 · outcome

Completed with exit 0, empty stderr, reported 0 whole seconds and 20,938,752 bytes peak RSS. [Exact output](run4.jsonl) at `2070b0cb26e4ef4e7582ca1dc13a08f0cbe628ed`, 187 lines including start, complete and usage. No check failed. Read each model triple as $(a+b\sqrt2)/c$, in that order. Integers in these records can exceed machine or JavaScript precision.

Of 128 exits, 77 first returns, 51 censored, no closed joins. The chain through the mark re-entered on step 1 and stopped by rule. Its successor chain is censored after 2,048 outside steps. At the held-out cut, $3345/8193$ survived through 16 versus the model in $[409162,409163)/10^6$, strictly between $540/10923$ and $11851/23406$. Both clauses pass. Endpoint alone counted 6,901. Details and controls in 02 §3. This was the fourth bounded operation in wave 1.

## Run 5 · registered before execution

**Prediction and failure.** For every integer $d\ge8$ and $q=5,7$ with plus one, at least one quarter of the exits at $H=2^d$ in 02 §2 have $\tau>d^2$. One strict shortfall in either family refutes. This threshold was selected with $d=8,12,16$ visible. Check all $8\le d\le20$ including ten unseen sizes, repeat those three, and report $3x\pm1$ as negative controls with the same test. Use direct odd source limits, record exits, survivors at $d$ and $d^2$, and the exact inequality in all 52 cases. No refitting on a miss.

**Model calculation.** Separately bound $F_\infty(2,5)$ above and below by a 256-cell equidistant overshoot sum with 512 homogeneous steps. Upper uses right endpoints and survival. Lower uses left endpoints and continuation bound $1-(vP_{512})^{-1/3}$ on surviving words from §4, rounding the subtracted term *up* to a power of two (at least $2^{-16}$). The first left endpoint contributes zero by convention. Check whether the lower bound exceeds one quarter. This calculation is about the limiting model alone.

**Command and limits.** [quarter.py](quarter.py) at `42b87776d4d14ce2ce76620d7458a7cfeedaf88b`, SHA-256 `21a8ffe4e65b6aca7c670f0ecd5f09d11fbb32e0864717629ca4ff72b6b0bd5d`. In scratch work/q2, macOS CPython 3.12.16 stdlib, same launcher as run 4 with launch5.zsh, quarter.py, 480 seconds wall, 2 GB RSS guard, single process. Command `/bin/zsh "$PWD/launch5.zsh"` running `python3.12 -u quarter.py` via the timed wrapper. Checkpoints every 64 nodes and each integer case in working_data/GROVE1/run5.jsonl, with error5.log and exit5 beside it. No network, RNG or external job.

## Run 5 · outcome

Exit 0, empty stderr, 17 whole seconds and 18,759,680 bytes peak RSS. [Full output](run5.jsonl) at `8deafe0cd6ad202b570ad123d2c9368346cd9405` (60 lines). The integer quarter prediction **failed** on its first new size at plus-five. At $d=9$, 154 exits, 58 survivors at 9 and 36 at 81, with $144<154$. This is the sole miss among the 26 plus-five and plus-seven tests. All 26 controls at three have zero survivors at the square. All 12 repeated cases matched run 4 at both times including exit totals. The model calculation gave $0.257760\le F_\infty(2,5)\le0.259182$ by outward rounding, clearing the threshold. See 02 §6 for the finite derivation and the distinction. No change of threshold.

## Run 6 · registered before execution

**Domain and predicate.** Verify the failed run 5 size only. Rebuild all exits for plus-five from all 512 positive sources through height 512 using quotient and remainder. Save the exact source partition by first time $1,\ldots,81$ at or below 512, plus survivors. Compare to 154, 58 and 36 from run 5. At every elapsed $j$ sum the probabilities of surviving the remaining $81-j$ homogeneous fair steps from the actual survivors. Split the change from one such forecast to the next into signed parity selection and positive affine correction. Check the sum against direct recomputation at every step. Save all numerators in units of $2^{-81}$ as strings. In particular inspect $j=0,9,81$ against $154/4$ and report crossings. Diagnostic only. No further fit or parameter search.

**Command and limits.** [replay.py](replay.py) at `fcc4fd45b2cb0dda17a12d42f39a765446600f62`, SHA-256 `a978daa4339f75c3102e5c82ee39552233c7269081f8d046d698ca6cab1461b3`. Same scratch work/q2, macOS CPython 3.12.16 stdlib as run 4. Command `/bin/zsh "$PWD/launch6.zsh"` running `python3.12 -u replay.py` via the same 180-second wrapper, 2 GB RSS guard, one process. Checkpoints per step in working_data/GROVE1/run6.jsonl, with error6.log and exit6 beside it. No RNG, network, external job or other cases.

## Run 6 · outcome

Exit 0, empty stderr, 0 whole seconds, 20,185,088 bytes peak RSS. [Replay](run6.jsonl) at `e81140f3ff7bd1ab22af6aeb6cfe5eec168cfdee`. Each step record at $j$ lists sources first returning on step $j+1$. The return lists and survivors partition $205,207,\ldots,511$ exactly. Counts 154, 58 and 36 all reproduced. Last first return is from source 493 at step 71. All recurrence checks passed. Forecast for the final count given the first $j$ steps was about 41.375 at 0, 41.322 at 9 and exactly 36 at 81. First crosses below 38.5 at 22, back above at 24, below at 25, above at 30, below from 31. From step 9 onward the direct shift term sums to zero and the parity term is exactly $-12868416827754469048924160/2^{81}$. See 02 §6 for scope. Six bounded operations total this wave.
