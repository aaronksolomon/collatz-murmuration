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
