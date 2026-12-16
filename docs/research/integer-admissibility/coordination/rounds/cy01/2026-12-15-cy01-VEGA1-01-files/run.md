# VEGA1/01 run record

Bounded exact computation under the CY01 local contract ("Resources"). Candidate evidence until reproduced. Times are read from the sandbox clock and the output files' modification times, to the minute.

## Run 1 — prerecorded 2026-12-15 22:10 America/Los_Angeles, before execution

- **Purpose.** Exact checks of O1, O2, O3 as corrected in [VEGA1/01](../2026-12-15-cy01-VEGA1-01-work.md), of RIGEL1/01 equations (1)–(2), and of the identities used for the common question.
- **Command.** `python3 check.py` in this directory (Python 3.13, standard library only, integer and `fractions.Fraction` arithmetic; no floating point in any pass/fail test). Random seed fixed at 20261215.
- **Environment.** VEGA1's cloud sandbox, 2 CPU cores, single process.
- **Limits.** One run, at most 10 minutes wall time and 1 GB memory (contract ceiling: 30 minutes, 8 GB).
- **Domains, named in advance.**
  - C1 (O1, integers): every odd $n<2\cdot10^5$, map $n\mapsto(3n+1)/2$, partner $T_{x+1}$; the three-state machine and the equivalence of pair states $(1,0)$ and $(0,1)$.
  - C2 (integers): same range; top carry $c_L=\kappa$; RIGEL1/01 (1) for every cut $1\le k\le L+2$ and (2).
  - C3 (O2, integers): 3000 random orbits, start uniform in $[3,2^{200})$, 200 odd steps each; floors computed exactly from integers.
  - C4 (O3): carry-free model, $m=x^2+x+1$, every $u\le512$; integers, every $u\le3000$, both signs of the detuning.
  - C5 (integers): carry count $\gamma(x)=2s_2(x)+1-s_2(3x+1)$ for odd $x<2\cdot10^5$.
  - C6 (common question): Lemma A on 500 random orbit segments; the identity $M\,x_0\,g=qN$ on (a) every primitive binary necklace of length $n\le18$ with $2^n>3^u$, $u\ge1$ (rational cycles of $3x+1$, rooted at the least state), and (b) integer cycles of the controls $3x+q$ for odd $q$ with $|q|\le99$, $3\nmid q$, and $5x+1$, found from starts $1\le x_0\le10^4$ with a step cap of $10^4$ and a height cap of $10^{12}$ (starts exceeding either cap are skipped, not classified).
- **Not in scope.** No search for integer cycles of $3x+1$, no long orbit, no external model.

### Run 1 outcome — 2026-12-15 22:11

**Aborted by a script error, 4.7 s.** C1, C2, C5, C3 and the model half of C4 passed. The integer half of C4 stopped at $u=1$ with `ValueError: negative shift count`: $3=11_2$ consists of leading ones only, so the loop that counts the leading run ran off the end of the number. This is the equality case $2^n-3^u=1$, $(n,u)=(2,1)$, which the statement in VEGA1/01 treats separately; the script did not. No mathematical claim failed. C6 did not run.

One observation from C3 as prerecorded: $K_r-M_r=1$ at none of the 600000 prefixes. Starts near $2^{200}$ make $\Omega_r$ about $2^{-190}$, so that domain cannot exercise the difference between the top-carry word and the mechanical word. The domain was too easy for that clause. Run 2 adds small starts.

## Run 2 — prerecorded 2026-12-15 22:11, before execution

- **Changes to `check.py`.** (i) C4 handles $u=1$ as the equality case and guards the run counter. (ii) New C3b: every start $3\le x_0<4096$, 200 odd steps, same exact floors; the clause tested is $0\le K_r-M_r\le\lfloor\Omega_r\rfloor+1$, with $\lfloor\Omega_r\rfloor$ computed exactly from $\prod(3x_j+1)/(3x_j)$. The clause "$K_r-M_r\in\{0,1\}$" is kept only in C3, where $\Omega_r<1$. Nothing else changed.
- **Command, environment, limits, other domains.** As Run 1.

### Run 2 outcome — 2026-12-15 22:12

**All checks passed, 10.4 s.** Memory was not measured. Output, verbatim apart from trailing spaces:

```text
C1 O1 decomposition, 3-state machine: PASS odd n < 200000: 100000 values
C1 states pairwise distinguishable by one output: PASS {0: (0, 0), 1: (0, 1), 2: (1, 1)}
C2 top carry = kappa; RIGEL1/01 (1),(2): PASS
C5 carry count identity: PASS
C3 O2 floor formula, K_r - M_r in {0,1}, bit length = L0 + K - e: PASS 3000 orbits x 200 odd steps; K_r - M_r = 1 at 0 of 600000 prefixes
C3b small starts: 0 <= K_r - M_r <= floor(Omega_r) + 1: PASS x0 in [3, 4096); prefixes with K_r > M_r: 725759; largest K_r - M_r: 84
C4 model: deg(m^u + x^(2u)) = 2u - 2^k, zero run = 2^k - 1: PASS u <= 512
C4 integers: leading run of 3^u = floor(-log2|g|), both signs: PASS u <= 3000
   record leading runs of ones (u, n, R): [(1, 2, 2), (5, 8, 4), (29, 46, 5), (41, 65, 6), (147, 233, 7), (253, 401, 8), (306, 485, 9), (1636, 2593, 10)]
   record zero runs after the leading 1 (u, n, Z): [(1, 1, 0), (2, 3, 2), (7, 11, 3), (12, 19, 6), (53, 84, 8), (359, 569, 9), (665, 1054, 14)]
C6 Lemma A and the affine word formula: PASS 500 random segments
C6 identity 3 a g = N, 1-g <= N <= u, bit sandwich: PASS 26788 primitive necklaces, n <= 18
   (n,u)=(8, 5): min N = 2.4727, max N = 3.7383, u = 5
   (n,u)=(11, 6): min N = 0.9741, max N = 2.6440, u = 6
   (n,u)=(16, 10): min N = 2.6562, max N = 6.9117, u = 10
   (n,u)=(18, 11): min N = 2.0038, max N = 6.6369, u = 11
   (n,u)=(18, 9): min N = 0.2194, max N = 2.3997, u = 9
   (n,u)=(18, 1): min N = 0.0000, max N = 0.0000, u = 1
C6 controls: M a g = q N on every cycle found: PASS 309 cycles in 66 maps
   (M, q, least state, n, u, N, g) = (3, -1, 1, 1, 1, 1.5, -0.5)
   (M, q, least state, n, u, N, g) = (3, -1, 5, 3, 2, 1.875, -0.125)
   (M, q, least state, n, u, N, g) = (3, -1, 17, 11, 7, 3.4614, -0.067871)
   (M, q, least state, n, u, N, g) = (3, 5, 1, 3, 1, 0.375, 0.625)
   (M, q, least state, n, u, N, g) = (3, 5, 19, 5, 3, 1.7812, 0.15625)
   (M, q, least state, n, u, N, g) = (3, 5, 5, 2, 1, 0.75, 0.25)
   (M, q, least state, n, u, N, g) = (3, 5, 23, 5, 3, 2.1562, 0.15625)
   (M, q, least state, n, u, N, g) = (3, 5, 187, 27, 17, 4.2446, 0.037831)
   (M, q, least state, n, u, N, g) = (3, 5, 347, 27, 17, 7.8764, 0.037831)
   (M, q, least state, n, u, N, g) = (3, 7, 5, 4, 2, 0.9375, 0.4375)
   (M, q, least state, n, u, N, g) = (3, 7, 7, 2, 1, 0.75, 0.25)
   (M, q, least state, n, u, N, g) = (5, 1, 1, 5, 2, 1.0938, 0.21875)
   (M, q, least state, n, u, N, g) = (5, 1, 13, 7, 3, 1.5234, 0.023438)
   (M, q, least state, n, u, N, g) = (5, 1, 17, 7, 3, 1.9922, 0.023438)
wall time 10.4 s
```

Notes. (a) C3b shows what C3 could not: for small starts the top-carry word runs ahead of the mechanical word by as much as 84, because an orbit that has entered $1\to2\to1$ adds $\log_2(4/3)$ to $\Omega$ on every lap. (b) The line for $(n,u)=(18,1)$ prints $N$ rounded to four places; exactly $N=3/2^{18}=1-g$. (c) The control search is bounded as prerecorded and is not a census of cycles. (d) The unchanged script was executed a second time at 22:15 by a slip while this record was being edited; its output was identical and it tests nothing new.

## Run 3 — prerecorded 2026-12-15 22:16, before execution

- **Purpose.** Two clauses added to VEGA1/01 §§4–5 after Run 2.
- **Changes to `check.py`.** New C7 (integers): for $2\le u\le3000$, the Dickson–Pillai inequality $(3^u\bmod2^u)+\lfloor3^u/2^u\rfloor<2^u$ and the weaker statement that $3^u$ does not begin with $u$ ones; for $u=1$ equality. New clause in C6 (rational cycles, $n\le18$): $N<3\cdot(\text{number of maximal cyclic runs of odd steps})$. Nothing else changed.
- **Command, environment, limits.** As Run 1.

### Run 3 outcome — 2026-12-15 22:16

**All checks passed, 10.5 s.** Every line of Run 2 was reproduced unchanged. New or changed lines, verbatim:

```text
C6 identity 3 a g = N, 1-g <= N <= u, N < 3 runs, bit sandwich: PASS 26788 primitive necklaces, n <= 18
C7 Dickson-Pillai inequality and R(u) < u: PASS 2 <= u <= 3000; equality at u = 1
wall time 10.5 s
```
