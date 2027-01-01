# COBALT1 · FM01/08 · run record, wave 8

Each run is recorded here before it starts and its outcome appended after. At most eight runs in the wave, each within 30 minutes and 8 GB. Times are read from the clock (America/Los_Angeles). Commands are given relative to this directory. Environment: Linux, two cores, Python 3 (standard library), exact integer arithmetic.

## Run 1 · recorded at 23:54 (2026-12-31), before the run

**Purpose.** Conjecture S of the live file: the parity word of one orbit against its coin law.

**Domain.** Four words, each of length $J=300{,}000$, exact integers.
(a) Square-root tower, forward from $7+5\pi$: $e_t=1$ on an odd step. Coin: fair.
(b) The same point backward: $e_t=1$ on an odd inverse step (taken when $w<-\tfrac12$, tested as $(2a+1)^2<8b^2$). Coin: $q=1-1/\sqrt2$.
(c) Shortcut $5x+1$ from 7. Coin: fair.
(d) Control that must fail: the 18-cycle of the tower through $11+8\pi$, its word repeated. Coin: fair.

**Command.** `python3 run1.py > run1.out`. **Limits.** Ten minutes, 2 GB.

**Reported for each word.** The deviation $\mathrm{dev}(J)=(j_J-cJ)/\sqrt{Jc(1-c)}$ for coin $c$: its value at the end and its largest modulus over $10^3\le J\le3\cdot10^5$ with the place. Sample autocorrelations at lags 1 to 6. The variance of sums over blocks of 500, divided by $500c(1-c)$.

**Stated before the run.**
(i) For (a), (b), (c): the largest $\lvert\mathrm{dev}\rvert$ is at most 3.5.
(ii) For (a), (b), (c): every autocorrelation at lags 1 to 6 is within $\pm0.008$ (the standard error is 0.0018).
(iii) For (a), (b), (c): the block variance ratio lies in $[0.8,1.2]$ (600 blocks, standard error 0.058).
(iv) For (d): $\lvert\mathrm{dev}\rvert$ at the end exceeds 100.
(v) None of (a), (b), (c) closes into a cycle within the run.
A failure of (i), (ii) or (iii) on a tower word refutes S at this length.
