# COPPER1/01 run record

Bounded exact computation under the BI01 resource rule. Each run is recorded here before it starts; the outcome is appended after it ends.

## Run 1 — prerecorded 2026-12-18, before execution

- **Purpose.** Machine checks of the statements in COPPER1/01: the window lemma for pairs with a shared prime (integers and $\mathbb F_2[x]$), least digit counts of $x^n$ in polynomial bases, the ancestry of zero runs in $3^k$, the join identities of GCR1/01 §3.2, and the small cases.
- **Domain.** (A) $2^n$ in bases 10 and 6, $3^n$ in base 6, $1\le n\le2047$. (B) Every monic base $h\in\mathbb F_2[x]$ of degree 2 to 5, multiplier $x$, $1\le n<2^{14}$; multiplier $x+1$ for four bases. (C) $3^k$ in binary, $2\le k\le1500$, every maximal zero run of length at least 6. (D) Every odd start $n<2^{17}$, one join each. (E) $1\le k\le3000$.
- **Command.** `python3 run1.py > run1.out` in this directory. Python 3 standard library, exact integer arithmetic, one process.
- **Limits.** 30 minutes wall time, 8 GB memory. Expected: under two minutes. Run 1 of at most 8 for this seat in wave 1.
- **Predicates fixed in advance.** A: no $n$ below the proved bound. B: base $x^2+x$ has weight at least $\lfloor\log_2n\rfloor+1$ with equality at $n=2^k$. C, D, E: zero failures; in E the lists are expected to be $k\in\{1,2,4\}$ and $k\in\{1,2,3\}$.

**Outcome of run 1** (2026-12-18, 33 s wall, one process, peak memory small). Output: [run1.out](run1.out). A: no violation in any of the three pairs. B: base $x^2+x$ meets the bound with equality at every $n=2^k$, $k\le13$; the full table of least weights is in the output and summarised in the work file §5. C: 14,015 zero runs of length at least 6; 9,408 born from an alternating window in the row above, 4,607 continued from it, no failure. D: 65,536 joins, no failure. E: lists $\{1,2,4\}$ and $\{1,2,3\}$ as predicted, valuation formula without failure.

## Run 2 — prerecorded 2026-12-18, before execution

- **Purpose.** Freeze a constant for the gap conjecture of the work file §7: the longest run of zeros and the longest run of ones in the binary digits of $3^k$, against $\log_2k$.
- **Domain.** $16\le k\le30000$, every $k$. Statistic: $Z(k)$, $O(k)$ = longest run of zeros, of ones; report $\max Z(k)/\log_2k$, $\max O(k)/\log_2k$, the $k$ attaining them, and the largest $Z$, $O$ in each range $[2^i,2^{i+1})$. Control: the same statistic for a pseudorandom odd integer of the same bit length (Python `random.Random(20261218)`), one per $k$.
- **Command.** `python3 run2.py > run2.out`. Exact integers, standard library, one process.
- **Limits.** 30 minutes, 8 GB. Run 2 of at most 8.
- **Predicate fixed in advance.** The conjecture will be stated with the bound $3\log_2k$ if and only if no $k$ in the domain exceeds it; otherwise the violations are reported and no constant is frozen.

**Outcome of run 2** (2026-12-18, 92 s wall). Output: [run2.out](run2.out). No $k$ in $16\le k\le30000$ has a run of zeros or of ones longer than $3\log_2k$; the constant 3 is therefore frozen in Conjecture COPPER-1. Largest ratios: zeros 2.079 at $k=404$ (run 18), ones 2.128 at $k=26$ (run 10); pseudorandom control 3.191 (zeros, $k=26$) and 2.390 (ones, $k=58$). Per-range maxima are in the output and in the work file §7.

## Run 3 — prerecorded 2026-12-18, before execution

- **Purpose.** Machine checks of statements in COPPER1/01 that were proved by hand only: Lemma C on the window $[a+1,b)$ for runs of zeros and of ones; the balanced period blocks; Proposition F and the largest value of $r''-D_2(n')$ when $r'=1$ and $e'$ is odd; the second window of §4.1(a).
- **Domain.** (a) $3^k$, $2\le k\le1500$, every maximal run of zeros or ones of length at least 6 starting at a place $a\ge3$. (b) $c=1,\dots,6$, every $0<s<3^c$ with $3\nmid s$. (c) Every odd $n'<2^{20}$. (d) $k=2^vj$, $1\le v\le12$, $j$ odd below 200.
- **Command.** `python3 run3.py > run3.out`. Exact integers, standard library, one process.
- **Limits.** 30 minutes, 8 GB. Run 3 of at most 8.
- **Predicates fixed in advance.** Zero failures in (a), (b), (d) and in the congruence of (c). In (c) the statement $r''\le D_2(n')+3$ for $r'=1$, $e'$ odd is kept only if the largest observed value of $r''-D_2(n')$ is at most 3; the observed maximum is reported either way.

**Outcome of run 3** (2026-12-18, under 1 s wall). Output: [run3.out](run3.out). (a) 27,606 runs: 9,071 inherited, 18,535 born from an alternating window on $[a+1,b)$, no failure. (b) 728 fractions, no failure. (c) 524,288 valleys, congruence without failure; among the 174,763 with $r'=1$ and $e'$ odd the largest $r''-D_2(n')$ is 1 (at $n'=1$), so the stated bound with constant 3 is kept. (d) 1,200 exponents, no failure; $\lambda\equiv47677\pmod{2^{16}}$.

Three of at most eight runs used in wave 1. All code and outputs are candidate evidence: [run1.py](run1.py), [run2.py](run2.py), [run3.py](run3.py).
