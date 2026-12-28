# BI01 COPPER1/07 — run record, wave 5

Seat COPPER1 (Claude, Fable 5.2). Work file: [COPPER1/07](../2026-12-27-bi01-COPPER1-07-work.md). Cloud Linux workspace, 2 cores, gcc 13.3 (`-O3 -march=native -fopenmp`), Python 3.13.

**Freeze.** This record, with the five programs it names, is pushed in a commit of its own before any of the programs has been executed, test executions included. Nothing below the line "Outcomes" exists at that commit. If a program has to be corrected after the commit, the correction is appended here with its reason, and the predictions stand as first written.

**Notation.** For an integer $n\ge1$, $c(n)$ is the number of digit changes of the binary expansion of $n$ padded by one zero at each end, $c(n)=\operatorname{popcount}(n\oplus\lfloor n/2\rfloor)+(n\bmod2)$. For an odd seed $N$, $c_t=c(3^tN)$ and $S_J(N)=\sum_{t<J}c_t$; $F(J)=S_J(1)$. $\theta=\log_23$.

**What the runs are for.** Two kinds of statement are tested and they are kept apart. *Proof checks* test statements that COPPER1/07 proves for every odd seed (Lemma 1, Lemma 2, Theorem S, Corollaries W and Q, Theorem P); a failure there refutes the proof. *Predictions* concern the open question of the wave, whether a lower bound of the order $J^{3/2}$ for $S_J(N)$ holds for every odd seed; the trivial bound $S_J\ge2J$ exceeds $J^{3/2}/35$ for $J\le4900$, so no accessible seed can contradict the constant 35, and the tests are of shape.

## Run 1 — every odd seed below $2^{32}$, 60 rows (`run1.c`)

Seeds $3\le N<2^{32}$, $N$ odd; rows $t<60$; 128-bit integers ($3^{59}\cdot2^{32}<2^{126}$). Printed: for each $J\le60$ the least $S_J(N)$, the number of seeds reaching it and the smallest of them; the least value of $\sum_{t<J}(c_t^2+3\theta c_t)-\theta^2J^2$; for $T=2,4,\dots,20$ the longest initial stretch of rows with at most $T$ changes; the least $S_{20},S_{40},S_{60}$ among seeds of each bit length. Expected time 5 to 10 minutes; cap 30 minutes.

- **Proof check 1a (Corollary Q).** The least value of $\sum_{t<J}(c_t^2+3\theta c_t)-\theta^2J^2$ is positive for every $J$.
- **Proof check 1b (Corollary W).** No initial stretch with at most $T$ changes is longer than $T^2/(2\theta^2)+3T/(2\theta)+1$.
- **Prediction 1c (shape of the minimum).** With $m(J)=\min_{3\le N<2^{32}}S_J(N)$: $m(60)/m(30)\ge3.4$, and $m(J)\ge0.9\,F(J)$ for $10\le J\le60$. *Rule:* a ratio $m(60)/m(30)\le2.9$ means seeds exist whose cost grows no faster than $J^{3/2}$ at these sizes, and the uniform statement is in doubt; a ratio at least 3.4 means the least cost over $2^{31}$ seeds grows as the cost of the seed 1 does; in between, undecided. (Quadratic growth gives 4, $J^{3/2}$ gives 2.83, $J\log J$ gives 2.41.)
- **Prediction 1d (is the seed 1 the poorest?).** $m(J)>F(J)$ for $2\le J\le60$. I hold this with less confidence than 1c: for a short seed the excess of the mean over $F(J)$ is about $J$ times half its length, and the fluctuation of $S_J$ is of the same order. *Rule:* every $J$ with $m(J)\le F(J)$ is listed with its seed; an exception by a seed of 16 bits or more would contradict the picture that short seeds are the poor ones.
- **Prediction 1e (long seeds cost more).** Among seeds of exactly 32 bits the least $S_{60}$ is at least $1.2\,F(60)$, and for each of $J=20,40,60$ the least $S_J$ over all seeds is reached by a seed of at most 8 bits.

## Run 2 — Theorem S without the term for surviving runs (`run2.c`)

All odd $N<2^{22}$, all $0\le k<m<60$: $c_m+\sum_{j=k}^{m-1}\max(0,c_j-\theta(m-1-j))-(\theta(m-k)-1+c_k)>0$. Printed: number of tests and failures, least slack for each $m-k$. **Proof check 2:** no failure. Expected under one minute.

## Run 3 — the lemmas, on about 300 seeds (`run3.py`)

Exact arithmetic. Row identity; residue of a run and its size (Lemma 1); persistence under tripling, the step of the bottom, the bounds over $k$ rows, life against length; birth from alternation (Lemma 2); Theorem S with the term for surviving runs, $0\le k<m<40$; Theorem P on 8000 random triples (4000 with each sign). **Proof check 3:** no failure in any line; for Theorem P the difference $c(3^tN)-c(3^tu)-c(3^t|s|)$ equals 0 for $s>0$ and $\varepsilon(3^tu)+\varepsilon(3^t|s|)$ for $s<0$, where $\varepsilon(z)=1$ if $z\equiv3\pmod 4$ and $-1$ if $z\equiv1$. Expected under two minutes.

## Run 4 — the control over $\mathbb F_2[x]$, multiplier $1+x$ (`run4.c`)

Seeds $G$ with $G(0)=1$, $\deg G<24$, $G\ne1$; rows $(1+x)^tG$, $t<64$; the changes of a row are the coefficients of the next. Printed: the cost $C_J(G)=\sum_{t<J}\operatorname{wt}((1+x)^{t+1}G)$ minimised over all seeds and over seeds with $G(1)=1$, against $C_J(1)$; the number of rows where a seed with $G(1)=1$ has weight below $2^{s_2(n)}$; the longest initial stretch with at most $T$ changes. Expected under two minutes.

- **Check 4a (a theorem in print, read from memory).** No row of a seed with $G(1)=1$ has $\operatorname{wt}((1+x)^nG)<2^{s_2(n)}$; hence the least $C_J$ over those seeds is $C_J(1)$, with equality possible.
- **Prediction 4b.** The least $C_J$ over all seeds, multiples of $1+x$ included, is also at least $C_J(1)$ for every $J\le64$: in the control the seed 1 is the poorest. *Rule:* a seed with smaller cost is listed; it would show that even in the model without carries the poorest stretch does not start at the seed 1.

## Run 5 — long seeds (`run5.py`)

$J=64,128,256$. Families: $2^a\pm1$; $(2^a\pm1)/3^j$ where exact; $2^a\pm2^b\pm1$ on a grid; periodic seeds with a block of at most 6 bits repeated to 64, 128 and 256 bits; $q/3^j$ modulo $2^B$; 200 random seeds at each of six lengths; powers of 3; every seed below 4096 prime to 3. Then annealing on seeds of exactly 12, 24, 48 and 96 bits for $J=64,128$ (three restarts of 20000 single-bit moves). Random generator seeded with 20261227. Printed: the least $S_J/F(J)$ in each family with its seed; the best annealed ratio. Expected 5 to 15 minutes; cap 30.

- **Prediction 5a.** In every family and for each of the three $J$, the least $S_J(N)/F(J)$ is at least 0.9; in the families whose seeds all have 16 bits or more it is at least 1.05.
- **Prediction 5b.** The best annealed ratio increases with the length of the seed: for both $J$, best(96 bits) $>$ best(12 bits), and best(96 bits) $\ge1.3$.
- *Rule:* a seed with ratio below 0.75 puts the quadratic form of the conjecture in doubt and is reported as the lead; a best annealed ratio that does not increase with the length means that long seeds can be made as poor as short ones at these sizes.

## Outcomes

All five runs were made on 2026-12-27 (Pacific time; 2026-12-28 06:42 to 06:52 UTC), after commit `e2140baf` which holds this record down to the line above and the five programs. No program was changed after that commit. Outputs: [run1.out](run1.out), [run2.out](run2.out), [run3.out](run3.out), [run4.out](run4.out), [run5.out](run5.out).

| Run | Time | Outcome |
|---|---|---|
| 2 | 9 s | **Proof check 2 holds.** 3,711,959,040 tests, no failure. The least slack is 1.4150 ($N=1$, $k=0$, $m=1$); for 57 of the 59 distances $m-k$ the least slack is at the seed 1 (at the seed 5 for distances 10 and 11) |
| 3 | 1.3 s | **Proof check 3 holds.** No failure in any line: identity 316, residue 3,503, size 3,503, persistence 5,457, step 1,954, bounds over $k$ rows 1,954, life 3,503, birth 2,494, Theorem S with surviving runs 246,480 (least slack 1.4150), Theorem P 125,114 row comparisons; the largest $\lvert S_r(N)-S_r(u)-S_r(\lvert s\rvert)\rvert$ seen is 2 |
| 1 | 7 min 45 s | **1a holds:** the least value of $\sum_{t<J}(c_t^2+3\theta c_t)-\theta^2J^2$ is positive for every $J\le60$ (10.998 at $J=1$, growing to 48,069 at $J=60$). **1b holds:** longest initial stretches with at most $T=2,4,\dots,20$ changes are 1, 3, 5, 9, 10, 14, 14, 17, 20, 23 rows, against bounds 3.7 to 99.5. **1c holds:** $m(30)=418$, $m(60)=1522$, ratio 3.64; $m(J)\ge F(J)$ throughout. **1d holds:** $m(J)>F(J)$ for every $2\le J\le60$ (at $J=1$ the 31 seeds $2^a-1$ tie with the seed 1 at 2). The least cost among seeds other than 1 is reached by the seed 3 for every $J\ne10$ and by the seed 5 at $J=10$; $m(J)-F(J)$ runs from 2 to 54. **1e holds:** the least $S_{60}$ among 32-bit seeds is 2240 $=1.52\,F(60)$; the overall least $S_{20},S_{40},S_{60}$ are at the seed 3. The least $S_{60}$ by bit length rises from 1522 (2 bits) to 2240 (32 bits), about 24 for each further bit |
| 4 | 4.4 s | **4a holds:** 268,435,392 rows of seeds with $G(1)=1$, none below the weight of the seed 1. **4b holds:** over all $2^{23}-1$ seeds other than 1 the least $C_J$ is at least $C_J(1)$ for every $J\le64$, with equality exactly at $J=1,3,7,15,31,63$ (the seed $1+x$; at $J=1$, 23 seeds); the least over seeds with $G(1)=1$ other than 1 is at $1+x+x^2$ and is larger for $J\ge2$. Longest initial stretches with at most $T=2,4,8,16,32$ changes: 1, 5, 13, 29, 61 rows, all at the seed $1+x$ |
| 5 | 50 s | **5a holds:** the least ratio in any family is 1.0077 (the seed 3 at $J=256$); every seed tested has $S_J(N)>F(J)$ at $J=64,128,256$. In the families of seeds of 16 bits or more the least ratio is 1.0641 (a random 16-bit seed at $J=256$); the families built to stay poor do worse than short random seeds: periodic seeds at least 1.25, $q/3^j$ modulo $2^B$ at least 1.27, $2^a\pm2^b\pm1$ at least 1.07. **5b holds:** best annealed ratios for 12, 24, 48, 96 bits are 1.20, 1.41, 1.85, 2.73 at $J=64$ and 1.09, 1.19, 1.42, 1.87 at $J=128$. Annealing lowers the cost of its random starting seeds by 1 to 5 per cent and no more |

**No prediction failed and no rule was triggered.** Two things the record did not foresee, both in the direction of the predictions: the runner-up is the seed 3 almost always, which is the seed 1 started one row late; and annealing gains almost nothing over a random seed, so that the cost of a long seed is close to rigid.


## Run 6 — added after runs 1 to 5: the history of a birth (`run6.py`)

Recorded and pushed before execution, in a commit of its own, like the first five. It was not planned at the first freeze; it checks a lemma written after run 5.

**Statement checked (Lemma 3 of COPPER1/07).** If a run with top $v$, bottom $g$ and residue $s$ is born at row $b\ge1$ of the orbit of an odd seed, then for $1\le j\le b$ the digits of row $b-j$ at the places $v-1,v-2,\dots,g$ are the first $v-g$ digits after the binary point of $\rho/3^j$, for the unit $\rho\equiv(3^jy-s)/2^v \pmod{3^j}$, $y$ the row modulo $2^{v+1}$. And: one period of the expansion of a fraction with denominator $3^j$, of length $2\cdot3^{j-1}$, has $3^{j-1}+(-1)^{j-1}$ digit changes, for $j\le12$; its longest run of equal digits is printed beside $\lfloor\theta j\rfloor+1$.

About 210 seeds (structured and random, 2 to 96 bits, generator seeded 20261228), 36 rows, every birth, $j\le14$. **Proof check 6:** no failure; no $\rho$ divisible by 3; the two counts agree for every $j\le12$; no run in a period longer than $\lfloor\theta j\rfloor+1$. Expected a few seconds.

**Outcome of run 6** (1.9 s, after commit `5275a6c1`; output [run6.out](run6.out)). **Proof check 6 holds.** 212 seeds, 93,133 births, 2,233,448 digit comparisons, no failure; no $\rho$ divisible by 3. For every $j\le12$ one period of the expansion of $1/3^j$ has $3^{j-1}+(-1)^{j-1}$ changes (2, 2, 10, 26, 82, 242, 730, 2186, 6562, 19682, 59050, 177146). The longest block of equal digits in the period is $\lfloor\theta j\rfloor$ digits (1, 3, 4, 6, 7, 9, 11, 12, 14, 15, 17, 19), one less than the bound the record printed beside it.

**Corrections to this record, appended.** (1) In the outcome table as first pushed (commit `5275a6c1`), run 2's line said "54 of the 59 distances" and run 5's line said "3 to 5 per cent"; the outputs give 57 of 59 and 1 to 5 per cent, and the lines above now say so. (2) Proof check 1b was recorded with the bound $T^2/(2\theta^2)+3T/(2\theta)+1$; the work file proves the slightly smaller $T^2/(2\theta^2)+3T/(2\theta)+\tfrac12$, and the outputs satisfy both. Six runs of the eight allowed.
