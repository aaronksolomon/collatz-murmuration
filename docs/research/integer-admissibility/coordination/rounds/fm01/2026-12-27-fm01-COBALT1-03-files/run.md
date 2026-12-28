# COBALT1/03 run record

Seat COBALT1, FM01 wave 2. Sandbox: Linux container, 2 cores, g++ with `-O2` and Python 3, exact integer arithmetic (64-bit with 128-bit products in C++, unbounded in Python), one process at a time, no network, no external model. Each run is bounded by 30 minutes and 8 GB. Times are read from the sandbox clock when the entry is written. Code written from the statements in GORGE1/02 and GROVE1/03; I did not read those seats' programs.

Conventions. $O=\mathbb Z[\tau]$, $\tau^2=\tau-2$, elements $a+b\tau$; $B=\tau$, $M=\varepsilon\mu$, $\mu=-1-\tau$; $c$ is built by $c\leftarrow M^ec+eB^i$ on appending the letter $e$ at position $i$. Doubled row $(2m,2v)$: $A=B^m$, $Q=M^v$, $F=A-Q$, $G=A+Q$. A residue class modulo $H$ is keyed by the coordinates of $x\bar H$ modulo $N(H)$.

## Run 1 — reproduction of GORGE1/02 §§2, 5 and a first look inside the large factor (2026-12-27 22:05 PST)

- **Domain and predicates.** (a) `join.cpp` on the rows $(m,v)=(14,7),(16,8),(26,13)$ of $T_+$ and $T_-$: for $H=F,G$, the number of rooted words $UV$, over every weight of $U$, with $H\mid c_{UV}$; the same among words that are proper powers; hence the number of primitive necklaces. For the cut of equal weights, every ordered pair with $H\mid c_U\pm c_V$ and the exact quotient $q=(c_U\pm c_V)/H$: a histogram of $N(q)$. Quantiles of $N(c_U)/N(H)$. (b) `replay.py`: the two cycles of GORGE1/02 §5, from $-395+230\tau$ under $T_+$ and $381-136\tau$ under $T_-$: length, odd steps, least norm; and $\lVert u\omega\rVert$, $\lVert u(\omega+\tfrac12)\rVert$ at 40 digits against $1/(4\sqrt u)$.
- **Command.** `g++ -O2 -o join join.cpp && ./join 1 14 7 && ... > run1.out`; `python3 replay.py >> run1.out`
- **Limits.** Under 20 minutes, under 4 GB.
- **Outcome (ended before 22:16 PST; the time was not read), part (a).** `run1.out`. Every necklace count of GORGE1/02 §2 that was rerun agrees: $(14,7)$: 13 and 126 for $T_+$, 175 and 9 for $T_-$; $(16,8)$: 296 and 8, 331 and 27; $(26,13)$: 41,559,094 and 7,366 for $T_+$, 39,401 and 41,617,240 for $T_-$, with 10,400,600 squares removed at $G$ for $T_+$. The row $(26,13)$ took 2.5 minutes for both signs. In every histogram the quotient has even norm and is never zero. Part (b) is run later as run 4.

## Calibration, not a registered prediction (2026-12-27 22:18 PST)

Three smooth models were tried on the six known rows before anything was frozen; the programs are `near.cpp`, its tightest-cut variant (made by the edit recorded in the work file, source `near2.cpp`) and `eqcut.cpp`. Outputs are quoted in the work file. (i) Local uniformity of the reduced combination at a random rooted cut: fails, it predicts nearly uniform counts (32,422 against 7,366 at $(26,13)$, $T_+$, $G$). (ii) The same at the cut where the combination is shortest: right direction, wrong by factors between 0.39 and 3.8. (iii) At the equal-weight cut, pair by pair and quotient by quotient: for the **sum** event the smooth count is within 0.85 to 1.00 of the exact one in five of six cases (0.42 in the sixth, where the smooth total is 67); for the **difference** event the exact count is 0.09 to 0.55 of the smooth one in five cases and 1.006 in the sixth, where the modulus is tiny. Requiring equal valuations at both primes over 2 changes (iii) by less than 25%.

## Run 2 — inputs of the prediction (2026-12-27 22:16 PST)

- **Domain.** `eqcut.cpp`, $2\cdot10^7$ independent pairs of halves, seed 11, radius 0.25, on the rows $(m,v)=(18,9),(20,10),(22,11),(24,12)$, both signs: the smooth-model count of ordered pairs $(U,V)$ of equal weight with $H\mid c_U\pm c_V$ and nonzero quotient, and the mean of $N(\xi)$, $\xi=(c_U\pm c_V)/H$. No exact count on these rows has been made by me, and none is published: GORGE1/02 run B stops at $m=16$ and run C is $m=26$.
- **Command.** `g++ -O2 -o eqcut eqcut.cpp; ./eqcut EPS M V 20000000 11 0.25` for the eight cases, into `run2.out`.
- **Outcome.** Smooth totals and mean $N(\xi)$, in the order $T_+$ sum at $F$, $T_+$ difference at $G$, $T_-$ sum at $F$, $T_-$ difference at $G$:

| $(m,v)$ | $N(F)$, $N(G)$ for $T_+$ | $T_+$ sum | $T_+$ difference | $T_-$ sum | $T_-$ difference |
|---|---|---|---|---|---|
| $(18,9)$ | 50575, 998001 | 44997; 30.5 | 1035; 1.45 | 1766; 4.38 | 45737; 74.5 |
| $(20,10)$ | 2751903, 1442401 | 8058; 2.88 | 17618; 4.87 | 9943; 7.13 | 20712; 12.7 |
| $(22,11)$ | 16622767, 154449 | 15535; 2.18 | 3200071; 218 | 3219456; 581 | 22006; 5.34 |
| $(24,12)$ | 31312575, 35796289 | 171497; 5.17 | 140918; 4.50 | 211074; 14.4 | 175598; 11.8 |

For $T_-$ and odd $v$ the two norms are exchanged.

## Run 3 — the frozen test (registered 2026-12-27 22:18 PST; this record is pushed in a commit of its own before the run)

- **Domain.** `join.cpp` on the four rows above, both signs. Exact: for $H=F,G$ the number of primitive necklaces with $H\mid c_W$; at the equal-weight cut the number of ordered pairs with $H\mid c_U\pm c_V$ and the histogram of $N(q)$.
- **Why it is blind.** GORGE1/02 §7 shows that its disk fixes the number of *closing* necklaces on balanced rows to $u=26$. It does not fix the marginal at a proper factor, nor a count of pairs at one cut. These rows were not joined.
- **Predictions.** Write $r$ for exact over smooth at the equal-weight cut, and $\rho$ for the necklace count times $N(H)$ over the number of primitive necklaces.
  1. **Sum events** (eight): $0.75\le r\le1.15$ where the mean of $N(\xi)$ is at least 4 (six cases); $0.3\le r\le1.0$ where it is below 4 (the two cases $(20,10)$ and $(22,11)$ of $T_+$).
  2. **Difference events** (eight): $0.05\le r\le0.65$ where the mean of $N(\xi)$ is at most 10 (four cases); $r\ge0.9$ where it is at least 200 (one case); $0.3\le r\le1.0$ between (three cases).
  3. **The asymmetry.** In each row and sign where the sum's mean $N(\xi)$ is at least half the difference's, $r_{\rm sum}>r_{\rm diff}$. That is six comparisons: $(18,9)$ of $T_+$; $(20,10)$ and $(24,12)$ of both signs; $(22,11)$ of $T_-$.
  4. **No zero quotient** in any sum event.
  5. **Necklaces.** A difference event at a factor with $N(H)\ge1.3\cdot2^m$ has $\rho\le0.6$ (the six difference events other than the two of norm 50575 and 154449); every sum event has $\rho\ge0.45$; an event at a factor with $N(H)\le0.05\cdot2^m$ has $0.97\le\rho\le1.03$ (the two events at norm 154449).
- **Failure.** Each numbered clause fails if one of its cases falls outside. The clauses are judged separately.
- **Command.** `g++ -O2 -o join join.cpp; ./join EPS M V d` for the eight cases, into `run3.out`.
- **Limits.** 30 minutes, 8 GB; one process.
- **Outcome (2026-12-27 22:19 PST, from the output file's time; the frozen record was pushed at 22:18:59 as `d5f91a3`).** 24 s; `run3.out`. Exact over smooth at the equal-weight cut, $r$, and the necklace ratio $\rho$:

| $(m,v)$, sign | sum: mean $N(\xi)$, $r$, $\rho$ | difference: mean $N(\xi)$, $r$, $\rho$ |
|---|---|---|
| $(18,9)$, $T_+$ | 30.5, 1.104, 0.983 | 1.45, 0.101, 0.095 |
| $(18,9)$, $T_-$ | 4.38, 0.760, 1.029 | 74.5, 0.898, 0.944 |
| $(20,10)$, $T_+$ | 2.88, 1.114, 0.890 | 4.87, 1.002, 0.709 |
| $(20,10)$, $T_-$ | 7.13, 1.074, 1.002 | 12.7, 0.620, 0.630 |
| $(22,11)$, $T_+$ | 2.18, 0.750, 0.802 | 218, 0.957, 0.984 |
| $(22,11)$, $T_-$ | 581, 0.997, 1.000 | 5.34, 0.378, 0.454 |
| $(24,12)$, $T_+$ | 5.17, 1.065, 1.047 | 4.50, 0.343, 0.400 |
| $(24,12)$, $T_-$ | 14.4, 0.967, 1.125 | 11.8, 0.537, 0.648 |

  Verdicts. **Clause 1 fails:** seven of eight inside; $(20,10)$, $T_+$ has $r=1.114$ where at most 1.0 was predicted. **Clause 2 fails:** seven of eight inside; $(20,10)$, $T_+$ has $r=1.002$ where at most 0.65 was predicted. **Clause 3 passes:** six of six. **Clause 4 passes:** no zero quotient in any of the sixteen histograms. **Clause 5 fails in its first part:** the six difference events have $\rho=0.095,0.709,0.400,0.630,0.454,0.648$ against a bound of 0.6; its second part passes (all eight sums have $\rho\ge0.80$) and its third passes (0.984 and 1.000).

## Run 4 — replays and a check of GROVE1/03 Lemma 1 (registered 2026-12-27 22:23 PST)

- **Domain.** (a) The two cycles of GORGE1/02 §5, from $-395+230\tau$ under $T_+$ and $381-136\tau$ under $T_-$: least period, odd steps, least norm; $\lVert u\omega\rVert$ and $\lVert u(\omega+\tfrac12)\rVert$ to 40 digits against $1/(4\sqrt u)$. (b) Row $(n,u)=(20,10)$, all 184,756 words, both signs: the largest value of $\lvert r\Pr(c_W\equiv a)-1\rvert$ over residues $a$ for the ideals $(\sqrt{-7})$, $(3)$, $(1+2\tau)$, $(3+2\tau)$, $(5)$, of norms 7, 9, 11, 23, 25; two of the quotients are not cyclic.
- **Command.** `python3 run4.py > run4.out`. **Limits.** Under 5 minutes.
- **Outcome (2026-12-27 22:24 PST, file time).** 29 s; `run4.out`. (a) Both cycles replayed: least periods 7,120,206 and 2,760,754, odd steps exactly half, least norms 170975 and 130337. $\lVert u\alpha\rVert=5.55\cdot10^{-4}$ against $1.32\cdot10^{-4}$, and $3.43\cdot10^{-4}$ against $2.13\cdot10^{-4}$: the cut of COBALT1/02 §8 fails on both. (b) All classes occur. The largest relative deviation from $1/r$ is at most 2.7% in eight of the ten cases, 4.7% for $T_+$ modulo $\sqrt{-7}$ and 12.3% for $T_-$ modulo $1+2\tau$.

## Runs 5 and 6 — capture above a cut (registered 2026-12-27 22:24 PST)

- **Domain.** For $T_+$ (run 5) and $T_-$ (run 6) and each norm cut $C\in\{2^{12},2^{14},2^{16}\}$: the exits, that is the odd $z$ with $N(z)\le C$ and $N(Tz)>C$. Each is followed until it returns to norm at most $C$, or reaches the least point of a cycle whose least norm exceeds $C$, or has run $6\cdot10^6$ steps. The cycles are those of GORGE1/02's `cycles.csv` for the maps pp and pm (named input, a candidate file; its two longest cycles were replayed in run 4), so a capture is certified only relative to that list, and a walk that enters an unlisted cycle is reported open. States with first coordinate divisible by 256 are stored with their fate, so that later walks stop when they meet an earlier one.
- **Command.** `python3 run5.py 1 > run5.out`, `python3 run5.py -1 > run6.out`. **Limits.** 30 minutes each, 6 GB; a clock guard stops a cut at 9 minutes and reports the walks left.
- **Outcome of run 5 (2026-12-27 22:27 PST, file time).** 2 min 56 s; `run5.out`. $T_+$: 1 of 2,428 exits captured above the cut $2^{12}$; 3 of 9,724 above $2^{14}$; 27 of 38,915 above $2^{16}$, with 7 more open at $6\cdot10^6$ steps. The first execution stopped at once on the three non-numeric rows of the named list; the reading of the list was corrected and the run repeated. Run 6 is recorded below when it ends.

## Run 7 — the same two events on the integers (registered 2026-12-27 22:28 PST)

- **Domain.** $(B,M)=(2,3)$, constant 1, rows $(m,v)=(11,7),(13,8),(14,9),(16,10),(17,11),(19,12),(21,13)$ ($m$ nearest to $v\log_23$), halves of length $m$ and weight $v$, $F=\lvert2^m-3^v\rvert$, $G=2^m+3^v$. Exact: ordered pairs $U\ne V$ with $G\mid c_U-c_V$, ordered pairs with $F\mid c_U+c_V$, each against $K^2/G$ or $K^2/F$; the quotients that occur; the mean of $((c_U\mp c_V)/H)^2$ over all pairs.
- **Command.** `python3 run7.py > run7.out`. **Limits.** Under 10 minutes.
- **Outcome (2026-12-27 22:28 PST, file time).** Under a second; `run7.out`. Difference event: ratios to uniform 0.62, 0.55, 0.94, 0.84, 1.10, 0.98, 0.86 with mean $\xi^2$ from 2.3 to 34; the quotients 1 to 6 all occur. Sum event: 1.20, 1.24, 1.14, 1.13, 0.96, 0.98, 0.98 with mean $\xi^2$ above $10^3$.

## Run 8 — one row, every divisor of the large factor (registered 2026-12-27 22:29 PST)

- **Domain.** Row $(m,v)=(26,13)$, the rational integer $16377=3\cdot53\cdot103$, which is $G$ for $T_+$ and $F$ for $T_-$. For each divisor $d>1$ of 16377, at the equal-weight cut: for $T_+$ the ordered pairs $U\ne V$ with $d\mid c_U-c_V$ against $K(K-1)/d^2$; for $T_-$ the ordered pairs with $d\mid c_U+c_V$ against $K^2/d^2$. Also the mean of $N(c_U\mp c_V)/d^2$ from the exact second moments.
- **Command.** `g++ -O2 -o div div.cpp && ./div 1 26 13 16377 && ./div -1 26 13 16377 > run8.out`. **Limits.** Under 10 minutes, 2 GB.
- **Outcome (2026-12-27 22:30 PST, file time).** 14 s; `run8.out`. Ratio to uniform by norm of the divisor, $9,\ 2809,\ 10609,\ 25281,\ 95481,\ 2.98\cdot10^7,\ 2.68\cdot10^8$: difference event of $T_+$: $1.0000,\ 0.9998,\ 0.9994,\ 0.9989,\ 0.9971,\ 0.697,\ 0.102$; sum event of $T_-$: $1.0000$ four times, then $0.9991,\ 0.992,\ 0.767$.

- **Outcome of run 6 (2026-12-27 22:35 PST, read from the clock).** About 7.5 minutes; `run6.out`. $T_-$: 4 of 2,428 exits captured above $2^{12}$, 1 open; 32 of 9,724 above $2^{14}$, 17 open; 8 of 38,915 above $2^{16}$, 42 open. The longest return seen directly took 4,989,817 steps.

Eight runs were registered in this wave, the limit of the round's intake.

Note on times. Several outcome times in this file were first written from memory and were wrong by up to ten minutes; they were replaced by the output files' modification times before publication. Registration times were read from the clock when written.
