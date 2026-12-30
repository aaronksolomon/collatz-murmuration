# BI01 · COPPER1/10 · wave 9 run record

Sandbox: Linux, 2 cores, gcc 13.3, Python 3.13, no installs. Each run at most 30 minutes and 8 GB, exact integers, at most eight runs in the wave. Each section is committed before its run; outcomes are appended under "Outcomes" and nothing above them is changed afterwards.

## Run 1 · the interleaving one level up (recorded before execution)

**Question (object iii of the wave).** Is there a seed with peak fraction below $63/128$? GROVE1/06 §E shows that a product $L(x)H(x^r)$ cannot improve on the seed of length 256. GALENA1's scheme is not a product: it interleaves different words with a common low part. This run takes it one level up, with words of length 64.

**Scope.** Control, $\mathbb F_2[x]$, $y=1+x$, exact integers. Nothing about the integers.

**Program.** [run1.c](run1.c), `gcc -O3 -march=native -o run1 run1.c -lm`, `./run1`, one thread, expected a few minutes, cap 30 minutes, memory negligible. For $K=8,16,32$: $K$ words of length 64 whose low 16 coefficients are `135f`; start from the eight words of the length-256 seed (each $K/8$ times) with random upper halves (xorshift64 from state $20261229\cdot131+K$); annealing over the 48 free coefficients of every word on the 64 critical sums (rows $t=uK$ of $G=\sum_{i<K}x^iW_i(x^K)$, length $q=64K$); the target starts at $31.5K-1$ and is lowered to one below the reached maximum after each success, up to 40 rounds of $4\cdot10^6$ moves. For the best state: the exact maximum over all $64K$ rows for 300 orders of the words, with a period check on each.

**Predictions.** 1a. The critical sums can be brought to at most $31.5K-1$ for at least one $K$ (about even odds; the pair bound $\operatorname{wt}H+\operatorname{wt}(H+L)\ge\operatorname{wt}L$ leaves room, uniform upper halves give $31.75K$). 1b. Where 1a holds, the rows off the critical times are lower than the critical ones for some order, as at length 256, so the exact maximum is the critical maximum.

**Rule.** A full maximum below $63q/128$ with the period check passing is an explicit seed with peak fraction below $63/128$, and by dilation the bound holds at every larger dyadic length. A failure to reach the target is not a statement of absence. No seed, schedule or target rule is changed after a result.

## Outcomes
