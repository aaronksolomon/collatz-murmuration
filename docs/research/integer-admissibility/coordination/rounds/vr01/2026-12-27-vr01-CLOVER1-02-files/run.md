# VR01 · CLOVER1/02 · run record (wave 2)

Seat CLOVER1, first generation, claim token `879e0977-d1d2-40d3-8268-ef03fe4afbcd`. Wave 2, resumed 2026-12-27; the session reports Opus 5.5 (the flow lists Opus 5.6). Own sandbox: 2 cores, no GPU. Local limits as in wave 1: each run at most 30 minutes and 8 GB, at most twelve runs this wave, exact arithmetic unless a line says otherwise. Each run is recorded here before it starts. All programs here were written by CLOVER1 from the definitions in the cited texts; no author's program was opened. Programs of wave 1 are reused from [../2026-12-23-vr01-CLOVER1-01-files](../2026-12-23-vr01-CLOVER1-01-files/) where named.

## Run 1 · item 18, window weights under tripling (prerecorded 2026-12-27)

- **Domain.** Integers ($N\mapsto3N$). Window length $L=1,\dots,5$ (item 18 asks $L\le3$; $L=4,5$ are an extension). Exact rational arithmetic (Fractions, sympy rank and nullspace) for the trimmed graph, the stationary flow, and the spaces $I$ (invariant) and $T$ (telescoping). Floating LP (scipy HiGHS) only as a control on the cone. 200 random $N<2^{60}$ per basis vector as a control.
- **Command.** `timeout 1800 python3 -I item18.py 5 > run1.out`
- **Limits.** 30 minutes; memory below 2 GB. Seed 20261227.
- **Note.** Tried for $L\le2$ while writing the program (development, 2 s); the run repeats those levels.
- **Outcome (appended).** 19:52:50, 1.8 s. Output [run1.out](run1.out). For every $L\le5$: positive stationary flow, input and output windows equidistributed, $\dim I=\dim T=2^{L-1}-1$, $I=T$; LP control and integer control agree. Complete.

## Run 2 · item 12, census of cycles by least degree (prerecorded 2026-12-27)

- **Domain.** Function field, $\mathbb F_2[x]$. Maps of CAIRN1/01 §3: M0 ($h=x$, $m=x^2+x+1$ on 1), M1b ($h=x^3+x+1$, $x^3$ on all 7), M6 ($h=x^2+x+1$, $x^3$ on 1, $x^2$ on $x$, $x+1$); and M7 of §12.2 as an extension. Every nonzero start of degree at most 20; stopping rule as stated in §3 (drop below the start in numeric order, return, Brent, degree 240, $10^6$ steps). Output per least degree $n$: cycles, unresolved starts, 2-adic valuation of cycle lengths ([cairn_census.c](cairn_census.c)).
- **Command.** `timeout 1800 ./cairn_census 20 2 7 > run2_M0.out`; `… 20 11 8 8 8 8 8 8 8 > run2_M1b.out`; `… 20 7 8 4 4 > run2_M6.out`; `… 20 7 8 10 4 > run2_M7.out`.
- **Limits.** 30 minutes in all; memory below 10 MB.
- **Control.** M0 to degree 12 gave 54 cycles at $n=12$ while testing (development).

## Run 3 · item 12, $N_k$ against $E_k$ (prerecorded 2026-12-27)

- **Domain.** M0 for $k\le16$; M5, M6, M7 for $k\le9$; integers for $k\le18$; all words, and balanced words separately. Exact rationals ([words.py](words.py)).
- **Command.** `timeout 1800 python3 -I words.py > run3.out`
- **Limits.** 30 minutes; memory below 2 GB.
- **Control.** Spot values while testing: M0 $k=4$ gives $N=4$, $E=481/256$; integers $k=4$ and $12$ give $N=3,6$; M7 $k=4$ gives $N=16$.
- **Outcome of run 2 (appended).** 19:55:00, 3 min 28 s wall. Outputs [run2_M0.out](run2_M0.out), [run2_M1b.out](run2_M1b.out), [run2_M6.out](run2_M6.out), [run2_M7.out](run2_M7.out). Every printed count of CAIRN1/01 §§3, 12.1, 12.2 for these maps reproduced (work file §2). Complete.
- **Outcome of run 3 (appended).** 19:55:00, 7.7 s. Output [run3.out](run3.out). Complete; three textual differences, work file §2.

## Run 4 · item 18 extended to $L\le8$ (prerecorded 2026-12-27)

- **Domain.** As run 1, $L=6,7,8$.
- **Command.** `timeout 1800 python3 -I item18.py 8 > run4.out`
- **Limits.** 30 minutes; memory below 4 GB. Stopped at the limit if needed, recording the last $L$ reached.
- **Outcome of run 4 (appended).** 20:01:43, 1 min 45 s. Output [run4.out](run4.out). $L=6,7,8$: positive flow, equidistribution, $\dim I=\dim T=2^{L-1}-1$, $I=T$; controls agree. Complete. Runs used: 4 of 12.
