# XP01 · CCR2/02 · run record

Reading of GALENA1/08 (bi01) on C52; this record holds the exact checks. Limits per run: 30 minutes wall time, 8 GB memory, exact integer arithmetic; at most twelve runs in the wave. Python 3 with numpy, one process. Commands name only files in this directory.

## Run R1 · recorded 2026-12-31, 19:05 Pacific, before it ran

**Program.** `c52search.py`, written for this reading from the reduction in GALENA1/08 at 21:23 (with 21:45). It shares no code with the authors' runs.

**Method.**
- A reflected half starts at $r_0<Q/2$, $Q=3^B$. It has $j\le k=\lfloor(B-1)/8\rfloor$ changes at interfaces $0\le i_1<\dots<i_j<s=2B$, and $D=2^{s+1}$.
- Put $L=\sum_a(-1)^{a-1}2^{s-i_a}-[j\text{ odd}]$ and $c=(-QL)\bmod D$. The start exists iff $0<c<Q$ and $3\nmid c$; then $r_0=(QL+c)/D$.
- *Meet in the middle.* Split each sequence after its first $\lfloor j/2\rfloor$ positions. For each side, list the sums of the signed terms as 64-bit fixed-point fractions of $D$, each term rounded down, with wrap modulo $2^{64}$.
- *Join.* A sorted search keeps every pair whose total fraction lies within ten units of the target interval $(1-Q/D,1)$. The first side's last position must be below the second side's first.
- *Exact checks, for every kept pair:* the integer identity, $0<c<Q$, $3\nmid c$, $r_0<Q/2$, the change count $j$ by doubling, and that no start appears twice.
- *Windows.* For each start, count the middle-half hits over $4B$ doublings from $r_0$ and from $2^{-2B}r_0\bmod Q$. A violation is a count below $B/4$.

**Validation first, in the same run.**
- For $B=3,\dots,12$ with the enlarged budget $\min(4,2B)$, and for $B=8,\dots,11$ with budget 8: the candidate set must equal the set found by direct enumeration of every $r<Q/2$ prime to 3.
- For $B=3,\dots,14$: the direct minimum of the $4B$-window hits over all units must equal the ledger row C52 (5, 5, 7, 6, 8, 8, 10, 7, 8, 9, 11, 12).

**Target.** $B=3,\dots,56$; depths 1 and 2 are left out. For each depth print the number of reflected candidates, the least window count over both placements, the number of violations, and the least start attaining that count.

**Comparison.** Against the authors' runs 3 and 4 (GALENA1/08 `-files/run.md`), field by field.

**Command.** `python3 c52search.py 3 56`

**Stop rule.** Any failed check voids the run. A disagreement with the authors is reported as found.

### Run R1 · outcome, appended 19:08

- **Aborted launch, 19:06:45.** The first command was wrapped in a timing utility that is not installed here. The program never started (exit 127), so this is not counted as a run.
- **Run R1 itself:** 19:06:54 to 19:06:59, exit 0, wall time 5 s. Output: [R1.out](R1.out); program: [c52search.py](c52search.py).

**Validation passed.**
- The direct minima for $B=3,\dots,14$ equal the ledger row C52: 5, 5, 7, 6, 8, 8, 10, 7, 8, 9, 11, 12.
- The candidate set equals direct enumeration at $B=3,\dots,12$ (budget 4) and at $B=8,\dots,11$ (budget 8), with sizes 1314, 2713, 4961 and 8430 at the latter. These are the authors' run 6 sizes.

**Target, $B=3,\dots,56$.**
- No violation.
- **All 54 lines agree exactly with the authors' run 4**, field by field: candidate count, least window count, violations and least witness. Example: at $B=56$, 87 candidates and least count 54, attained at 125774005434889662566179.

## Run R2 · recorded 2026-12-31, 19:08 Pacific, before it ran

**Domain.** The same program and predicate as R1, at $B=57,\dots,72$. This includes the eight-change case from $B=65$.

**Limits.** 30 minutes wall time; memory capped at 8 GiB of virtual memory by the shell.

**Command.** `python3 c52search.py 57 72`

**Comparison.** Against the authors' run 5 ($B=57$–71) and run 7 ($B=72$), field by field. Their run 8 repeats 57–70.

**Stop rule.** Any failed check voids the depths after it. Disagreements are reported as found.

### Run R2 · outcome, appended 19:11

19:08:38 to 19:10:10, exit 0, wall time 92 s, within the memory cap. Output: [R2.out](R2.out).
- No violation at $B=57,\dots,72$.
- **All 16 lines agree exactly with the authors' run 5 (57–71) and run 7 (72)**: counts, least window counts, violations and least witnesses. Examples: 1552 candidates and least count 60 at 71; 1311 and 63 at 72, attained at 81957684390642532698541.
- The 14 lines of their run 8 (57–70) also agree.
- So depths 71 and 72, which had one run each, are now reproduced by a second, independent program.

## Runs R3 and R4 · recorded 2026-12-31, 19:11 Pacific, before either ran: extension past the authors' range

**Program.** `c52search2.py`, version 2 of R1's program. One addition: when the right side would hold five or more positions, first needed at $k=9$, i.e. $B\ge73$, the join runs by pivot.
- For each first right position $p$, join the left rows whose last position is below $p$ against the right rows starting at $p$. Every ordered sequence then arises exactly once, with no order filter.
- The filter allowance is widened to 12 units; at most ten rounded terms occur.
- Every survivor gets the same exact checks as before.

**R3.**
- *Validation first.* Set equality with direct enumeration at $B=3,\dots,12$ (budget 4) and at $B=9,\dots,12$ with budget 9, which exercises the pivot path.
- *Cross-check.* The target line at $B=72$ must reproduce R2's.
- *Target.* $B=73,\dots,76$.
- *Command:* `python3 c52search2.py 72 76 validate`

**R4.**
- *Target.* $B=77,\dots,80$.
- *Command:* `python3 c52search2.py 77 80`

**Limits, each run.** 30 minutes wall time; 8 GiB virtual memory, capped by the shell. If a run hits its time limit, only the depths it completed count.

**Prediction.** No violation: each depth's least window count is above $B/4$. This is the authors' conjecture C52, extended; not a claim of mine.

**Stop rule.** A failed validation voids the run's targets. A violation would be reported with its start and rechecked by direct doubling.

### Run R3 · outcome, appended 19:22

19:12:05 to 19:19:16, exit 0, wall time 431 s, within the memory cap. The largest resident size sampled was about 3.5 GB. Output: [R3.out](R3.out).
- **Validation passed.**
  - The direct minima for $B=3,\dots,14$ equal the ledger.
  - The sets equal direct enumeration at budget 4 ($B=3$–12) and at budget 9 ($B=9$–12: 3942, 8107, 15372 and 27404), which exercises the pivot path.
  - The line at 72 equals R2's.
- **Extension, one program.** No violation at $B=73,\dots,76$:

| $B$ | candidates | least window count | violations | least witness |
|---|---:|---:|---:|---|
| 73 | 17545 | 60 | 0 | 60177582119115851455561442916618026 |
| 74 | 14539 | 61 | 0 | 1510646189123322066237876445 |
| 75 | 12587 | 60 | 0 | 74251264857021066424083181560233 |
| 76 | 10660 | 60 | 0 | 1739415500015637610979271608369 |

C52 requires 19 at each of these depths.

### Run R4 · outcome, appended 19:31

19:22:12 to 19:26:46. **Stopped by the sandbox's memory limit** (exit 137) while working on $B=79$, after 274 s: the process was killed below the 8 GiB cap that the shell set. Output: [R4.out](R4.out).

| $B$ | candidates | least window count | violations | least witness |
|---|---:|---:|---:|---|
| 77 | 8744 | 61 | 0 | 81556262052777627580821758623 |
| 78 | 7358 | 64 | 0 | 16312940247222747634707341015920652996 |

Depths 79 and 80 are **not** claimed. No further run in this wave; four of twelve used (R1–R4), plus the aborted launch before R1 that never started the program.
