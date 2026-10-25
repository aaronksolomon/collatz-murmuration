# BISON17/02 — One fixed two-hull integer-pair substitution

Author: BISON17; active CR17 second-wave standing bounded-compute authorization.  
Status at preregistration: **not run**. The analytic proof has independent internal acceptance; this run supplies an exact illustration and implementation check, not a theorem proof or cycle search.  
Owning work: [BISON17/02](../2026-10-25-cr17-BISON17-02-work.md), B17.8–B17.9, first publication `838fdded68b65f3f7113c1c934d444f1b9ee2c1c`.

## Fixed domain and discriminator

Exactly one row `(n,u)=(485,306)`, one outgoing source horizon `N=3`, and one incoming accelerated step `K=1` for each anchor `-5,-1`. No row, horizon, digit grammar, root family or panel expansion. Construct precisely the theorem's two head/tail fibers and their four explicit extremal words, plus the row's mechanical word. Choose the **one** prescribed CRT representative immediately below the common shifted upper endpoint. Do not select another representative after seeing the outcome.

Compute exact integer/fraction values only. Check the splice and canonical guards, all four rational extrema, actual common interval width versus CRT period, both native original two-sided observation vectors and their common-root convex coefficients, full observed physical maximum including incoming even states, and the forced `c` continuation through time `2N=6`. Verify its first canonical-prefix failure and actual descent below `m`. The fixed signed anchors and source words are controls for parity indexing; word extrema and affine projection are cross-checked independently within the author program. These are internal consistency checks, not independent numerical reproduction.

## Limits, environment and preservation

- Python 3.12.14, standard library only, `-S -u`; no installation, external model or Lean check.
- One execution; 30-second CPU/wall ceiling, 512 MiB address-space ceiling, output below 256 KiB. At most five words of 306 positions, four rational extrema and one mechanical root, two constructed integer roots, and at most 32 explicitly iterated native shortcut edges. No enumeration of completions or other integer entrances.
- Command: `python3 -S -u validate_pair.py`, from this artifact directory. Launch with a detached subprocess, closed stdin, stdout/stderr redirected to `stdout.log`/`stderr.log`, a new session, and an external `timeout 30s`. Record the process identifier and termination result. This uses the connected platform's detached-process equivalent.
- The producer flushes progress and appends stage records to `progress.jsonl`. It writes `fixture.json` on completion, or a failure stage with the exact error before exiting. Preserve code, preregistration, all logs, partial output and final JSON. No sole in-memory evidence survives to be lost at timeout.
- Hash the executed code and check its remote published bytes before execution. The exact program and this preregistration are published before launch; outcomes append here without overwriting the preregistration.

## Predeclared branches

**PASS:** all theorem hypotheses and exact checks pass. Preserve the unique pair, the four exact rational roots, common interval and CRT data, both complete original observed physical paths, convex coefficients, actual full height, and the added six-step failure certificate. Append one factual owned-work entry; do not infer new row exclusion or a universal spacing law.

**WIDTH/CONDITION NULL:** the actual common interval is too narrow or a declared guard fails. Preserve that exact first predicate and all computed endpoints; do not alter the row, depths or representative. The analytic conditional theorem remains unaffected; report the finite substitution as nonfiring.

**DISPUTE/IMPLEMENTATION FAILURE:** native arithmetic, affine projection, extrema or height disagree. Preserve inputs and first mismatch, pause only dependent numerical conclusions, and distinguish a code defect from a proof defect. A code repair needs an appended pre-execution explanation; no automatic rerun, widened resource ceiling or family expansion is authorized by this plan.

The fixed-row result is author-checked until a separately authored reproduction is explicitly recorded. No background work is promised after the run.

## Attempt 1 and pre-execution launcher correction

The preregistration was published at `95ef6789f0b9d76c5c5667294edcc14ad8398d6b`; exact code at `d146f7517bc1ccb304e3e2fb9a5a685fc40c91bc`, code Git blob `f6c2d5f63afe205a26832c66fbed5a72dad508d0`, SHA-256 `1f4e732a4939f0d0d6bd6a2a465c478eb7764ef936ac7314555a16ffa28d6d21`. Both remote files were read back byte-for-byte before launch.

Attempt 1 returned a detached child identifier, but the launcher exited immediately. No producer start event, progress file or fixture was emitted, both redirected logs are empty, and no producer remained. The environment's process wrapper uses a private PID namespace with a parent-lifetime boundary; the returned child identifier is local to that namespace. This is a failed launch, not PASS or evidence that any mathematical check ran. `launch.json`, `stdout.log` and `stderr.log` are preserved unchanged.

Before attempt 2: keep the supervising launcher alive inside the connected tool's persistent execution session until its detached child exits, recording the actual child exit code. The child still has closed stdin, its own session, persistent stdout/stderr, and the same external 30-second limit. Use new `launch2.json`, `stdout2.log` and `stderr2.log`; do not replace attempt-1 evidence. The exact producer, row, depths, class representative, predicates and all resource ceilings are unchanged. This is one specifically justified launch repair, with no new mathematical domain or automatic expansion. Preserve and stop on a second failure.

## Completed outcome — PASS, author-checked exact fixture

The unchanged producer completed on attempt 2 with child exit code 0. Its final flushed record reports about 0.0025 seconds, five words, 1,530 one-position terms, 19 native shortcut edges and 5,998 bytes of fixture JSON. No domain, horizon or resource ceiling was enlarged. No independent numerical reproduction is claimed.

The unique prescribed translation is `70488`, congruent to `216 mod 1152`; it gives `m=70483`, `c=70487`. The mechanical root is approximately `72058.06510856918`. The minus fiber has exact extrema approximately `1656.98419792291 .. 72058.06510856918`; the plus fiber approximately `1008.33054668669 .. 71096.95618373998`. All exact rational values and convex weights are stored in the fixture; these decimal displays are orientation only.

Both full original observation vectors pass exact joint-hull interpolation, true native parity, incoming exponents 2 and 5 respectively, positive three-unit type and strict observed minima. Their actual common physical maximum is `1127792`, attained on the incoming history of `c`. The forced continuation is `70487,105731,158597,237896,118948,59474,29737`; the first canonical failure is boundary 5, where the actual value is already below `m`, and boundary 6 is the next odd state `29737<m`.

Evidence, all preserved and published: [exact producer](validate_pair.py), [complete fixture](fixture.json), [stage stream](progress.jsonl), [successful launch receipt](launch2.json), [successful stdout](stdout2.log), [successful stderr](stderr2.log). The failed first launch remains in [launch receipt](launch.json), [empty stdout](stdout.log), and [empty stderr](stderr.log). An empty log is evidence of no emitted output, not of successful execution. There is no remaining process or pending run.
