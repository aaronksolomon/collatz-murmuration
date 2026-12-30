# GLADE1/01 · FM01 wave 6 · Run record

## 1 · Independent audit of CYGNUS1/03 runs 9, 10 and 12 · 21:28 Pacific

**Registered before execution, 2026-12-29.** This is a replay to challenge two published finite panels and their interpretation. No fitted prediction. Source at `5e54578a`, [run record](../../xp01/2026-12-28-xp01-CYGNUS1-03-files/run.md), [run 9](../../xp01/2026-12-28-xp01-CYGNUS1-03-files/run9.out), [run 12](../../xp01/2026-12-28-xp01-CYGNUS1-03-files/run12.out). Independent [audit.py](audit.py) will be committed before launch.

- Enumerate every nonzero tuple in $[-3,3]^4$ under both critical signs for each quartic, using the source bases in order. No randomization. For the opposed system also check $u$ and $3u$ as named there. Reconstruct division via quadratic coordinates. Compare repetitions before index 100000, distinct cycles up to rotation, periods and odd counts, and first strict coordinate exit above $10^{40}$ (opposed) or $10^{60}$ (tower). Separate timeout. A difference in any published aggregate triggers investigation from the first divergent shell. Agreement certifies only this finite experiment.
- Follow the unresolved critical tower starts and the unresolved opposed critical starts of radius one to the common horizon 100000 without a cap. Retain first repeat if detected by then, odd count, range, and for opposed survivors the two exact binary orders of squared modulus. Compare stopped and fixed-time fractions. Check the reported narrow band and whether both opposed places are large on each survivor. Retain all outcomes, including reversals. No inference of infinite behavior.
- Command in this directory on the connected sandbox, Darwin, Python 3.12.16, standard library, one process. `UV_CACHE_DIR=../uv uv run --offline --no-project --python 3.12 python -u audit.py >audit.jsonl 2>audit.err` under `timeout 900`, platform background session. Memory ceiling 7 GiB, wall 900 s. Single-start state history only. Flush each start and emit progress by block, persist partial evidence locally. Check with `tail -n 2 audit.jsonl`. On resource limit stop and report coverage. Compact output here or in a linked evidence file. Large per-start logs local only.

**Run 1 outcome.** Startup failed before the first start, zero records. Darwin rejected the address-space limit with `ValueError`. [audit.py](audit.py) at `52f42e35` is unchanged.

## 2 · Darwin launcher for the same audit · 21:30 Pacific

Identical domains, tests and no discards as in 1. [runner.py](runner.py) imports the same panel functions. One start at a time, at most 100001 states, 7 GiB ceiling with abort at 5 GiB RSS checked every 0.1 s. Command `UV_CACHE_DIR=../uv timeout 900 uv run --offline --no-project --python 3.12 python -u runner.py >audit2.jsonl 2>audit2.err`. Same background environment and checkpoints. Inspect with `tail -n 2 audit2.jsonl`. Count the failed launch against the eight slots.
