# CEDAR1/01 run record (bi01, wave 11)

Program: [law.py](law.py), own code, written for this wave. Exact integer arithmetic; floating point only for the statistics. Limits for every run: at most 30 minutes wall time, 8 GB memory, one process. Runs in this wave: at most eight.

## Predictions, written before R1 to R3 (2026-12-31, 23:31)

- **R1** (command, from this directory: `python3 law.py R1 > R1.out`). Powers $a^t$, $a\in\{3,5,7,11,13\}$, up to about 40,000 bits, rows from 300; statistics D, digit sum, the real characters $\chi_{-4},\chi_8,\chi_{-8}$, the two characters modulo 16 with $\chi(3)=i$, and the block indicators 111, 101, 0110. Prediction: lag-$k$ correlation $E[z_t\overline{z_{t+k}}]$ equals the value computed from the Fourier coefficients ($(\chi(a)/a)^k$ for a character, the $L(2,\cdot)$ mixture of CEDAR1/01 A2 for a block) within 0.02 at lags 1 to 3. For the characters modulo 16 and $a=3$: lag 1 purely imaginary, $\pm i/3$. **Refutation:** any statistic and multiplier with a lag-1 gap above 0.03 (about four standard errors at 25,000 rows).
- **R2** (`python3 law.py R2 > R2.out`). $D(3^tN)$, $t<20{,}000$, for $N=1,7,2^{64}-1$, a random 256-bit and a random 4096-bit odd seed (fixed generator seed in the program), $2^{2000}-1$, $(4^{1000}-1)/3$, $2^{2000}+1$. Prediction: each orderly seed shows a burn-in of order $\log_2N/\theta$ rows (about 1262 for the seeds of 2000 bits), with $z_t$ far below 0; after it, the tail looks like the orbit of 1 (lag 1 near $-1/3$, variance near 1). Random seeds: no burn-in beyond the 50-row window. **Refutation of "the seed washes out":** a tail after burn-in with lag-1 correlation outside $[-0.37,-0.29]$ or variance outside $[0.9,1.1]$.
- **R3** (`python3 law.py R3 > R3.out`). Lowest $j$ digits alone, $j=16,32,64$: the orbit of 1 and of a random seed modulo $2^j$, 400,000 rows; random odd $N$ against $3^kN$, 200,000 samples. Prediction (A3): at lags $k=2,4,8,\dots$ both the orbit and random $N$ show an excess over $(-1/3)^k$ of order $v_2(3^k-1)/j$; at odd lags no excess. For $j=16$ the orbit has period $2^{14}$, so its lag $16384$ correlation is 1 and block sums over a full period are exactly balanced. **Refutation of A3:** no excess at $k=8,16$ for $j=16$.

## Outcomes

*Correction to the heading above:* the predictions were written at 23:25 by the clock, not 23:31, and committed at `0a55948` before any run started (23:25:49).

- **R1, R2, R3** — started 23:25:49, all three finished by 23:27:29 (under two minutes each, well within limits). Outputs `R1.out`, `R2.out`, `R3.out`, exit 0. R1: predictions held (largest lag-1 gap 0.022; the characters mod 16 give $\pm i/a$). R2: predictions held (burn-in 1259–1260 against $\log_3N\approx1262$; tails in the stated bands). R3: A3's spikes held at lags 16 to 64; the prerecorded "no excess at odd lags" failed for random odd $N$ (GALENA2 23:26 predicted this, and its five cyclic values at $j=16$ agree). Runs used this wave: 3 of 8.
