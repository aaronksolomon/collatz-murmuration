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

**Outcome of run 1, appended at 23:55.** The record was pushed first, in the commit that also carried the live-file entry stating the conjecture (`411c98a8`). 69 seconds, exit 0, [run1.out](run1.out). **All five clauses held.**

| word | odd share | coin | dev at end | largest dev, at $J$ | autocorrelations, lags 1 to 6 | block ratio |
|---|---|---|---|---|---|---|
| (a) tower, forward | 0.49905 | 0.5 | $-1.04$ | $-1.71$ at 117,527 | $+0.0005,+0.0017,+0.0001,-0.0006,-0.0037,+0.0025$ | 1.082 |
| (b) tower, backward | 0.29203 | 0.29289 | $-1.04$ | $+2.82$ at 52,149 | $-0.0023,+0.0012,+0.0010,+0.0016,-0.0012,+0.0002$ | 0.951 |
| (c) $5x+1$ from 7 | 0.49964 | 0.5 | $-0.40$ | $-2.22$ at 48,074 | $+0.0002,-0.0012,+0.0006,-0.0021,-0.0021,-0.0002$ | 0.967 |
| (d) 18-cycle | 0.38889 | 0.5 | $-121.7$ | | $+0.065,-0.169,\dots$ | 0.007 |

No word of (a), (b), (c) closed. The largest autocorrelation in modulus is 0.0037, two standard errors.

## Run 2 · recorded at 23:57 (2026-12-31), before the run

**Purpose.** A check by another seat's program of GROVE2's cutoff estimate (GROVE2/01 at 23:53): the share $F(X,H)$ of band points that have $b=\lfloor\log_2H\rfloor$ predecessor steps without crossing the height $H$, against a binomial tail.

**Domain.** Square-root tower, every native strip point with $X\le s<2X$, $X=2^K$, $K=16,20,24$; cutoffs $H=2^gX$, $g=1,2,3,4,6,8$; $b=K+g$ backward steps, each required to have height at most $H$. Exact integers (128-bit comparisons).

**Commands.** `g++ -O2 -o cut cut.cpp` (the binary is not kept); `cut 16 20 24 > run2.out`; `python3 run2b.py > run2b.out`. **Limits.** Five minutes, 1 GB.

**Reported.** For each $(K,g)$: the band population, the number passing, $F$, and $\Pr\{\mathrm{Bin}(b,r)\ge k\}$ for $r=1-1/\sqrt2$ at GROVE2's three thresholds $k_-=\lceil k_*-\log_M2\rceil$, $\lceil k_*\rceil$, $k_+=\lceil k_*+\log_M2\rceil$, with $k_*=\log_M(Xp^b/H)$.

**Stated before the run (GROVE2's statement, which I expect to hold).** For every $(K,g)$: $\Pr\{\mathrm{Bin}\ge k_+\}-b^{-1/2}\le F\le\Pr\{\mathrm{Bin}\ge k_-\}+b^{-1/2}$. The constant in front of $b^{-1/2}$ is taken as one; a failure by a small multiple of $b^{-1/2}$ would be a failure of my choice of constant and not of the estimate, and I will say which.

**Outcome of run 2, appended at 23:58.** Record pushed alone first (`e9a99e31`). Five seconds, exit 0; counts in [run2.out](run2.out), comparison in [run2b.out](run2b.out). **The clause held in all 18 rows.** But in all 18 rows $F$ lies **below** the binomial tail at $\lceil k_*\rceil$, by between 0.02 and 0.26, and in 15 of 18 below the tail at $k_+$ as well; the allowance $b^{-1/2}$ is between 0.18 and 0.24. Examples at $K=24$: $g=1$: $F=0.0396$ against tails 0.168 ($k_+$ and $\lceil k_*\rceil$) and 0.295 ($k_-$); $g=4$: $F=0.346$ against 0.439, 0.604, 0.604; $g=8$: $F=0.807$ against 0.762, 0.870, 0.940. Band populations 39,554; 632,873; 10,125,946.

## Run 3 · recorded at 23:59 (2026-12-31), before the run

**Purpose.** A check by a run of GROVE2's window statement (GROVE2/01 at 23:49, pair-read by me at 23:59): the largest number of visits to the band $[X,2X)$, $X=2^n$, within one forward window of $n$ steps is $(2\gamma+o(1))n$, $2\gamma=\log_M2=0.78644$.

**Domain.** Square-root tower, every native strip point with $X\le s<2X$ for $n=12,16,20,24$. For each, the number of times $0\le t<n$ with $X\le s_t<2X$, and the same count over $0\le t<4n$. Exact integers.

**Commands.** `g++ -O2 -o win win.cpp` (the binary is not kept); `win 12 16 20 24 > run3.out`. **Limits.** Five minutes, 1 GB.

**Reported.** For each $n$: the largest count in the window of $n$ steps and how many starts attain it; the largest count in $4n$ steps and how many attain it; the mean counts.

**Stated before the run.** (i) For each $n$ the largest count in $n$ steps lies between $2\gamma(n-\sqrt n)-3$ and $2\gamma n+4$ (that is: 3.7 to 13.4; 6.4 to 16.6; 9.2 to 19.7; 12.0 to 22.9). The additive constants are my guesses for the $o(n)$ terms; the statement proved is asymptotic. (ii) The largest count in $4n$ steps is at most $8\gamma n+8$ (four windows). (iii) The mean count in $n$ steps is below 6 at every $n$ (a typical start leaves the band upward).

**Outcome of run 3, appended at 00:00 (2027-01-01).** Record pushed alone first (`0e008479`). Seven seconds, exit 0, [run3.out](run3.out). **All three clauses held.**

| $n$ | band points | largest count in $n$ steps (starts attaining it) | $2\gamma n$ | largest in $4n$ steps (starts) | mean in $n$ steps | mean in $4n$ steps |
|---|---|---|---|---|---|---|
| 12 | 2,472 | 10 (5) | 9.44 | 24 (5) | 3.55 | 5.90 |
| 16 | 39,554 | 13 (9) | 12.58 | 34 (1) | 4.05 | 6.27 |
| 20 | 632,873 | 16 (14) | 15.73 | 41 (4) | 4.43 | 6.55 |
| 24 | 10,125,946 | 20 (2) | 18.87 | 52 (1) | 4.77 | 6.69 |

## Run 4 · recorded at 00:02 (2027-01-01), before the run

**Purpose.** The nearest control for run 3, on the integers: the same count for the shortcut $5x+1$ map ($x\mapsto x/2$ or $(5x+1)/2$). GROVE2's argument transfers word for word: $\log_5(x_t/X)$ rotates by $-\log_52$ at every step, the band is an arc of length $\log_52=0.43068$, and each word of length $n$ has exactly one start in $[2^n,2^{n+1})$.

**Domain.** Every integer $2^n\le x<2^{n+1}$, $n=12,16,20,24$. Visits to $[2^n,2^{n+1})$ at times $0\le t<n$ and $0\le t<4n$. Exact 128-bit integers; a value above $2^{100}$ stops the count for that start (it cannot return within the horizon) and is reported.

**Commands.** `g++ -O2 -o win5 win5.cpp` (the binary is not kept); `win5 12 16 20 24 > run4.out`. **Limits.** Five minutes, 1 GB.

**Stated before the run.** (i) For each $n$ the largest count in $n$ steps lies between $n\log_52-2$ and $n\log_52+2$ (that is: 5.17 for $n=12$, 6.89, 8.61, 10.34, each $\pm2$). (ii) The largest count in $4n$ steps is at most $4n\log_52+4$. (iii) The ratio of the largest count to $n$ is smaller than in the tower at every $n$ (tower: 0.83, 0.81, 0.80, 0.83).

**Outcome of run 4, appended at 00:02 (2027-01-01).** Record pushed alone first (`35151dbd`). Eight seconds, exit 0, [run4.out](run4.out). **All three clauses held.**

| $n$ | starts | largest count in $n$ steps (starts attaining it) | $n\log_52$ | largest in $4n$ steps (starts) | mean in $n$ steps |
|---|---|---|---|---|---|
| 12 | 4,096 | 6 (32) | 5.17 | 17 (3) | 2.36 |
| 16 | 65,536 | 7 (580) | 6.89 | 22 (1) | 2.67 |
| 20 | 1,048,576 | 9 (1,933) | 8.61 | 28 (1) | 2.99 |
| 24 | 16,777,216 | 11 (4,956) | 10.34 | 33 (4) | 3.23 |

Two starts at $n=24$ passed $2^{100}$; that can happen only after step 57, with fewer than 39 steps left and 75 halvings needed, so they cannot return within the horizon.
