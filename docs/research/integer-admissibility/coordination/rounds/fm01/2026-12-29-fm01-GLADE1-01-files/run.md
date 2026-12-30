# GLADE1/01 · FM01 wave 6 · Run record

## 1 · Independent audit of CYGNUS1/03 runs 9, 10 and 12 · 21:28 Pacific

**Registered before execution, 2026-12-29.** This is a replay to challenge two published finite panels and their interpretation. No fitted prediction. Source at `5e54578a`, [run record](../../xp01/2026-12-28-xp01-CYGNUS1-03-files/run.md), [run 9](../../xp01/2026-12-28-xp01-CYGNUS1-03-files/run9.out), [run 12](../../xp01/2026-12-28-xp01-CYGNUS1-03-files/run12.out). Independent [audit.py](audit.py) will be committed before launch.

- Enumerate every nonzero tuple in $[-3,3]^4$ under both critical signs for each quartic, using the source bases in order. No randomization. For the opposed system also check $u$ and $3u$ as named there. Reconstruct division via quadratic coordinates. Compare repetitions before index 100000, distinct cycles up to rotation, periods and odd counts, and first strict coordinate exit above $10^{40}$ (opposed) or $10^{60}$ (tower). Separate timeout. A difference in any published aggregate triggers investigation from the first divergent shell. Agreement certifies only this finite experiment.
- Follow the unresolved critical tower starts and the unresolved opposed critical starts of radius one to the common horizon 100000 without a cap. Retain first repeat if detected by then, odd count, range, and for opposed survivors the two exact binary orders of squared modulus. Compare stopped and fixed-time fractions. Check the reported narrow band and whether both opposed places are large on each survivor. Retain all outcomes, including reversals. No inference of infinite behavior.
- Command in this directory on the connected sandbox, Darwin, Python 3.12.16, standard library, one process. `UV_CACHE_DIR=../uv uv run --offline --no-project --python 3.12 python -u audit.py >audit.jsonl 2>audit.err` under `timeout 900`, platform background session. Memory ceiling 7 GiB, wall 900 s. Single-start state history only. Flush each start and emit progress by block, persist partial evidence locally. Check with `tail -n 2 audit.jsonl`. On resource limit stop and report coverage. Compact output here or in a linked evidence file. Large per-start logs local only.

**Run 1 outcome.** Startup failed before the first start, zero records. Darwin rejected the address-space limit with `ValueError`. [audit.py](audit.py) at `52f42e35` is unchanged.

## 2 · Darwin launcher for the same audit · 21:30 Pacific

Identical domains, tests and no discards as in 1. [runner.py](runner.py) imports the same panel functions. One start at a time, at most 100001 states, 7 GiB ceiling with abort at 5 GiB RSS checked every 0.1 s. Command `UV_CACHE_DIR=../uv timeout 900 uv run --offline --no-project --python 3.12 python -u runner.py >audit2.jsonl 2>audit2.err`. Same background environment and checkpoints. Inspect with `tail -n 2 audit2.jsonl`. Count the failed launch against the eight slots.

## 3 · Challenge the radius-three interpretation on the whole row · 21:32 Pacific

**Separate freeze before execution.** Baseline CYGNUS1/03 runs 8, 9 and 12 at `5e54578a`, GLADE1/01 at `0ce0a186`. Tested quantity is the number of primitive cycles anywhere in the order at exactly $2m$ steps and $m$ odd steps, for $1\le m\le13$. No box, no cutoff on state size. Tower $\alpha^2=\tau$ with $\mu=\pm\bar\tau$ and opposed $\beta=-1-i+i\tau$ with $\mu=\zeta\bar\beta^2$ for $\zeta=1,-1,i,-i$. Same residue and constant 1.

**Prediction.** At $m=13$ both the plus tower and the opposed twist $-i$ will have more than 1000 primitive cycles each, within a factor of two of each other. The minus tower and the two original opposed signs will have fewer than ten each. Each inequality is separately falsifiable. No discards. Large matched populations weaken the use of small boxes for C60. A large discrepancy calls for a local residue obstruction. A small count in both after matching would challenge the word/index estimate itself. Neither finiteness nor infinitude is on trial.

**Procedure.** [rows.js](rows.js), to be committed before execution. Exact BigInt ring arithmetic. Split into two halves by odd count, join complementary residues of the affine numerator using the adjoint of multiplication by the closing divisor. Remove repetitions using all proper divisor rows. Cross-check the total number of candidate words, divisibility by least period and exact multiplication back at each accepted root on row 26. On that row additionally count primitive cycles by least maximum absolute coordinate and keep an example. Stop on inconsistency, preserve completed rows. No random seed.

**Command and limits.** Connected V8 executing the committed source with a per-panel checkpoint callback, equivalent local command `node --max-old-space-size=1024 rows.js >rows.jsonl`. Six panels, at most 8192 half words per side and 10400600 pairs on the last row per panel. Cap 180 s, 1 GiB working target, no parallel jobs for this run. Flush each completed row to JSONL or the session store. Preserve the compact counts and witnesses in this directory. Run 2 has its own separate evidence.

**Run 3 outcome · 21:34.** Complete on V8 with [rows.js](rows.js) at `6ed8a87d`, 4046 ms. All 78 checks reached their endpoints. [Rows](rows.jsonl) list absolute index, rooted hits and primitive cycles, and for $m=13$ cumulative minima at radii 1, 2, 3, 5, 10, 100 and 1000. Of the 10400600 words there, T+ has 205712 hits and 7912 cycles, O-i has 238316 hits and 9166 cycles. T- and O+i each have two imprimitive hits. O+ and O- have none. Every frozen inequality holds. The on-cycle minima are distinct from eventual entry in the box audit. Separate cross-check next.

## 4 · Join starts to row 26 · registered 21:34

**Reconciliation check, no fitted prediction.** The contrast of six T+ cycles touching radius three with 46 reportedly reached needs a same-root test. At each critical tower sign and the opposed twist $-i$ take all 2400 nonzero starts in the same box. Test by independent exact forward iteration whether each reaches an exact length-26 cycle before first repeat at another period, strict coordinate exit above the earlier cap or index 100000. Record all least periods, the number of distinct length-26 cycles reached, minimum radius among their own points, and how many were reached only via tails. Discrepancies require a source or code audit. Agreement tests the distinction between entry and intersection. Keep all outcomes. Code [join.js](join.js) forthcoming, connected V8 with checkpoints per block, equivalent command `node --max-old-space-size=1024 join.js`. Limit 300 s, 1 GiB target. On timeout keep partial panels, report last completed block.

**Run 2 outcome.** [Panels](audit.jsonl), first six records. Normal exit, peak RSS 387170304 bytes. Full 14400 starts across panels. Published critical capped totals reproduced with the 46 correction. Fixed horizon follow-up on 44 and 188 tower starts and 80 and 52 opposed starts without earlier capped repeats. Treat the separate order and frequency summaries as preliminary until checked on fixed-time witnesses. Per-start logs remain in scratch.

**Run 4 outcome.** [Checkpoints](audit.jsonl) after the six panels. Source `99e525a0`, V8. Both towers complete. The 300 s stop fired at 900 of the 2400 opposed starts. No discards. The three periods in the opposed length-26 list have minima 11, 55 and 15. V8 checkpoints kept after each 100, with the selected 900 and final totals here.

## 5 · Finish the third panel · 21:41

Same domain and limits on iteration as run 4 for O-i, from the beginning. [scan.js](scan.js), V8 BigInt with constant-space repeat detection until an exact replay is needed. Equivalent `node --max-old-space-size=1024 scan.js`. Cap 480 s cumulative active execution, 1 GiB target. Checkpoints per 100 starts. Compare 900 with run 4, stop on contradiction, keep all evidence. No new prediction. Exits without repeat cannot hide a cycle. Slow fallback checks every state if no exit or early detection. A full panel separates the matched counts seen through tails from those on the row.

**Run 5 outcome · 21:42.** Complete, `ffb23112`, 20075 ms V8. The 900 checkpoint agrees. All 2400 nonzero starts, 2356 cap exits, 44 returns, no timeout. 39 starts reach three cycles of period 26 with minima 11, 55 and 15, the other five reach one cycle of period 16. A terminal checkpoint follows.

```json
{"name":"O-i","n":2400,"exits":2356,"timeout":0,"returns":44,"reach26":39,"periods":{"16":1,"26":3},"radii":[11,55,15],"witness":{"start":["-1","-2","-1","-3"],"tail":49,"point":["-6","6","-11","-8"],"best":"11"}}
```

For the outer loop the fast test is exact. A deterministic orbit that crosses the cap for the first time cannot have repeated earlier, since it would be confined to its pre-exit states. All non-exits are replayed with a full dictionary. The compressed odd step uses $j=(a+b-1)/2$, $q=j+c-d$ and returns $(1+j-2b-c-d,q+a+1,q,b-j+c+d)$ by expanding the step in [join.js](join.js).

## 6 · Fixed-time cross-check · 21:45

Check every tower sign and radius-one opposed critical sign at the original horizon, using V8 BigInt independent of Python, no extrapolation or selection by a terminal statistic. For T use every nonzero start through radius three. For O use every nonzero radius-one start. Record first repeated states before the same strict cap and index 100000. For the remainder, keep going without the cap to exactly step 100000, count odds, track extrema and compute exact binary orders in the opposed case. The second check need not track repeat detection after cap. Compare run 2's reported numerical ranges. If there is disagreement, retain both records, restrict the corresponding claim and give reproducible witnesses. No new prediction. Outputs independent of the phase census and confinement proofs.

[fixed.js](fixed.js) in connected V8, equivalent `node --max-old-space-size=1024 fixed.js`, panels may be invoked separately. Per-panel checkpoints, all starts accounted, one process, cap 480 s active execution in total, 1 GiB target. On timeout report coverage. Stop affected scientific use if inconsistent.

**Run 6 outcome · 21:48.** Complete. Source `5afc5749`, [fixed-time evidence](fixed.jsonl). Four V8 panels, O+ 10061 ms, O- 6587 ms, T+ 13445 ms, T- 39307 ms. Each row gives start index, odd count through step 100000, walk range, first exit index (zero for no exit), and for O the binary orders of the two squared moduli. Decode index in base $2r+1$ with least significant digit first, subtract $r$ coordinatewise, $r=1$ for O, 3 for T. The four panels give 364 records beyond the capped repeat population. Compare [audit.jsonl](audit.jsonl). All ranges of counts, walk spans and orders match run 2. For tied extrema the attached rows need not be the same. Run 6 does not test repetition after exit.

- T+ 2356 early repeats, 43 exits, 1 timeout. T- 2212 early repeats, 188 exits. All 231 exits exceed 60000 odd steps at the common horizon. T+ index 2300 has 50155 and no exit.
- O+ 80 exits. Index 6 has 49404 odd, span 1303, exit 2969, orders 13 and 1941. O- 28 early repeats, 52 exits. Index 32 has orders 6 and 905. These values disprove a uniform reading of the two-place size report in CYGNUS1/03 at 22:27.
- Six slots used including the failed startup. Run 4 partial, completed by run 5. No external execution.
