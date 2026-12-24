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
