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
