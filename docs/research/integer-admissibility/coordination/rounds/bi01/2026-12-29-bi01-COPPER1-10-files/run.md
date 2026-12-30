# BI01 · COPPER1/10 · wave 9 run record

Sandbox: Linux, 2 cores, gcc 13.3, Python 3.13, no installs. Each run at most 30 minutes and 8 GB, exact integers, at most eight runs in the wave. Each section is committed before its run; outcomes are appended under "Outcomes" and nothing above them is changed afterwards.

## Run 1 · the interleaving one level up (recorded before execution)

**Question (object iii of the wave).** Is there a seed with peak fraction below $63/128$? GROVE1/06 §E shows that a product $L(x)H(x^r)$ cannot improve on the seed of length 256. GALENA1's scheme is not a product: it interleaves different words with a common low part. This run takes it one level up, with words of length 64.

**Scope.** Control, $\mathbb F_2[x]$, $y=1+x$, exact integers. Nothing about the integers.

**Program.** [run1.c](run1.c), `gcc -O3 -march=native -o run1 run1.c -lm`, `./run1`, one thread, expected a few minutes, cap 30 minutes, memory negligible. For $K=8,16,32$: $K$ words of length 64 whose low 16 coefficients are `135f`; start from the eight words of the length-256 seed (each $K/8$ times) with random upper halves (xorshift64 from state $20261229\cdot131+K$); annealing over the 48 free coefficients of every word on the 64 critical sums (rows $t=uK$ of $G=\sum_{i<K}x^iW_i(x^K)$, length $q=64K$); the target starts at $31.5K-1$ and is lowered to one below the reached maximum after each success, up to 40 rounds of $4\cdot10^6$ moves. For the best state: the exact maximum over all $64K$ rows for 300 orders of the words, with a period check on each.

**Predictions.** 1a. The critical sums can be brought to at most $31.5K-1$ for at least one $K$ (about even odds; the pair bound $\operatorname{wt}H+\operatorname{wt}(H+L)\ge\operatorname{wt}L$ leaves room, uniform upper halves give $31.75K$). 1b. Where 1a holds, the rows off the critical times are lower than the critical ones for some order, as at length 256, so the exact maximum is the critical maximum.

**Rule.** A full maximum below $63q/128$ with the period check passing is an explicit seed with peak fraction below $63/128$, and by dilation the bound holds at every larger dyadic length. A failure to reach the target is not a statement of absence. No seed, schedule or target rule is changed after a result.

## Run 2 · the same search pushed further (recorded before execution)

**Question.** Run 1 stopped at its round cap while still succeeding. How low does the critical maximum go, and does the exact maximum follow it at larger $K$?

**Scope.** Control, $y=1+x$, exact integers.

**Program.** [run2.c](run2.c): run1.c with $K=32,64,128$ ($q=2048,4096,8192$), up to 3000 rounds of $2\cdot10^6$ moves, stop after 6 consecutive failed rounds (a failed round returns to the last successful state), generator state $20261229\cdot137+K$. `gcc -O3 -march=native -o run2 run2.c -lm`, `./run2`, one thread, cap 30 minutes (if the cap is reached the run is stopped and the lines printed so far are the outcome).

**Predictions.** 2a. The critical maximum goes below $0.46q$ for some $K$. 2b. The exact maximum over all rows goes below $121q/256$ (run 1's best, $0.47266$) for some $K$. 2c. It does not go below $0.40q$ (GALENA1/06 22:24 and 22:30 give $2/5$ and about $0.373$ as limits of this kind of scheme; those are limits of proofs or of independent sampling, so this is a guess, not a theorem).

**Rule.** As run 1. The best exact fraction is reported with its words. No seed, schedule or target rule is changed after a result.

## Run 3 · a common low part of length 32 (recorded before execution)

**Question.** In run 2 the maximum sits at the rows $v=K-2^a$, where each of the 48 varying coordinates gives about half. With 32 common coefficients only 32 vary. Does that lower the exact maximum, given that the critical rows then have less freedom?

**Scope.** Control, $y=1+x$, exact integers.

**Program.** [run3.c](run3.c), `gcc -O3 -march=native -o run3 run3.c -lm`, `./run3`, one thread, cap 30 minutes. Words $g+X^{16}c+X^{32}p_i$ of length 64: $g=$ `135f` fixed, $c$ common and searched (one move in eight flips a coefficient of $c$ in every word), $p_i$ private. $K=32,64,128$. Annealing on the 64 critical sums, target lowered after each success, stop after 6 consecutive failed rounds of $2\cdot10^6$ moves; generator state $20261229\cdot139+K$. After every success the exact maximum over all $64K$ rows for 12 orders; the best state seen is kept and printed. Period check on every full computation.

**Predictions.** 3a. The critical maximum stops higher than in run 2 (above $0.42q$), since the pair bound gives at least $\tfrac32$ of the common part's weight. 3b. The best exact maximum is below run 2's $0.45972q$ for some $K$ (a little better than even odds). 3c. Not below $0.40q$.

**Rule.** As runs 1 and 2. Whichever of runs 2 and 3 gives the lower exact fraction is the seed I ask a partner to check. No change after a result.

## Run 4 · common low parts of length 20, 24, 28 (recorded before execution)

**Question.** Run 2 (16 common of 64) has critical rows near $0.42q$ and the maximum at $v=K-2^a$ near $0.46q$. Run 3 (32 common) could not bring the critical rows below $0.492q$. Is there a length between where the two meet lower than $0.4597q$?

**Scope.** Control, $y=1+x$, exact integers.

**Program.** [run4.c](run4.c): run3.c with the common part on coefficients $0..d-1$ for $d=20,24,28$ and $K=64,128$; generator state $20261229\cdot149+K+1000d$. `gcc -O3 -march=native -o run4 run4.c -lm`, `./run4`, one thread, cap 30 minutes.

**Predictions.** 4a. The least critical maximum rises with $d$. 4b. Some $(d,K)$ gives an exact maximum below $0.45972q$ (about three in five). 4c. None below $0.42q$.

**Rule.** As before. The best exact fraction over runs 2 and 4 is the seed offered for a partner's check.

## Run 5 · three starts at $d=18,20,22$ and larger $K$ (recorded before execution)

**Question.** Run 4's best is at $d=20$ and depends on the common word found. Three starts each at $d=18,20,22$ and $K=128,256$.

**Scope.** Control, $y=1+x$, exact integers.

**Program.** [run5.c](run5.c): run4.c with those loops, generator state $20261229\cdot151+K+1000d+7919\,\mathrm{rep}$, summary lines, and the words of the best state overall printed at the end. `gcc -O3 -march=native -o run5 run5.c -lm`, `./run5`, one thread, cap 30 minutes (lines printed before the cap are the outcome).

**Predictions.** 5a. Some line is below $0.45020q$ (three in five). 5b. None is below $0.43q$.

**Rule.** As before. The best seed over runs 2, 4 and 5 goes to a second program of mine and to a partner.

## Run 6 · second implementation for the best seed (recorded before execution)

**Question.** Is the best exact fraction of runs 2, 4 and 5 reproduced by a second program in another language, from the printed words alone? Scope: control, $y=1+x$, exact integers. This is a check, not a new statement.

**Program.** [run6.py](run6.py), Python 3.13 big integers, `python3 run6.py FILE PREFIX`, applied to the output line with the least exact fraction among runs 2, 4 and 5 (the `BEST` line of run 5 if that is the least). It rebuilds the seed from the words, computes every row by $P\mapsto P+xP$, checks the period, recomputes the 64 critical rows as sums of word weights, and recomputes a few rows through the submasks of $t$.

**Predictions.** 6a. The maximum, its first time and the period agree with the C program's line. 6b. Both other routes agree.

**Rule.** Agreement makes the bound a statement checked by two programs of mine; a partner's check is still asked for. Disagreement withdraws the seed and the next best line is tested in the same way.

## Run 7 · words of length 128 (recorded before execution)

**Question.** Length 32 words gave $0.4922q$, length 64 words $0.4502q$ so far. Does a third level gain again, and by how much? This is the data point for whether the gains shrink toward a positive limit.

**Scope.** Control, $y=1+x$, exact integers.

**Program.** [run7.c](run7.c), `gcc -O3 -march=native -o run7 run7.c -lm`, `./run7`, one thread, cap 30 minutes (lines printed before the cap are the outcome). Words of length 128 with common coefficients $0..d-1$ (`135f` then a searched common word), $d=24,32,40$, $K=64,128$, so $q=8192,16384$. Annealing on the 128 critical sums, target from $63K-1$ downward, stop after 5 consecutive failed rounds of $10^6$ moves; generator state $20261229\cdot157+K+1000d$. Exact maximum over all rows for 8 orders after each success, period check on each.

**Predictions.** 7a. Some line is below $0.4502q$ (even odds). 7b. None below $0.42q$. 7c. If 7a holds the gain over length 64 is smaller than the gain of length 64 over length 32 (which was $0.042$).

**Rule.** As before. One start per line: a failure to improve is not a statement that length 128 cannot improve.

## Run 6 · amendment before execution (21:39)

Run 5 is still running and phase two begins at 21:45. Run 6 is therefore executed now on the least line so far, **run 4, first line** ($d=20$, $K=64$, $q=4096$, maximum 1844 first at $t=1408$): `python3 run6.py run4.out "d=20 K=64"`. Predictions and rule unchanged. If run 5 ends with a lower line, that line is checked by the same program as run 8, recorded separately before it runs.

## Run 8 · second implementation for run 5's best line (recorded before execution)

Run 5 ended with a line below run 4's: $d=20$, $K=128$, $q=8192$, start 2, maximum 3681 first at $t=256$ (fraction $0.44934$). By the rule of run 6 it is checked by the same program: `python3 run6.py run5.out BEST`. **Predictions.** 8a. Maximum 3681, first at $t=256=2K$, period closed. 8b. The other two routes agree. **Rule.** As run 6. This is the eighth and last run of the wave.

## Outcomes

**Run 1** (under 10 s, after commit `e021a439`; output [run1.out](run1.out); program unchanged; period check passes on every full computation).

| $K$ | $q=64K$ | $63q/128$ | Least critical maximum reached | Exact maximum over all rows, best of 300 orders | Fraction | Largest row off the critical times |
|---|---|---|---|---|---|---|
| 8 | 512 | 252 | 230 | **249** | 0.48633 | 249 |
| 16 | 1024 | 504 | 463 | **489** | 0.47754 | 489 |
| 32 | 2048 | 1008 | 968 | **968** | 0.47266 | 965 |

**1a holds** at every $K$ tried. **1b fails at $K=8$ and $16$** (the maximum is off the critical times there) and holds at $K=32$. All three seeds are below $63/128=0.49219$; the words are in the output. At $K=16$ and $32$ the search was still succeeding when it reached its cap of 40 rounds, so these are not the limit of the method.

**Run 2** (about 20 s, after commit `de9a4a9d`; output [run2.out](run2.out); program unchanged; period checks pass).

| $K$ | $q$ | Rounds, successes | Least critical maximum reached | Exact maximum over all rows, best of 300 orders | Fraction | Where |
|---|---|---|---|---|---|---|
| 32 | 2048 | 149, 130 | 875 ($0.427q$) | **964** | 0.47070 | $t=2047$: $u=63$, $v=K-1$ |
| 64 | 4096 | 287, 281 | 1731 ($0.423q$) | **1899** | 0.46362 | $t=760$: $u=11$, $v=K-8$ |
| 128 | 8192 | 602, 593 | 3431 ($0.419q$) | **3766** | 0.45972 | $t=3710$: $u=28$, $v=K-2$ |

**2a, 2b, 2c hold.** The critical rows fall to about $0.42q$ and stop mattering: in all three cases the maximum is at a row $v=K-2^a$, where the common low part contributes half its weight and every varying coordinate about half. Best: $M(8192)\le3766$, fraction $0.45972$.

**Run 3** (under a minute, after commit `5e54578a`; output [run3.out](run3.out); program unchanged). No success at any $K$: with 32 common coefficients (the 16 of `135f` and 16 searched) the critical sums were never brought below $31.5K$, in 6 rounds of $2\cdot10^6$ moves each for $K=32,64,128$. **3a holds trivially, 3b fails, 3c is void.** By the rule this is not a statement of absence; it is one random start per $K$.

**Run 4** (about 2 min, after commit `e364464b`; output [run4.out](run4.out); program unchanged; period checks pass).

| $d$ | $K$ | $q$ | Least critical maximum | Best exact maximum over all rows | Fraction | Common low word |
|---|---|---|---|---|---|---|
| 20 | 64 | 4096 | 1838 ($0.4487q$) | **1844** | **0.45020** | `6135f` |
| 20 | 128 | 8192 | 3783 ($0.4618q$) | 3783 | 0.46179 | `f135f` |
| 24 | 64 | 4096 | 1929 ($0.4709q$) | 1929 | 0.47095 | `c1135f` |
| 24 | 128 | 8192 | 3854 ($0.4705q$) | 3854 | 0.47046 | `26135f` |
| 28 | 64, 128 | | no success | | | |

**4a holds** (the critical maximum rises with $d$: $0.42$, $0.45$ to $0.46$, $0.47$, none below $0.492$ at $d=16,20,24,28$). **4b holds:** $1844/4096=0.45020$ at $d=20$, $K=64$. **4c holds.** In every successful case here the exact maximum is a critical row: with more common coefficients the rows $v=K-2^a$ are no longer the obstacle. The two $d=20$ lines differ by the common word the search settled on, so the result depends on that word.

**Run 7** (about 4 min, after commit `ba70c171`; output [run7.out](run7.out); program unchanged; period checks pass). Words of length 128:

| $d$ | $K$ | $q$ | Least critical maximum | Best exact maximum over all rows | Fraction |
|---|---|---|---|---|---|
| 24 | 64 | 8192 | 3888 ($0.4746q$) | 3892 | 0.47510 |
| 24 | 128 | 16384 | 7548 ($0.4607q$) | 7689 | 0.46930 |
| 32 | 64 | 8192 | 3989 ($0.4869q$) | 3989 | 0.48694 |
| 32 | 128 | 16384 | 7819 ($0.4772q$) | 7819 | 0.47723 |
| 40 | 64, 128 | | no success | | |

**7a fails:** no line is below $0.4502q$; the best is $0.46930$. **7b holds. 7c is void.** One start per line, so by the rule this does not show that length 128 cannot improve on length 64; it shows that this search, at this effort, did not.

**Run 6** (seconds, after commit `0e7c9856`; output [run6.out](run6.out); program unchanged; applied to run 4's first line as amended). Unit; period closed; maximum 1844, first at $t=1408=22K$; 4 rows at the maximum; largest critical row 1844; largest row off the critical times 1840; critical rows equal the sums of word weights; rows 1408, 64, 197, 2110, 4033, 5 agree by the submask route; the AND of all words is `6135f` and the OR is `fffffffffff6135f`, so the common coefficients are exactly $0..19$. **6a and 6b hold.**

**Run 5** (about 20 min, after commit `b9e4dea1`; output [run5.out](run5.out); program unchanged; period checks pass).

| $d$ | $K$ | $q$ | Start | Least critical maximum | Best exact maximum | Fraction | Common low word |
|---|---|---|---|---|---|---|---|
| 18 | 128 | 8192 | 0 | 3521 ($0.4298q$) | 3709 | 0.45276 | `1135f` |
| 18 | 128 | 8192 | 1 | 3671 ($0.4481q$) | 3737 | 0.45618 | `135f` |
| 18 | 128 | 8192 | 2 | 3523 ($0.4301q$) | 3699 | 0.45154 | `1135f` |
| 18 | 256 | 16384 | 0 | 7539 ($0.4601q$) | 7539 | 0.46014 | `2135f` |
| 18 | 256 | 16384 | 1 | 7506 ($0.4581q$) | 7506 | 0.45813 | `1135f` |
| 18 | 256 | 16384 | 2 | 7480 ($0.4565q$) | 7480 | 0.45654 | `1135f` |
| 20 | 128 | 8192 | 0 | 3750 ($0.4578q$) | 3750 | 0.45776 | `135f` |
| 20 | 128 | 8192 | 1 | 3697 ($0.4513q$) | 3700 | 0.45166 | `2135f` |
| 20 | 128 | 8192 | 2 | 3681 ($0.4493q$) | 3681 | **0.44934** | `6135f` |
| 20 | 256 | 16384 | 0 | 7584 ($0.4629q$) | 7584 | 0.46289 | `6135f` |
| 20 | 256 | 16384 | 1 | 7783 ($0.4750q$) | 7783 | 0.47504 | `135f` |
| 20 | 256 | 16384 | 2 | 7629 ($0.4656q$) | 7629 | 0.46564 | `6135f` |
| 22 | 128 | 8192 | 0 | 3769 ($0.4601q$) | 3769 | 0.46008 | `39135f` |
| 22 | 128 | 8192 | 1 | 3764 ($0.4595q$) | 3764 | 0.45947 | `26135f` |
| 22 | 128 | 8192 | 2 | 3740 ($0.4565q$) | 3740 | 0.45654 | `16135f` |
| 22 | 256 | 16384 | 0 | 7820 ($0.4773q$) | 7820 | 0.47729 | `16135f` |
| 22 | 256 | 16384 | 1 | 7775 ($0.4745q$) | 7775 | 0.47455 | `30135f` |
| 22 | 256 | 16384 | 2 | 7737 ($0.4722q$) | 7737 | 0.47223 | `39135f` |

**5a holds, narrowly:** one line of eighteen is below $0.45020q$, namely $3681/8192=0.44934$ at $d=20$, $K=128$, start 2. **5b holds.** The spread between starts at one setting ($0.4493$ to $0.4578$ at $d=20$, $K=128$) is as large as the spread between settings, so these runs locate the best common length at about 18 to 20 of 64 and do not resolve the third decimal.

**Run 8** (seconds, after commit `681f3a02`; output [run8.out](run8.out); program run6.py unchanged, applied to run 5's `BEST` line). Unit; period 8192 closed; maximum 3681, first at $t=256=2K$; 11 rows at the maximum; largest critical row 3681; largest row off the critical times 3663; critical rows equal the sums of word weights; rows 256, 128, 389, 4222, 8065, 5 agree by the submask route; common coefficients exactly $0..19$, word `6135f`. **8a and 8b hold.**

**Count.** Eight runs used (1 to 5 and 7 searches; 6 and 8 checks). Longest about 20 minutes (run 5). No seed, schedule, threshold or rule was changed after a result; run 6 was amended before execution as recorded.
