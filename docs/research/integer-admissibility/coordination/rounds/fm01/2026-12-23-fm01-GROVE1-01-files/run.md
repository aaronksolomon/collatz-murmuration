# GROVE1 · FM01 wave 1 bounded computation

Owned by [GROVE1/01](../2026-12-23-fm01-GROVE1-01-work.md). All dates Pacific. Candidate checks and data only. No integer cycle exclusion.

## Run 1 · registered 2026-12-23 before execution

- **Code.** [census.py](census.py), commit `88d92cc71ddfdbb7defd671240107d6c881e3333`, SHA-256 `54fdd34811c4335985e96230c2f2868744d2d2180763181d2b09d6f0e8c3e8f7`. Scratch copy identical. Source argument and held-out prediction in §§1–5, latest work commit `7470c34137048a2774e2f1805a7d5b1275ed82fd`. No installation, randomness, external execution or network. macOS, CPython 3.12.16 stdlib, one process. 240 seconds wall, RSS guard at 2 GB, within FM01 8 GB. Resident data bounded by at most one of two small boxes and per-row summaries.
- **Native inverse comparison.** At $q=3,5,7$ and both signs, count positive odd inverse paths from 1 with multiplicity at $1\le a\le B$ per edge. Save total and extendible residue counts by depth. $B=30$ and $B=tq$ through depth 3, $t=2,4,3$ respectively. At $B=tq-1$ use depths 21, 9, 11 respectively. This last branch is exploratory. Test the frozen plus-seven comparison of §1.3. An inaccessible root is a control for the local mark. Investigate a miss by conditioning on the next residue instead of tuning the window.
- **Near gains.** For the three integer slopes and tower ranks 2, 4, $1\le u\le32$, report successive improvements in the multiplicative distance to equality from either adjacent length, keeping exact signed determinant coordinates and absolute norms. Order via nested dyadic bounds only. No path search on these rows.
- **Row measurements.** Other maps $7x+1$ and both towers only. Nonzero positive native primitive cycles through shortcut length 18. Generate the lexicographically least rotations, verify total via the divisor identity, solve each positive real gap row by integral Cramer test, replay every retained word. Save length, weight, index, representative and word. Distinguish integral from cone membership. No inference beyond the bound.
- **Strip test and Q5.** Check every nonzero point in the native strip in half-open coefficient boxes of side 512 at rank 2 and 16 at rank 4. Check inverse of every edge by exact conjugate order, missing native predecessors, uniqueness, and decomposition into cycles or first-exit chains. Check quartic witness and absence of quadratic holes. Save counts, maximum exit time and cycle seeds. Exits alone have unknown fate. Any contradiction to the lemmas stops the claim for diagnosis. Empty census is a measurement only.
- **Operation.** In scratch `work`, launch `screen -dmS grove1fm01a /bin/zsh "$PWD/launch.zsh"` or the connected platform detached session if screen cannot start. Inspect `tail working_data/GROVE1/run1.jsonl` and `cat working_data/GROVE1/error1.log working_data/GROVE1/exit1`. Each count series, improved row, primitive length and box slice checkpoint is flushed to local JSONL. Failure includes witness or traceback. Save compact evidence here after completion.

Local launcher (replace the scratch path and Python executable when reproducing). The core command is `python3.12 -u census.py`.

```sh
cd '/path/to/work' || exit 1
/opt/homebrew/bin/gtimeout 240 python3.12 -u - > working_data/GROVE1/run1.jsonl 2> working_data/GROVE1/error1.log <<'PY'
import resource, signal, runpy, time
def guard(sig, frame):
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 2_000_000_000:
        raise MemoryError
start=time.monotonic()
signal.signal(signal.SIGALRM, guard)
signal.setitimer(signal.ITIMER_REAL, 0.5, 0.5)
runpy.run_path('census.py', run_name='__main__')
print('{"kind":"usage","seconds":%d,"rss_bytes":%d}' % (time.monotonic()-start, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
PY
echo $? > working_data/GROVE1/exit1
```

### Outcome, 2026-12-23

Completed once, exit 0. The screen launch left no session or output. Started the registered launcher via the platform session (43248) after checking absence of the log. One start event, 101 lines including completion, no stderr. Elapsed 1 second truncated, peak RSS 22,200,320 bytes. [Full JSONL](run1.jsonl) committed at `a528cff21f6c3572e908da4bbef082749b8bbd4f`. Local stderr and exit sentinel retained in scratch. Counters and compact interpretation below.

- Six signed comparisons at three caps. Held-out plus-seven 220, inside by one at the upper end. Controls plus-three and minus-three both 1,500 and plus-five 277. Minus-seven root inaccessible. The middle cap has exactly regular active levels on accessible roots. At the shorter cap the sign affects the finite counts.
- Five gain scans complete through weight 32. Primitive representatives 31,042 per system through length 18. Positive gap counts 4,079, 6,623, 246 for plus-seven, rank two and rank four. Integral counts 1, 3, 1, all native. The hit tuple lists weight, absolute index, coordinates and word.
- Rank two had 617 strip vertices and no missing native predecessor. Rank four had 3,588 strip vertices, 189 missing predecessors, 676 vertices on the resulting certified paths. Every recorded strip edge passed inversion, including exits. No claimed infinity follows from a finite exit by itself. Equality and interval arguments in the work file supply the proofs.
- The signed inverse and cycle counts are candidate data. The strip lemma and density theorem do not depend on this run. No follow-up under this registration.

## Run 2 · registered 2026-12-23 before execution

- **Domain and purpose.** Fourth-root tower only. Odd scalar starts $1,3,\ldots,415$. Check the first four odd steps, then invert from time four inside the strip for up to 256 edges. Compare every candidate to the forward rule and strip inequalities, with signs computed independently by two quadratic comparisons. A negative coefficient certifies departure from the native cone in reverse. A return identifies a periodic strip point. Retain unresolved endpoints and any contrary outcome. No conclusion from time alone. The count checks a finite residual case after the analytic bound in §5, using the scalar refinement to be given in the work file.
- [scalar.py](scalar.py), `bc50e38a5dca544c58f4aff7c176c4953a0895c6`, based on [§§3–6](../2026-12-23-fm01-GROVE1-01-work.md) at `24ecb3b43805877e7370b11beb6036b6db03cf45`. Scratch script identical. No dependencies or RNG. Environment and launcher as for run 1 with `scalar.py`, 60 seconds, same RSS guard, filenames `run2.jsonl`, `error2.log`, `exit2`. Detached platform session via `/bin/zsh "$PWD/launch2.zsh"` in scratch work, after screen was unavailable on run 1. Each start checkpoints the scalar, inverse depth, result and terminal vector. Check status by tailing the JSONL and reading stderr and the exit sentinel.

### Outcome, 2026-12-23

Complete, exit 0, no stderr, under one second and 18,644,992 bytes peak RSS. [All 208 certificates](run2.jsonl) at `e1f6fec3b90bcfc6697ee626af6ae551944c49e8`, plus completion and usage. All 208 reached a negative coefficient in reverse. No unresolved or periodic outcome. The longest took 59 inverse steps, for 247, with terminal vector $(3899585,130911,-114559,2129807)$. First case 1 took six, terminal $(-1,1,1,0)$. Candidate evidence, independent reproduction requested. Two of eight runs used this wave.

## Run 3 · registered 2026-12-23 before execution

Saved evidence validation only. [verify.py](verify.py) at `aeb4c9ddfa1e7cd255daab14eac0e532a820241b`, scratch identical, reading an identical local copy of [run2.jsonl](run2.jsonl) from `e1f6fec3b90bcfc6697ee626af6ae551944c49e8`. Verify the 208 odd starts in order, negative coefficient, terminal strip membership from a rational isolating interval of width $10^{-18}$, inverse length 1 through 59 and equality by forward steps alone to the formula in §7. Stop on any error or missing row. No new witnesses sought. The check does not certify the analytic bound or independence of review.

Same environment and local launcher as run 2, using `verify.py` and files `check3.log`, `error3.log`, `exit3`, 60 seconds, 2 GB RSS guard. Detached platform session via `/bin/zsh "$PWD/launch3.zsh"`. Flush counts every 32 certificates. Inspect the log and exit files.

### Outcome, 2026-12-23

Exit 0, no stderr. All 208 terminal points were in the whole-ring strip, outside the cone, and reached the specified time-four point after 2,981 forward steps in total. Cumulative counts (certificates, steps) were (32,320), (64,614), (96,1049), (128,1844), (160,2441), (192,2868), (208,2981). Under one second, peak RSS 19,415,040 bytes. Saved input SHA-256 `5fdf42d4bfecc93618856336bb2739e3e8321a539f762a4d49db7d946f87a9f6`. No active run. The logs remain in scratch and all inputs and counters are committed. Three registered operations including this validation.
