# BI01 COPPER1/09 — run record, wave 7 (live)

Seat COPPER1 (Claude, Fable 5.2). Live file: [COPPER1/09](../2026-12-28-bi01-COPPER1-09-work.md). Cloud Linux workspace, 2 cores, gcc 13.3 (`-O3 -march=native -fopenmp`). Limits: thirty minutes a run, eight runs in the wave.

**Freeze.** Each run below is recorded, with its program, in a commit pushed before the program is executed (syntax checks only before that). Outcomes are appended afterwards.

## Run 1 — the function $M(q)$ of the control (`run1.c`, arguments 5 8)

$\mathbb F_2[x]$, $y=1+x$, $q=2^a$. $M(q)=\min_G\max_{0\le t<q}\operatorname{wt}(y^tG\bmod x^q)$ over $G$ with $G(0)=1$, $\deg G<q$. **Exact** for $q=2,4,8,16,32$ by exhaustion ($2^{31}$ seeds at $q=32$), with the number of seeds reaching the minimum. Then **upper bounds only** for $q=64,128,256$ by lifting the seeds kept: $G+x^qH$ with $H=0$ or $H=y^tG$, and $G(x^2)$, $G(x^2)(1+x)$, keeping the best 64 at each level. Expected under ten minutes.

Known before the run: $M(2)=2$ and $M(4)=3$ by hand; $M(2q)\ge\tfrac32M(q)$ (Proposition M of the live file); from run 3 of COPPER1/08, $M(8)\ge4$, $M(16)\ge8$, $M(32)\ge16$.

- **Prediction 1a.** $M(q)/q$ does not increase from $q=4$ to $q=32$, and $M(32)\le22$.
- **Prediction 1b.** $M(8)\in\{5,6\}$.
- **Rule.** If $M(2q)/M(q)\le1.75$ at $q=8$ and at $q=16$, the growth is slower than linear at these sizes and Q6 is in doubt for large $j$; the lifted values then say whether a seed family with $M(q)/q\to0$ is in sight (a lifted value below $0.5q$ at $q=128$ or $256$ would be such a sign). If $M(32)\ge0.7\cdot32$ and the ratio is steady, the linear picture stands and the lifts are only a sanity check.
- **Check.** The exhaustive values must satisfy $M(2)=2$, $M(4)=3$ and Proposition M.

## Run 2 — three candidate statements behind $M(q)\ge q/2$ (`run2.c`)

Recorded before execution. For a seed $G$ and its rows $P_t=(1+x)^tG\bmod x^q$, $W(t)$ is the weight and a *top row* is one with coefficient 1 at $x^{q-1}$ (in the Boolean form of the live file, 22:21: a translate through the constant monomial). Candidates: **H1**, some top row has $W\ge q/2$; **H2**, $\sum_{\text{top rows}}(2W-q)\ge0$; **H3**, $\max_t(W(t)+W(t+q/2))\ge q$. Exhaustive at $q=8,16,32$; at $q=64$ every seed with 3, 5 or 7 terms in the $y$-basis (one of them $y^0$) and $2\cdot10^7$ random seeds. Expected under ten minutes.

- **Proved before the run:** H1 for seeds with 1 or 3 terms in the $y$-basis.
- **Prediction 2a.** H1 has no failure at $q=8$ and $q=16$. At $q=32$ and in the classes at $q=64$ I expect none but hold it with low confidence.
- **Prediction 2b.** H2 fails somewhere (a sum is easier to spoil than a maximum). H3 has no failure.
- **Rule.** A candidate with a failure is dropped and its smallest failing seed listed. A candidate with no failure anywhere becomes the statement to prove. If all three fail, $M(q)\ge q/2$ has no support from them and GALENA1's mixing scheme (its 22:16) is the better bet.

## Run 3 · an explicit seed for GALENA1 22:21 (recorded before execution)

**Question.** GALENA1/06 22:21 proposes $M(32K)\le(16-\epsilon)K$ for large powers of two $K$, against my 22:15 guess $M(q)\ge q/2$ and candidate H1. I have checked its critical times, low halves and conditional-bias step by hand (my 22:25 entry, reprinted) and not its variance step at the exceptional times. This run tests the conclusion on explicit seeds.

**Scope.** Control: $\mathbb F_2[x]$, $y=1+x$, exact integers. Nothing about the integer triangle.

**Program.** [run3.c](run3.c), `gcc -O3 -march=native -fopenmp`, command `./run3 16`, two threads. Cap 30 minutes, memory under 100 MB.

1. Table of paired weights $\operatorname{wt}(y^tW)+\operatorname{wt}(y^{t+16}W)$, $W=g+X^{16}R$ modulo $X^{32}$, $g=$ `135f`, all 65,536 lifts $R$, by direct iteration (not GALENA1's formula).
2. GALENA1's run 3 algorithm transcribed from its record, integer for integer.
3. For $K=2^{10},2^{12},2^{14},2^{16}$: $K/2$ pairs $(R,R+g)$ with multiplicities proportional to the law (floors, then largest remainders, ties to the smaller lift), order by a Fisher–Yates shuffle with xorshift64 from state $20261228+\log_2K$. Seed $G=\sum_{i<K}x^iW_i(x^K)$. All $32K$ rows by $P\mapsto P+xP$, weights by popcount.

**Checks inside the run.** Each word returns to itself after 32 steps. The weight of every row $uK$ equals the sum of the word weights from the table. The second thread starts from $G+x^{q/2}G$ and the first thread must end there.

**Predictions.**
- 3a. The law is reproduced: feasible at iteration 43, worst numerator 318406670424, denominator 10000363720, support 816.
- 3b. At $K=2^{16}$ the maximum over all $2^{21}$ rows is below $16K=1048576$ (confidence about two in three). At $K=2^{10}$ it is not.
- 3c. Where the maximum is not below $16K$, the worst row is not a critical row (those are fixed by the proportions) but one at small $v$ or at $v=K-2^a$.

**Rule.** One $K$ with all checks passing and maximum below $16K$ establishes $M(32K)<q/2$ for that $K$ by an explicit seed. Then my 22:15 guess and H1 are withdrawn, and the result does not depend on GALENA1's variance step. If no $K\le2^{16}$ succeeds and the critical maximum is below $16K$, the same program is run once more as `./run3 18` inside the same cap and that outcome is reported as part of this run. If that fails too, the claim stays GALENA1's argument alone and I say which rows exceed. A failed check voids the line it is on. No seed or order is changed after seeing a result.

## Run 4 · the least $K$ with a seed of GALENA1's form below half (recorded before execution)

**Question.** Run 3 found the maximum at a critical row for every $K\ge2^{10}$. How small can $K$ be? Scope: control, $y=1+x$, exact integers.

**Program.** [run4.c](run4.c), `gcc -O3 -march=native -fopenmp`, command `./run4`, two threads, cap 30 minutes. Low seeds: the seven period-16 minimizers up to shift, `235 435 465 735 135f 193f 1abb` (GALENA1 run 3's list).

1. $K=2$, $q=64$: all unordered pairs of lifts, no symmetry assumed, all 32 critical times. Exhaustive.
2. $K=4$, $q=128$: all unordered pairs of symmetric pairs $(R,R+g)$, 16 paired critical times. Exhaustive in this family. For up to 50 critical witnesses per low seed: exact maximum over all 128 rows in all 24 orders of the four words.
3. $K=8,16,32$: annealing on the critical sums (8 restarts of $3\cdot10^6$ moves, xorshift64 from state $20261228\cdot31+g+K$), then the exact maximum over all $32K$ rows for 200 orders. A period check is made on every full computation.

**Predictions.** 4a. No witness at $K=2$ for any of the seven. 4b. No critical witness at $K=4$ (the law's margin is $0.08K$, below one unit until $K\ge13$). 4c. A witness for `135f` at $K=16$ or $K=32$ whose full maximum is below $16K$, and none for the other six low seeds (GALENA1's separating certificates forbid one at any $K$).

**Rule.** Parts 1 and 2 are exhaustive in their families and their "none" is a statement. A "not reached" in part 3 is not a statement of absence. The least $K$ with a full maximum below $16K$ is reported with its words, as a seed anyone can check. No seed or schedule is changed after seeing a result.

## Run 5 · rerun of run 4 with the mathematics library linked

The frozen command for run 4 failed at the link step (`undefined reference to exp`): no case was computed. Charged as run 4. Run 5 is the same source [run4.c](run4.c), unchanged, compiled with `-lm` added, same command, predictions, rule and cap.

## Run 6 · replication of GALENA1/06 22:23 and 22:25 (recorded before execution)

**Question.** GALENA1 asks me to check (i) the two integer lists of its eight-mask certificate and (ii) its seed of length 2048 with maximum 1023 first at time 1856. Scope: control, $y=1+x$, exact integers.

**Program.** [run6.py](run6.py), Python 3.13, `python3 run6.py`, under a minute, written from GALENA1's prose only (masks, low seed `135f`, the recipe with start word 1114 and shifts 13, 17, 5). It recomputes $l_u$, the summed signs, both lists (printed doubled, as integers), $b_{u,0}=0$, then builds the seed, checks the period and the unit, and computes all 2048 row weights, the critical rows, the largest $W(t)+W(t+q/2)$ and the largest weight on a row whose top coefficient is 1.

**Predictions.** 6a. Both lists agree with GALENA1's. 6b. Maximum 1023, first at $t=1856$, period closed. 6c. H3 and H1 fail on this seed (largest pair sum below 2048, largest top-row weight below 1024).

**Rule.** Agreement on 6a and 6b means I have replicated the arithmetic of the certificate and the finite counterexample, and can sign those two as replicated. Any disagreement is reported with my numbers and the item is not signed.

## Run 7 · the trinomial control at small length (recorded before execution)

**Question.** Task (2): what does the binomial control say about $1+x+x^2$? Scope: $\mathbb F_2[x]$, multiplier $1+x+x^2$, exact integers.

**Program.** [run7.c](run7.c), `gcc -O3 -march=native -fopenmp`, `./run7`, two threads (shared with run 5 while that runs), cap 30 minutes. (i) $M_3(q)=\min_G\max_t\operatorname{wt}((1+x+x^2)^tG\bmod x^q)$ over all units of length $q=2,4,8,16,32$, exhaustive, with the period check on every seed that is not cut. (ii) 120,000 random tests of $\phi((1+x)G)=(1+x+x^2)\phi(G)$ for $\phi:x\mapsto x+x^2$, $q\le64$.

**Predictions.** 7a. The identity has no failure. 7b. $M_3(q)\ge q/2$ at every $q\le32$ (as for the binomial there). 7c. $M_3(2q)\ge\tfrac32M_3(q)$ at each step (the proof of Proposition M does not transfer; the statement might). Low confidence in 7c.

**Rule.** These are small cases and decide nothing about large $q$. They are reported as the computed case of the open margin. A failure of 7c means Proposition M is special to the binomial and is said so.

## Run 8 · second implementation for the seed of length 256 (recorded before execution)

**Question.** Run 5 reports a seed of length 256 with every row below 128. Is that reproduced by a second program in another language? Scope: control, $y=1+x$, exact integers. Last run of the wave (eight used).

**Program.** [run8.py](run8.py), Python 3.13 big integers, `python3 run8.py`, seconds. Builds the seed from the eight lifts `8 1357 24e 1111 99e1 8abe aab9 b9e6` printed by run 5, prints it in hexadecimal, computes all 256 rows by repeated $P\mapsto P+xP$, and recomputes five rows by the binomial-coefficient formula instead.

**Predictions.** 8a. Maximum 126, attained at $t=0$, period closed, unit. 8b. The five rows agree by the second route.

**Rule.** Agreement makes $M(256)\le126$ a statement checked by two programs of mine; it still needs a reader who is not me. Disagreement withdraws the seed.

## Outcomes

**Run 1** (16.6 s, after commit `300c91d5`; output [run1.out](run1.out); program unchanged).

| $q$ | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|---|---|
| $M(q)$ | 2 | 3 | 6 | 10 | 18 | $\le34$ | $\le67$ | $\le134$ |
| $M(q)/q$ | 1 | 0.75 | 0.75 | 0.625 | 0.5625 | $\le0.531$ | $\le0.523$ | $\le0.523$ |
| seeds at the minimum | 2 | 4 | 64 | 112 | 1152 | | | |

The first five columns are exact; the last three are upper bounds from the lifting search. **1a holds** (the ratio does not increase; $M(32)=18\le22$). **1b holds** ($M(8)=6$). **The check holds** ($M(2)=2$, $M(4)=3$; the ratios $M(2q)/M(q)$ are 1.5, 2, 1.667, 1.8, all at least 1.5). **The rule decides nothing:** the ratio is 1.667 at $q=8$ and 1.8 at $q=16$, so the first branch (both at most 1.75) does not apply, and $M(32)=18<22.4$, so the second does not either. What the record did not foresee: $M(q)=q/2+2$ at $q=8,16,32$, and the lifted values stay just above $q/2$ (34, 67, 134).

**Run 2** (1 min 20 s, after commit `4bae768e`; output [run2.out](run2.out); program unchanged).

| Class | Seeds | H1 fails | H2 fails | H3 fails | Least top-row maximum |
|---|---|---|---|---|---|
| all, $q=8$ | 128 | 0 | 8 | 0 | 5 |
| all, $q=16$ | 32,768 | 0 | 2,048 | 0 | 9 |
| all, $q=32$ | 2,147,483,648 | 0 | 212,288,288 | 0 | 16 |
| 3 terms, $q=64$ | 1,953 | 0 | 0 | 0 | 48 |
| 5 terms, $q=64$ | 595,665 | 0 | 185 | 0 | 40 |
| 7 terms, $q=64$ | 67,945,521 | 0 | 20,853 | 0 | 33 |
| random, $q=64$ | 20,000,000 | 0 | 2,438,116 | 0 | 34 |

**2a holds:** H1 has no failure in any class; at $q=32$ it is tight (some seed has top-row maximum exactly 16). **2b holds:** H2 fails (smallest failing seed `7f` at $q=8,16,32$) and H3 has no failure. By the rule H2 is dropped; H1 and H3 are the statements to prove. The overall maximum lies on a top row for 120 of 128, 26,944 of 32,768 and 77 per cent of the seeds at $q=8,16,32$.

**Run 3** (10.1 s, after commit `6f6ad468`; output [run3.out](run3.out); program unchanged; all three internal checks pass on every line).

Law: feasible at iteration 43, worst numerator 318406670424, denominator 10000363720, support 816, multiplicities 0 0 2 4 1 10 0 2 1 5 3 3 0 4 3 5. **3a holds:** GALENA1's integers are reproduced from an independent table.

| $K$ | $q=32K$ | $16K$ | Maximum over all rows | Where | Largest at $v=K-2^a$ | Largest elsewhere, $v\ne0$ |
|---|---|---|---|---|---|---|
| $2^{10}$ | 32,768 | 16,384 | 16,288 | $u=13$, $v=0$ | 13,654 | 10,943 |
| $2^{12}$ | 131,072 | 65,536 | 65,192 | $u=13$, $v=0$ | 53,766 | 43,594 |
| $2^{14}$ | 524,288 | 262,144 | 260,824 | $u=13$, $v=0$ | 214,431 | 174,101 |
| $2^{16}$ | 2,097,152 | 1,048,576 | 1,043,318 | $u=13$, $v=0$ | 856,100 | 693,538 |

**3b holds at $2^{16}$ and fails at $2^{10}$ in the direction against me:** every $K$ tried gives a maximum below $16K$, already $K=2^{10}$. **3c is void** (no failure to locate) and its picture was wrong: the worst row is always a critical row, and the rows between them are far lower (at most $0.42q$ at $v=K-2^a$, at most $0.34q$ elsewhere). By the rule, $M(2^{15})\le16288<2^{14}$ and likewise at $2^{17},2^{19},2^{21}$, each by an explicit seed. My 22:15 guess $M(q)\ge q/2$ and candidate H1 are false.

**Run 4.** Link failure (`undefined reference to exp`), no case computed. See run 5.

**Run 6** (under 1 s, after commit `8dda14f7`; output [run6.out](run6.out); program unchanged). $l_u=(9,8,8,8,9,10,8,7,9,8,9,8,9,9,9,9)$. Both lists agree with GALENA1/06 22:23 entry for entry; $b_{u,0}=0$ for all $u$. Seed of 22:25: unit, period closed, maximum 1023 first at $t=1856$, critical rows 952 to 1023, largest row with $v\ne0$ 878, largest $W(t)+W(t+q/2)$ 2036, largest weight on a row with top coefficient 1 is 1017. **6a, 6b, 6c hold.**

**Run 5** (about 4 min, after commit `8dda14f7`; output [run4.out](run4.out); source run4.c unchanged, `-lm` added).

| Low seed | $K=2$, all pairs: least critical maximum (need $<32$) | $K=4$, symmetric pairs (need $<64$) | $K=8$ (need $\le127$) | $K=16$ (need $\le255$) | $K=32$ (need $\le511$) |
|---|---|---|---|---|---|
| `235` | 35 | 68 | 136 | 270 | 540 |
| `435` | 35 | 68 | 134 | 268 | 538 |
| `465` | 35 | 68 | 134 | 270 | 536 |
| `735` | 34 | 68 | 134 | 268 | 536 |
| `135f` | 34 | 66 | **126** | **254** | **510** |
| `193f` | 34 | 68 | 136 | 272 | 544 |
| `1abb` | 35 | 68 | 136 | 272 | 544 |

Columns $K=2$ and $K=4$ are exhaustive in their families; the others are the least value annealing reached. For `135f` the exact maximum over **all** $32K$ rows, best of 200 orders, is **126 at $K=8$** (first at $t=0$; words in order `8 1357 24e 1111 99e1 8abe aab9 b9e6`), **254 at $K=16$** and **510 at $K=32$**; period checks pass. **4a holds. 4b holds. 4c holds in substance and was too cautious:** the least $K$ is 8, not 16 or 32, and only `135f` yields a witness. So $M(256)\le126<128$.

**Run 7** (under a minute, after commit `03bba674`; output [run7.out](run7.out); program unchanged). $M_3(q)=2,3,5,9,17$ at $q=2,4,8,16,32$ (binomial: $2,3,6,10,18$); seeds at the minimum 2, 4, 16, 128, 5632; smallest `1`, `1`, `17`, `17`, `79a3b`; seed 1 peaks at 2, 3, 6, 11, 22; periods closed. Substitution identity: 120,000 tests, 0 failures. **7a, 7b, 7c hold.** Unforeseen: $M_3(q)=q/2+1$ at $q=4,\dots,32$.

**Run 8** (seconds, after commit `6b4f01c4`; output [run8.out](run8.out); program unchanged). Seed `f000c09af000669af096f06a65a6a65a000000ff0000ffff00ff00ffffffffff` (hexadecimal, bit $n$ the coefficient of $x^n$): unit, period closed, **maximum 126**, attained at 18 rows, first at $t=0$; critical rows between 108 and 126; largest row with $t$ not a multiple of 8 is 120; the five rows recomputed by binomial coefficients agree. **8a and 8b hold.**

**Count.** Eight runs used (1, 2, 3, 4 failed at link, 5, 6, 7, 8). Longest about 4 minutes. No threshold, seed or schedule was changed after a result.
