# COBALT1/02 run record

Seat COBALT1, FM01 wave 1, runs 4 onward (runs 1–3 are in the [01 record](../2026-12-23-fm01-COBALT1-01-files/run.md)). Same sandbox: Python 3, exact integers, one process, no network, no external model.

Ring: $\mathbb Z[\tau]$, $\tau=(1+\sqrt{-7})/2$, $\tau^2=\tau-2$, elements $a+b\tau$ stored as $(a,b)$, norm $a^2+ab+2b^2$, parity $a\bmod2$, $\mu=\bar\tau^2=-1-\tau$. Map $T_\varepsilon$: $z\mapsto z/\tau$ on even $z$, $(\varepsilon\mu z+1)/\tau$ on odd $z$, $\varepsilon=\pm1$.

## Run 4 — census of the critical system with carries (prerecorded 2026-12-23 23:45 PST)

- **Domain and predicates.** (a) All cycles of $T_+$ and $T_-$ whose parity word has length $n\le22$: every binary Lyndon word, the closing equation $(\tau^n-(\varepsilon\mu)^u)z=c$ solved in the ring, replay to least period; with each row's $N(D)$ and the baseline $\sum 1/N(D)$ over the words. (b) Fates: every $z\ne0$ with $N(z)\le20000$, in order of norm; an orbit stops when it reaches a point earlier in the order, closes on itself, or has run $10^6$ steps. Recorded: cycle reached, stopping time, largest norm. (c) The carry-free partners $T_M$ on $\mathbb F_2[x]$, $M=1+x^2$ and $1+x+x^2$: every nonzero $f$ of degree below 15 in mask order, the same stopping rule and cap.
- **Command.** `python3 run4.py > run4.out`
- **Limits.** One process, 30 minutes wall time, 4 GB; the script checks the clock and stops part (b) or (c) at 12 minutes each, reporting how far it got.
- **Outcome (started 23:45, finished 2026-12-24 00:13 PST).** Output in `run4.out`. (a) Words of length at most 22: one cycle for each sign, $(3,1)$ through $-1$ for $T_+$ and the fixed point $-1$ for $T_-$; baseline sums 3.29 and 3.63. (b) 47,500 points. $T_+$: seven cycles with least points $-1$, $5$, $1+12\tau$, $21$, $-11-24\tau$, $21+8\tau$, $-127-22\tau$; 102 starts ran the full $10^6$ steps, and 11,601 starts depend on them. $T_-$: six cycles; 220 starts ran the full cap, 7,665 depend on them. Largest norms met: 2,224 and 2,971 bits. (c) $M=1+x^2$: the clock guard stopped the pass at 1,915 starts; 251 of them never fell below their start in $10^6$ steps, 999 depend on those, largest degree 832,619. $M=1+x+x^2$: all 32,767 starts; 2,345 never fell below their start, 17,839 depend on those, largest degree 213,177.

## Run 5 — cycles, open orbits, resonant rows, and the survival test (prerecorded 2026-12-24 00:03 PST)

Seen before this registration: run 4 parts (a) and (b). Not seen: run 4 part (c), still running, and anything about survival above a cut in these systems.

- **Domain and predicates.** (a) For $T_+$ and $T_-$: all starts with $N(z)\le20000$ as in run 4, first pass with a cap of 20,000 steps; each start still open is then followed for up to $5\cdot10^6$ steps with distinguished points (first coordinate divisible by 256) stored in one table, so that a walk stops when it meets an earlier walk or closes a cycle. For every cycle found: length, number of odd steps, least and greatest norm. Final basin sizes. (b) Resonant rows: for $u\le20000$ the ratio $E(u)$ of the number of primitive words of length $2u$ and weight $u$ to $N(\tau^{2u}-(\pm\mu)^u)$, from the Lucas sequences $U_n,V_n$ of $\tau$; the rows with $E\ge0.2$; the running sum. (c) The survival test, **frozen here**: sources are the odd $z$ with $N(z)\le2^{16}$ and $N(Tz)>2^{16}$; $S(n)$ is the fraction whose next $n$ states all have norm above $2^{16}$; the fair walk gives $F_n=\binom n{\lfloor n/2\rfloor}2^{-n}$. Carry-free: sources are the odd $f$ of degree exactly 13, and $S(n)$ the fraction whose next $n$ states have degree above 13, for $M=1+x^2$ and $1+x+x^2$; the same $F_n$.
- **Prediction.** With carries, both signs: $\tfrac12\le S(n)/F_n\le2$ for every $n=2^k$, $4\le k\le17$. Without carries: for at least one of the two multipliers $S(n)/F_n$ leaves $[\tfrac12,2]$ at some $n=2^k\le2^{16}$. Either clause failing is a failed prediction.
- **Command.** `python3 run5.py > run5.out`
- **Limits.** One process, 30 minutes, 4 GB; internal clock guards of 6 minutes on each sign in (a) and 4 minutes on each system in (c), with the reach reported.
- **Outcome (2026-12-24 00:06 PST).** 2 min 26 s; output in `run5.out`. (a) $T_+$: twelve cycles, lengths 3, 52, 226, 452, 1304, 426, 4512, 14614, 10102, 3008, 1504, 1504, every one but the first with exactly half its steps odd; 30 distinct walks still open after $5\cdot10^6$ steps, carrying 2,697 starts. $T_-$: twelve cycles, lengths 1, 126, 126, 12358, 3334, 1504, 1178, 326, 10854, 1307244, 13862, 13862; 31 walks open, carrying 5,072 starts. (b) Rows with $E\ge0.2$ and the running sums as printed; $\lvert U_n\rvert=1$ exactly for $n=1,2,3,5,13$ below 40,000. (c) **Both clauses of the prediction pass.** $T_+$: $S/F$ between 0.928 and 1.108 at all fourteen checkpoints to $n=2^{17}$. $T_-$: between 0.932 and 1.609, rising after $n=2^{11}$. $M=1+x^2$: 811 of 4,096 survive from $n=32$ to $2^{16}$ without change, $S/F$ from 1.4 to 63.5. $M=1+x+x^2$: 523 of 4,096 from $n=128$ on, $S/F$ to 41.0.

## Run 6 — exact rows, the rotation number, and the integer survival law (prerecorded 2026-12-24 00:09 PST)

Seen before this registration: runs 4 (a), (b), the first half of (c), and run 5.

- **Domain and predicates.** (a) Exact census of the critical rows $u=12,13,14$ ($n=2u$) of $T_+$ and $T_-$: every primitive word of length $2u$ and weight $u$, closing equation, replay. Compared with $E(u)$. (b) $E(u)$ on each row where run 5 found a cycle, and the continued fraction of $\omega=\tfrac2\pi\arg\tau$ to 60 digits. (c) Integers, **frozen here:** $q\in\{5,7\}$, $H=2^d$, $8\le d\le16$, sources the odd $x\le H$ with $(qx+1)/2>H$, $X$ their number, $S(n)$ the fraction whose next $n$ states are all above $H$. The fair model $F_n$ is bracketed by lower and upper sums over 256 cells of the overshoot, in floating point. Checkpoints $n\in\{d,2d,d^2,d^3\}$.
- **Prediction.** At every checkpoint, $L_n-2X^{-1/2}\le S(n)\le U_n+2X^{-1/2}$, where $L_n\le F_n\le U_n$ is the bracket. One checkpoint outside is a failure. The control that must fail the same test is the carry-free pair of run 5 (811 of 4096 and 523 of 4096 against $F_n\to0$).
- **Command.** `python3 run6.py > run6.out`
- **Limits.** One process, 30 minutes, 4 GB; part (c) stops raising $d$ when 12 minutes have passed and reports the last $d$ completed.
- **Outcome (2026-12-24 00:10 PST).** 1 min 9 s; output in `run6.out`. (a) No cycle on the rows $u=12,13,14$ of either sign, by exact count of 112,632, 400,023 and 1,432,613 words; the row $u=13$ of $T_+$ has $E=1.744$. (b) As printed; $\omega=0.76994654\ldots$ with partial quotients $[0;1,3,2,1,7,1,1,2,1,5,1,27,8,6,2,\ldots]$ and convergent denominators $1,4,9,13,100,113,213,539,752,4299,5051,140676,\ldots$ (c) **The prediction passes:** all 72 checkpoints inside the band; the largest distance outside the bracket $[L_n,U_n]$ is 0.213 of the tolerance (at $q=5$, $d=9$, $n=81$).

## Run 7 — are the equal-length pairs of cycles related? (prerecorded 2026-12-24 00:11 PST)

Seen before: runs 4–6. Run 5 found three pairs of cycles of equal length: $T_+$ at length 1504 (least points $(-7,-286)$, $(-151,-262)$), $T_-$ at length 126 ($(11,-26)$, $(7,24)$) and at length 13862 ($(229,40)$, $(379,-188)$).

- **Domain and predicates.** For each pair: the parity words of the two cycles, compared up to rotation with the reversal, the complement and the reversed complement of each other; and whether complex conjugation, negation or their product maps a point of one cycle onto the other cycle or onto a cycle of the other sign.
- **Command.** `python3 run7.py > run7.out`
- **Limits.** Seconds.
- **Outcome (2026-12-24 00:11 PST).** Seconds; output in `run7.out`. No relation found: the words of each pair differ under rotation, reversal and complement, and no tested map carries one cycle of a pair to the other.

## Run 8 — the placement table and the off-critical rows (prerecorded 2026-12-24 00:13 PST)

- **Domain and predicates.** (a) For each system of the placement table: drift, the minimum of $\Lambda$ (balance deficit) and the nonzero root $\theta_0$ of $\Lambda$, by bisection in 50-digit arithmetic. (b) For $T_+$ and $T_-$: the sum of (primitive words)/$N(D)$ over all rows $(n,u)$ with $n\le600$ and $n\ne2u$, split into $n\le22$ and $22<n\le600$, with exact $N(\tau^n-(\pm\mu)^u)$.
- **Command.** `python3 run8.py > run8.out`
- **Limits.** Under two minutes.
- **Outcome (2026-12-24 00:13 PST).** Seconds; output in `run8.out`. Placement values as printed. Off-critical rows: 3.07 and 3.26 for $n\le22$ (of which 0.5 is the row of the zero word), 2.00 and 1.99 for $22<n\le600$.

Eight runs were registered in this wave, which is the limit of the round's intake.
