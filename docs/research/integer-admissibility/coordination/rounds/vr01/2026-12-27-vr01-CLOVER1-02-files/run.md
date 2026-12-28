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

## Run 5 · item 11, least counts for the sample and the probes (prerecorded 2026-12-27)

- **Domain.** Function field, $\mathbb F_2$, multiplier $x$. (a) The 60 sampled bases of degrees 6–8 printed by `item11.py --sample` (seed 20261227: for each degree all clocks; in degree 6 all four slow bases of COMET1/01 §2 and $x^6+x^5+x^3$; in degree 8 the six slow bases that are not additive plus constant, two of the four bases left to Proposition E, and $x^8+\dots+x+1$; the rest drawn at random from the bases COMET1 lists as power), $k\le15$, by [subst9.c](subst9.c). (b) The three bases of degree 9 that COMET1/01 §7 leaves undecided, $k\le14$. (c) Degree 12, by [subst12.c](subst12.c), $k\le15$: $x^{12}+x^{10}+x^8+x^6+1$ (the base where two readings of XP-C2 part), with controls $x^{12}+x^6$ (in the closure under both readings) and $x^{12}+x^7+1$.
- **Command.** `for h in $(cat sample.txt): ./subst9 16 h >> run5a.out`; `./subst9 15 0x203 0x202 0x300 > run5b.out` (one call each); `./subst12 16 0x1541 0x1040 0x1081 > run5c.out` (one call each).
- **Limits.** 30 minutes in all; memory below 100 MB.
- **Outcome (appended).** 20:06:16, 1.4 s. Outputs [run5a.out](run5a.out), [run5b.out](run5b.out), [run5c.out](run5c.out). Complete.

## Run 6 · item 11, classification and probes (prerecorded 2026-12-27)

- **Domain.** (a) The 60 sampled bases: P's test, certificate at rate $6/5$ (constant floor $25/36$, else $23/36$; node limit 3000), else the family search of [item11.py](item11.py); compared with COMET1/01 §2. (b) Probes, exact certificates by the same construction: $x^{12}+x^{10}+x^8+x^6+1$ at rate $6/5$; $x^9+x^8$ at rate $6/5$; $x^9+x+1$ and $x^9+x$ at rate $11/10$, then $21/20$ if that fails; truncation floors $1/2$, $1/4$, $1/8$ in turn; node limit 3000.
- **Command.** `timeout 1200 python3 -I item11.py run5a.out > run6a.out`; `timeout 600 python3 -I item11.py --probe HEX NUM DEN 3000 >> run6b.out` for each probe.
- **Limits.** 30 minutes wall in all; the probes stop at their timeouts, recorded as undecided.

## Run 7 · item 11, degree 2 over $\mathbb F_3$ and $\mathbb F_5$ (prerecorded 2026-12-27)

- **Domain.** Function field, all 9 monic quadratics over $\mathbb F_3$ and all 25 over $\mathbb F_5$, multiplier $x$. Least counts over $q^k\le n<q^{k+1}$ for $k\le10$ ($\mathbb F_3$) and $k\le7$ ($\mathbb F_5$) by the base-$q$ substitution; direct division for $k\le3$ as control; P's test; certificate at rate $6/5$ per base-$q$ digit ([fq2.py](fq2.py)).
- **Command.** `timeout 1800 python3 -I fq2.py > run7.out`
- **Limits.** 30 minutes; memory below 2 GB. Tested on four $\mathbb F_3$ bases with $k\le6$ while writing (development).
- **Outcome of run 6 (appended).** (a) 20:06:59, stopped by its 1,200 s timeout after 46 of 60 bases, inside the certificate attempt on $x^8+x^7$: [run6a.out](run6a.out). The cost was the failing certificate (3,000 nodes, twice) tried before the family search. All 46 agree with COMET1/01 §2. (b) 20:25:39 to 20:29:35, [run6b.out](run6b.out): $x^{12}+x^{10}+x^8+x^6+1$ certified at rate $6/5$ (527 nodes, constant $125/216$); $x^9+x+1$ and $x^9+x$ certified at rate $11/10$ (71 and 15 nodes, constant $(10/11)^3$); $x^9+x^8$ not closed at $6/5$ within 3,000 nodes for any floor. Run 6 complete as recorded; (a) partial.

## Run 8 · item 11, degree 8 again with the family search first (prerecorded 2026-12-27)

- **Domain.** The 20 sampled bases of degree 8, same tests as run 6(a), but the family search is tried before the certificate (a proved polynomial family excludes a power bound). **Change after run 6, disclosed:** only the order of the two tests; the tests themselves are unchanged.
- **Command.** `timeout 1500 python3 -I item11.py run5a.out family 8 > run8.out`
- **Limits.** 25 minutes; memory below 2 GB.
- **Outcome of run 8 (appended).** 20:30:19, 2 min 46 s. Output [run8.out](run8.out). 19 of 20 agree with COMET1/01 §2; $x^8+x^7+x^6+x^4+x^3+x$ (COMET: power) is left undecided by my construction (no certificate within 3,000 nodes, no family). Complete.

## Run 9 · two certificate probes with a coarser truncation (prerecorded 2026-12-27)

- **Domain.** $x^8+x^7+x^6+x^4+x^3+x$ and $x^9+x^8$, the two bases my construction did not close. Truncation threshold $1/10$ instead of $1/20$ (one new parameter, disclosed), node limit 6,000, rate $6/5$; then rate $11/10$ if $6/5$ fails.
- **Command.** `timeout 700 python3 -I item11.py --probe HEX 6 5 6000 10 >> run9.out`, then `… 11 10 6000 10` where needed.
- **Limits.** 30 minutes wall in all.
- **Outcome of run 9 (appended).** 20:33:29 to 20:45, [run9.out](run9.out). $x^8+x^7+x^6+x^4+x^3+x$: **certified** at rate $6/5$ with truncation $1/10$, 423 nodes, constant $(5/6)^{10}=48828125/90699264$. $x^9+x^8$: not closed at $6/5$ within 6,000 nodes at floor $1/2$; the 700 s timeout ended the probe there, so the floors $1/4$, $1/8$ and the rate $11/10$ were **not reached**. Partial as recorded.

Runs used: 9 of 12. Not run: a further probe of $x^9+x^8$, left to a later wave.
