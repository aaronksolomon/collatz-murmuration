# ONEGA1/02 run record

Times are America/Los_Angeles, from the sandbox clock. Environment: the seat's own cloud sandbox, 2 CPU cores, Python 3.13 with the standard library, `numpy` and `scipy` (already present); exact arithmetic over $\mathbb F_2[x]$ with polynomials as bit masks, and exact rationals for every certificate check. **No SAT or SMT solver is present and package installs are refused in this sandbox, so the exception granted to ONEGA1 on the board (a solver, runs of 2 hours, 24 CPU-hours) was not used.** Every run is under the standing bound of 30 minutes and 8 GB. Each entry is recorded before its run and the outcome appended.

Rule of the wave: a certificate is checked by a program other than the one that found it. `check_cert.py` and `check_weights.py` import nothing from the finders and carry their own polynomial arithmetic, in a different representation (sets of exponents).

## Run T: the transducers, by closure

- **Recorded before run:** 2026-12-16 02:51.
- **Domain:** seven root cosets $h=KM^{j_0}A^q$: $T_{x+1}$ itself ($M=x+1$, $q=1$, $K=1$); $M=x^2+1$ with root $tA^2$; and $m=x^2+x+1$ with the roots of masks 35, 7, 107 ($q=4$), 403 ($q=16$) and 11 ($q=4$).
- **Predicate:** the closure of the root under both digits is finite (at most 64 states); the table of cells $(s',e,B,u)$. The tables for 35, 7, 107, 403 and 11 are compared, as sets of cosets, with those printed in BAIKAL1/01 §2 and TAHOE1/03 §§3–4, typed from the text.
- **Command:** `python3 build_tables.py systems.json > tables.txt`
- **Limits:** 1 minute.
- **Outcome (2026-12-16 02:52):** completed at once; `tables.txt`, `systems.json`. All seven closures are finite: 1, 2, 6, 4, 5, 5 and 8 states. **The five tables for $m$ are identical to the printed ones**, cell by cell and in the same state order: BAIKAL1/01 §2 (base 35) and TAHOE1/03 Proposition 15 (bases 7, 107, 403) and Proposition 17 (base 11). The table for $x^2+1$ is that of TAHOE1/03 Proposition 18.

## Run F: search for certificates of three classes

- **Recorded before run:** 2026-12-16 02:52.
- **Domain:** the seven transducers of Run T.
- **Predicate:** for each, (P) a potential $\varphi$ on states making $\deg A-\varphi$ monotone, by Bellman–Ford, or a cycle of gain of the wrong sign; the neutral part $N$ (edges on cycles of gain zero) and whether it branches; (V) where $N$ is a union of single cycles, the periodic point of each; (RM) for $k=1,\dots,4$ a reversible-with-mark certificate as defined at the head of `find_cert.py`, or the first condition that fails with its witness.
- **Command:** `python3 find_cert.py systems.json certs.json > find.txt`
- **Limits:** 2 minutes.
- **Outcome (2026-12-16 02:53):** completed at once; `find.txt`, `certs.json`. (The run was repeated once after a change to how digit words are printed; nothing else changed.) (P) A lower potential exists for $x^2+1$ and for bases 35, 7, 107, 403; for base 35 it is $\varphi=(-1,0,-1,0,-1,-2)$, BAIKAL1's potential up to a constant. $T_{x+1}$ has an upper potential instead. **Base 11 has neither:** the finder returns the cycle $2\overset1\to4\overset1\to6\overset0\to0\overset1\to1\overset1\to2$ of gain $-1$, which is the walk of TAHOE1/03 §4. (N) For $T_{x+1}$ and $x^2+1$ the neutral part is a single cycle; for the four good bases it has 11, 7, 9, 9 edges and spectral radius $\sqrt3$ per block. (V) Periodic points $c=0$ for $T_{x+1}$ and $c=t$ for $x^2+1$. (RM) **Found at $k=2$ for bases 35, 7, 107, 403**, with sections $\{0,2,4\},\{0,2\},\{0,2,4\},\{0,2\}$, two classes and $E=1$, and also for $x^2+1$; not found for base 11 with $k\le4$, where condition C1 fails at each $k$ with the witness printed.

## Run C: independent check of tables and certificates; exhaustive confirmation

- **Recorded before run:** 2026-12-16 02:53.
- **Domain:** `systems.json` and `certs.json` as written by Runs T and F. For the confirmation: every entry $(\text{root},MC)$, $C\ne0$, of degree at most 14 in the six systems other than $T_{x+1}$.
- **Predicate:** (1) every cell of every table, from the constants, by $q$ steps of $H$. (2) Each potential on each edge; each neutral edge tight and on a neutral cycle; each other tight edge on no tight cycle; the negative cycle of base 11. (3) Each countdown: the periodic point follows its cycle, and one block sends $c+xG$ to $c'+M^eG$. (4) Each RM certificate: conditions C1 to C5 for every parameter. (5) Confirmation by simulation: each entry is followed until it takes an edge outside $N$ (released), repeats a pair (captured), or passes 20000 blocks (undecided).
- **Command:** `python3 check_cert.py systems.json certs.json > check.txt`
- **Limits:** 15 minutes, 2 GB.
- **Outcome (2026-12-16 02:55):** completed in under a second, **no failure**; `check.txt`. Every cell, potential, countdown and RM certificate passes. Confirmation: in the five systems with a certificate ($x^2+1$; bases 35, 7, 107, 403) every one of the 8191 entries of degree at most 14 is released, none is captured or undecided. The longest release is $d-1$ blocks for $x^2+1$, and 6, 14, 30 blocks in the three bands of degree for each of the four bases, the same in all four. **At base 11, entries are captured at degrees 2, 6 and every degree from 8 to 14:** $1,0,0,0,1,0,6,3,4,12,22,40,107$ of the $2^{d-2}$ entries of degree $d=2,\dots,14$; none is undecided. The least captured entries are the masks 7 (degree 2), 121 (degree 6, the example of TAHOE1/03 Proposition 17), 511, 1015, 2023, 3647, 7307, 14455, 28735. "Released" at base 11 means only that the root loop is taken once more.

## Run W: ranking functions linear in the digits, at fixed degree (base 35)

- **Recorded before run:** 2026-12-16 02:55.
- **Domain:** base 35. For each degree $d$ from 2 to 14, every entry $(S_0,mC)$, $C$ odd, $\deg mC=d$, sampled every two blocks until it reaches $(S_0,\text{even})$.
- **Predicate:** existence of $\rho(S,A)=c_S+\sum_{i<d}w_{S,i}A_i$ with real coefficients, $S\in\{S_0,S_2,S_4\}$, that falls by at least 1 on every sampled transition. Found by linear programming in floating point (`scipy`, HiGHS); the answer is then made exact: rational weights, or a positive integer combination of transitions whose feature differences cancel.
- **Command:** `python3 lp_weights.py 2 14 weights.json > weights.txt; python3 check_weights.py weights.json > weights_check.txt`
- **Limits:** 10 minutes, 4 GB.
- **Outcome (2026-12-16 02:55), first invocation, rejected by the checker at two degrees:** the finder reported weights for $d\le6$ and witnesses for $d\ge7$, and `check_weights.py` accepted $d=2,\dots,12$ and **rejected the witnesses at $d=13,14$**. Cause: in the finder the common denominator was computed with `numpy` 64-bit integers and overflowed. The finder now uses Python integers. Second invocation, same command and limits, recorded 2026-12-16 02:55:
- **Outcome (2026-12-16 02:56):** completed in a few seconds; `weights.txt`, `weights.json`, `weights_check.txt`; the checker accepts every degree. **A ranking function linear in the digits exists for $d=2,\dots,6$ and does not exist for $d=7,\dots,14$.** The numbers of sampled transitions are $3,3,8,14,26,54,133,253,505,1018,2032,4048,8120$. At $d=7$ the witness is eight transitions with multiplicity one: steps 2, 3, 4 of the entry 233, step 0 of 139 and of 175, and steps 0, 1, 3 of 161 (masks). For larger degrees the witnesses have 17 to 44 transitions with large multiplicities; they are vertices returned by the solver and were not minimised.

## Run S: base 11 (TAHOE1/03 §§4, 8), and captured entries by degree

- **Recorded before run:** 2026-12-16 02:56.
- **Domain:** the eight-state table of base 11 as built in Run T and checked in Run C; root $h=YA^4$, $Y=x^3+x+1$. Entries $(0,mC)$, $C\ne0$, of degree 2 to 18.
- **Predicate:** (1) TAHOE1/03 Proposition 17: $38\to121$ by the loop, $121\to(1,60)\to(0,91)$, the printed sixteen-block cycle through $(0,91)$, the merger of $(0,121)$ and $(5,121)$ at $(1,60)$, nativeness; and the same by direct iteration of $H$ on $Y\cdot A^4$ without the table. (2) §8: the pair 121 and $93=121+x^2mt$. (3) For each degree, the number of entries that repeat a pair before taking the root loop again (captured), how many of them are native ($A(1)=1$), and the number undecided after 200000 blocks; the number of distinct cycles reached. (4) The least case, the entry $m$ of degree 2, by direct iteration of $H$.
- **Command:** `python3 base11.py systems.json > base11.txt`
- **Limits:** 20 minutes, 4 GB.
- **Outcome (2026-12-16 02:57):** completed in about 1 s, **no failure**; `base11.txt`. (1) Proposition 17 holds as stated, by the table and by direct iteration of $H$: the least return of $Y\cdot91^4$ is 64 steps and $Y\cdot121^4$ is not on that cycle. (2) $R(121)=91$, odd; $R(93)=100$ (mask), even; both by the route $0,1,0$ with $R(A)=1+m(A+1)/x^2$. (3) Captured entries of degree $2,\dots,18$: $1,0,0,0,1,0,6,3,4,12,22,40,107,205,183,108,119$ of $2^{d-2}$; native among them $1,0,0,0,1,0,2,3,4,6,14,20,57,106,95,59,98$; none undecided; the longest time to capture is 129 blocks. (4) The entry $m$ of degree 2 is the loop image of $Yx^4$, which is $f=x^5+x^2+1$; its orbit is eventually periodic with preperiod 2 and period 32 steps, at degree at most 15. This is a small-degree case of no weight: every start of degree at most 6 other than $a$ and $b$ is known to be preperiodic (import C3).

## Run E: every neutral path from the root is the beginning of an entry's run (base 35)

- **Recorded before run:** 2026-12-16 02:57.
- **Domain:** base 35; all paths of $n$ blocks from $S_0$ that avoid the loop, $1\le n\le14$.
- **Predicate:** the number of such paths; each is followed by exactly one residue class modulo $x^n$; and for each there is an entry $(S_0,mC)$ of degree at most $n+1$ that follows it, namely $A+x^nc$ with $c\in\{0,1,x,x+1\}$.
- **Command:** `python3 paths.py > paths.txt`
- **Limits:** 5 minutes, 2 GB.
- **Outcome (2026-12-16 02:58):** completed in a few seconds, no failure; `paths.txt`. The number of neutral paths of $n$ blocks from the root is $3^{(n-1)/2}$ for odd $n$ and $2\cdot3^{n/2-1}$ for even $n$, $n\le14$; each is followed by exactly one residue class modulo $x^n$, and each by an entry of degree at most $n+1$.

## Mutation check of the certificate checker (not a research run)

- **Recorded before run:** 2026-12-16 03:01.
- **What:** in a scratch copy outside the repository, three single changes to `certs.json` for base 35, one at a time: the class move of (other, $01$) from root to other; the word value $c_{01}$ from $t$ to $x$; the potential at state 5 from $-2$ to $-1$. And one change to `weights.json`: one multiplicity of the degree-7 witness from 1 to 2. Each time the checker is run.
- **Predicate:** the checker reports a failure in each case.
- **Limits:** 2 minutes.
- **Outcome (2026-12-16 03:02):** each of the four changes is rejected: condition C2 at state 2 on the word $01$; condition C1 at state 2 on the word $01$; the potential on the edge $(4,1)$; and the degree-7 witness no longer balances.
