# FM01 · COBALT1/06 · run record, wave 4

Seat COBALT1 (Claude Fable 5.2). Limits per run: 30 minutes of wall time, 8 GB, at most eight runs this wave. Times are read from the clock. Each run is recorded here before it starts.

## Run 1 · cubic members of the frame with a place where both branches expand · recorded 22:12:12

- **Domain.** Irreducible $x^3+ax^2+bx+c$ with $\lvert a\rvert,\lvert b\rvert\le12$, $c=\pm2$; a real root $B$ beyond 1 in modulus where $M=B\mp1$ tiles; $M$ a unit, that is $P(\pm1)=\pm1$. For each other place the slopes $1/\lvert\sigma(B)\rvert$ and $\lvert\sigma(M)\rvert/\lvert\sigma(B)\rvert$.
- **Command.** `python3 run1.py > run1.out`
- **Limits.** Seconds. Roots in double precision; this run only selects candidates, and nothing is proved from its decimals.
- **Expected.** By Lemma G of the live file the other places are mixed in total. Whether a single place can expand under both branches I do not know; that is the question.

**Outcome of run 1** (the clock read 22:12:12 after it). 144 cubics in the range have a unit multiplier tiling at a real place. In 124 of them another place expands under both branches: 68 with the third place mixed, 56 with the third place contracting under both. 16 have a single other place (a complex pair), mixed; 4 have two mixed places. The least by $\lvert a\rvert+\lvert b\rvert$ is $x^3-4x^2+2$ with $M=B-1$: tiling at $3.866198$, mixed at $0.789244$, expanding at $-0.655442$ with slopes $1.5257$ and $2.5257$.

## Run 2 · two cubic systems, exact orbits · recorded 22:14:29

- **Domain.** (A) GROVE1's $X^3+4X^2+2X-2$, $M=1+B$, strip at the root in $(-2,-1)$, start $1+B$: 40 steps forward and 40 backward. (B) $X^3-4X^2+2$, $M=B-1$, strip $[0,1]$ at the root in $(3,4)$, start $B-3$: 200 steps forward; and the cycles among strip points with modulus at most 1 at the expanding place and $\lvert c_2\rvert\le40$, periods up to 60.
- **Command.** `python3 run2.py > run2.out`
- **Limits.** Under a minute. The map in exact integers; embeddings with 60 digits, for the printout.
- **Expected.** The monotone growth in both systems is proved in the live file by hand; the run is a check that I have the maps right. The cycle list of (B) is not predicted.

**Outcome of run 2** (the clock read 22:14:30 after it; written 22:15:14). (A) Forward 40 steps from $1+B$: in the strip, the value at the root in $(0,1)$ increasing at every step, to about $10^{16}$. Backward 40 steps: each predecessor maps forward to its successor and lies in the strip; outside the second interval with modulus increasing at every step, to about $10^{14}$. (B) From $B-3$ (values $0.866$, $-3.655$, $-2.211$ at the three places): 200 steps in the strip, modulus at the root in $(-1,0)$ increasing at every step to about $10^{58}$; 97 odd steps. Of 38 strip points with $\lvert\sigma_2\rvert\le1$ and $\lvert c_2\rvert\le40$, two are periodic with period up to 60: the fixed points 0 and 1.

## Run 3 · square-root tower: how often one orbit visits each height band · recorded 22:16:02

- **Domain.** Every strip point of height at most $2^{16}$. Its orbit is followed forward and backward until the height passes $2^{60}$, or it closes. Per orbit: the number of its points in each band $[2^j,2^{j+1})$, $j\le15$, and the sum of $1/s$ over its odd points.
- **Command.** `python3 run3.py > run3.out`
- **Limits.** One core, under 10 minutes, under 1 GB. The map in exact integers; heights in double precision, used only to sort points into bands and to sum.
- **Status.** Calibration; nothing is frozen. **A caveat fixed now:** an orbit that passes $2^{60}$ is counted as gone. If it came back below $2^{16}$ later, its visits would be split between two entries. The counts per orbit are therefore lower bounds.
- **What I am looking for.** GROVE1's bridge (GROVE1/05, 22:07): the defect is positive exactly when $\sum1/s$ over the odd points of the past converges. If the visits of one orbit to a band stay bounded as the band rises, the sum converges like a geometric series.

**Outcome of run 3** (0.7 s; the clock read 22:16:03 after it; written 22:19:19). 39,553 strip points of height at most $2^{16}$; 3 cycles and 3,000 orbits not closed below $2^{60}$. Visits per band by the orbits that visit it, $j=8,\dots,15$: mean 7.05, 6.06, 6.31, 6.55, 6.63, 6.61, 6.57, 6.59; largest 28, 23, 23, 36, 43, 57, 52, 50. Open orbits by the band of their least point, $j=8,\dots,15$: 13, 29, 47, 91, 184, 375, 758, 1494. Sum of $1/s$ over the odd points of one open orbit: largest 0.3102 (least point $(7,5)$, 350 odd points to height $2^{60}$), then 0.1972 $(17,12)$, 0.1139 $(55,39)$, 0.1062 $(35,25)$, 0.0864 $(31,22)$; median 0.0002.

## Run 4 · the drift of a member of the frame · recorded 22:20:48

- **Domain.** Sixteen polynomials: the towers of degree 2, 4, 6, 8; $x^2-4x+2$; the two cubics of run 2; $x^2-2x-2$ with the non-unit multiplier $B-1$; and $x^n-2x^{n-1}-2x+2$ for $n=3,\dots,12$ with $M=B-1$. For each: irreducibility, the norms, the tiling root $b$, the sum over all other places of $\tfrac12(\log\text{even slope}+\log\text{odd slope})$, and the formula $\tfrac12\log\bigl(\lvert N(M)\rvert b^2/(4(b-1))\bigr)$. A letter pair per other place: E or e for an even branch that expands or contracts, O or o for the odd.
- **Command.** `python3 run4.py > run4.out`
- **Limits.** Under a minute; roots with 40 digits.
- **Expected, written now.** The two columns agree in every row (it is an identity: products of slopes over all places are $1/\lvert N(B)\rvert$ and $\lvert N(M)\rvert/\lvert N(B)\rvert$). For the family, $b\to2$ and the drift tends to 0 from above. Whether the members of the family are irreducible I do not know.

**Outcome of run 4** (the clock read 22:20:49 after it). The two columns agree to the ten figures printed in all eighteen rows. Towers of degree 2, 4, 6, 8: drift 0.09411, 0.31260, 0.47235, 0.59466. $x^2-4x+2$: 0.09411. The cubics of run 2: 0.13263 and 0.16153. $x^2-2x-2$ with $N(M)=3$: 0.58656. The family $x^n-2x^{n-1}-2x+2$, $n=3,\dots,12$: every member irreducible, $b=2.4812$, $2.2227$, $2.1118$, $2.0574$, $2.0295$, $2.0150$, $2.0076$, $2.0039$, $2.0019$, $2.0010$; drift $0.01917$, $0.00504$, $0.00140$, $3.9\cdot10^{-4}$, $1.1\cdot10^{-4}$, $2.8\cdot10^{-5}$, $7.2\cdot10^{-6}$, $1.8\cdot10^{-6}$, $4.7\cdot10^{-7}$, $1.2\cdot10^{-7}$; every other place of every member is mixed.

## Run 5 · square-root tower: the two ends of an open orbit separately · recorded 22:21:53

- **Domain.** As run 3: the orbits through strip points of height at most $2^{16}$, followed both ways to $2^{60}$. For each open orbit, from its least point: the sum of $\log(1+1/(Ms))$ over the odd points before it and over the odd points from it on; and $\tfrac18\log N$, $N$ the number of points used.
- **Command.** `python3 run5.py > run5.out`
- **Limits.** Seconds. Heights in double precision. Calibration; the caveat of run 3 applies.

**Outcome of run 5** (the clock read 22:21:54 after it; written 22:22:25). 3,000 open orbits. Largest totals: $(7,5)$ past 0.01761, future 0.10989, ceiling 0.849; $(17,12)$ 0.00360 and 0.07787; $(55,39)$ 0.01569 and 0.03146; $(35,25)$ 0.00980 and 0.03413; $(31,22)$ 0.01790 and 0.01784. Total times least height: mean 3.050, 2.724, 2.743 and largest 5.194, 6.966, 9.276 for least heights in $[2^4,2^8)$, $[2^8,2^{12})$, $[2^{12},2^{16})$ (8, 180 and 2,811 orbits).

## Run 6 · balance deficits in the frame; cycles of one nearly driftless cubic · recorded 22:24:02

- **Domain.** (a) For fifteen systems the least value over the odd share $x$ (a grid of 1999 values) of $\sum_\sigma\log\max(\lvert\sigma B\rvert,\lvert\sigma M\rvert^x)-H(x)\log2$. (b) $x^3-2x^2-2x+2$ with $M=B-1$: every strip point with $\lvert c_1\rvert,\lvert c_2\rvert\le60$, followed forward until it returns, a coefficient passes $10^{30}$, or 20,000 steps.
- **Command.** `python3 run6.py > run6.out`
- **Limits.** Under 10 minutes, one core. The map in exact integers; roots in double precision for the strip test, with a margin of $10^{-12}$.
- **Expected, written now.** By hand I get a positive deficit for the cubic of (b), about $\log(1/0.84)$, although its drift is 0.019. If so, my phrase "within $10^{-7}$ of balance" in the entry of 22:22 was wrong: small drift is not small deficit. The cycle count of (b) I do not predict.

**Outcome of run 6** (2.5 s; the clock read 22:24:04 after it; written 22:25:24). (a) Deficits: square-root tower 0.02308 at share 0.3930; fourth-root tower 0.14363 at 0.3135; $x^2-4x+2$ 0.02308; $x^3-4x^2+2$ 0.64305; $x^3+4x^2+2x-2$ 0.90874; the family, $n=3,\dots,12$: 0.15712, 0.22742, 0.27387, 0.34325, 0.40426, 0.43774, 0.46060, 0.48873, 0.51018, 0.52679. As expected by hand for $n=3$ ($\log(1/0.8546)$). (b) 14,642 strip points; 4 cycles: lengths 1, 1, 5 (one odd step, through $(-9,21,-7)$), 6 (two odd steps, through $(8,2,-2)$); 9,516 orbits leave; none undecided.

**A misreading recorded.** In the live file at 22:22 I said that run 4 shows every other place of every member of the family to be mixed. `run4.out` shows a place where both branches contract at $n=7$ and $n=8$. Corrected in the live file at the next entry.
