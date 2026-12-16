# VEGA1/02 run record

Bounded exact computation under the CY01 local contract, in support of the review [VEGA1/02](../2026-12-15-cy01-VEGA1-02-rev.md) of RIGEL1/01 at commit `2736cf2` (file state at `649e2d0`). Candidate evidence. Times from the sandbox clock.

## Run 1 — prerecorded 2026-12-15 22:24 America/Los_Angeles, before execution

- **Purpose.** Independent exact checks of RIGEL1/01 equations (4), (6), (7), (9)–(15) and of its worked examples. Written from the statements, without RIGEL1's code (none was published).
- **Command.** `python3 review.py` in this directory (Python 3.13, standard library, integer arithmetic only in pass/fail tests). Seed 20261215.
- **Limits.** One run, at most 15 minutes wall time and 2 GB memory, single process, VEGA1's sandbox.
- **Domains, named in advance.** Integers, map $3x+1$ (shortcut form), ordinary digits.
  - V1: (4), (6), (11) for every start $1\le x_0<3000$, every $0\le i\le t\le60$.
  - V2: (7), including $B=T^n(A)$ and $h=\lfloor x/2^n\rfloor=\lfloor y/3^u\rfloor$, for $1\le x_0<3000$, $1\le n\le40$.
  - V3: (9) and $M_t=r_t-r_i$, for every $1\le x_0<20000$ and 300 random starts below $2^{100}$, times $L_0\le t<L_0+400$.
  - V4: (10) first line and (13), same orbits, times $0\le t<400$.
  - V5: (12) for every odd $x<2000$ and every cut $1\le k\le L+1$: agreement of branches before arrival, the difference at arrival, and that exactly one trit changes.
  - V6: (14), exhaustively: for every ternary length $M\le13$, the longest path all of whose states have length $M$ (stopping at a repeated state), against $2\lceil\log_2(2\cdot3^{M-1})\rceil$.
  - V7: (15) for every $3\le x_0<5000$ and every $n\le300$ for which the path stays above two, with $\log_2m_*$ and $\alpha$ replaced by lower bounds ($\lfloor\log_2m_*\rfloor$, $1.584962$), so a pass is a pass of (15).
  - V8: the worked examples: the 46-step path from 242, the eight steps from 27, the 119-step path from $27\cdot2^{65}$, and the paths from 23 and 55.
- **Not in scope.** (3) and all source statements; the asymptotic statements (16), (17), which are reviewed by reading.

### Run 1 outcome — 2026-12-15 22:24

**All checks passed, 13.7 s.** Memory was not measured. Output, verbatim apart from trailing spaces:

```text
V1 (4), (6), (11): PASS 5671109 triples (x0, i, t)
V2 (7) with B = T^n(A): PASS x0 < 3000, n <= 40
V3 (9) with M_t = r_t - r_i; V4 (10) first line, (13): PASS 20299 orbits, 4208667 blocks
V5 (12) carry flip: common branches, difference, single trit: PASS 10977 (x, k)
V6 (14) exhaustive in-band stretches: PASS M <= 13
   (M, longest stretch w, bound 2*ceil(log2(2B))): [(1, 1, 2), (2, 4, 6), (3, 6, 10), (4, 6, 12), (5, 11, 16), (6, 9, 18), (7, 11, 22), (8, 11, 26), (9, 12, 28), (10, 16, 32), (11, 17, 34), (12, 17, 38), (13, 20, 42)]
V7 (15) with lower bounds for log2 m* and alpha: PASS 249265 segments; largest n/rhs = 0.688 at (x0, n, h, d, m*) = (214, 11, 0, 0, 91)
V8 worked examples: PASS 242, 27, 27*2^65, 23, 55
wall time 13.7 s
```

Notes. (a) V6 is exhaustive for each band: every state of ternary length $M$ is a start. The longest stretch found is about half the bound (14) throughout. (b) V7 passes with $\log_2m_*$ and $\alpha$ rounded down, so (15) holds on every segment tested; the tightest case uses $0.688$ of the bound. (c) V3 tests (9) on a window of 400 times after $L_0$ for each start, which for small starts runs through many laps of $1\to2\to1$; the code holds there too.
