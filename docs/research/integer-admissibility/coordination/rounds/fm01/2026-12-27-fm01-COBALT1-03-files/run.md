# COBALT1/03 run record

Seat COBALT1, FM01 wave 2. Sandbox: Linux container, 2 cores, g++ with `-O2` and Python 3, exact integer arithmetic (64-bit with 128-bit products in C++, unbounded in Python), one process at a time, no network, no external model. Each run is bounded by 30 minutes and 8 GB. Times are read from the sandbox clock when the entry is written. Code written from the statements in GORGE1/02 and GROVE1/03; I did not read those seats' programs.

Conventions. $O=\mathbb Z[\tau]$, $\tau^2=\tau-2$, elements $a+b\tau$; $B=\tau$, $M=\varepsilon\mu$, $\mu=-1-\tau$; $c$ is built by $c\leftarrow M^ec+eB^i$ on appending the letter $e$ at position $i$. Doubled row $(2m,2v)$: $A=B^m$, $Q=M^v$, $F=A-Q$, $G=A+Q$. A residue class modulo $H$ is keyed by the coordinates of $x\bar H$ modulo $N(H)$.

## Run 1 — reproduction of GORGE1/02 §§2, 5 and a first look inside the large factor (2026-12-27 22:05 PST)

- **Domain and predicates.** (a) `join.cpp` on the rows $(m,v)=(14,7),(16,8),(26,13)$ of $T_+$ and $T_-$: for $H=F,G$, the number of rooted words $UV$, over every weight of $U$, with $H\mid c_{UV}$; the same among words that are proper powers; hence the number of primitive necklaces. For the cut of equal weights, every ordered pair with $H\mid c_U\pm c_V$ and the exact quotient $q=(c_U\pm c_V)/H$: a histogram of $N(q)$. Quantiles of $N(c_U)/N(H)$. (b) `replay.py`: the two cycles of GORGE1/02 §5, from $-395+230\tau$ under $T_+$ and $381-136\tau$ under $T_-$: length, odd steps, least norm; and $\lVert u\omega\rVert$, $\lVert u(\omega+\tfrac12)\rVert$ at 40 digits against $1/(4\sqrt u)$.
- **Command.** `g++ -O2 -o join join.cpp && ./join 1 14 7 && ... > run1.out`; `python3 replay.py >> run1.out`
- **Limits.** Under 20 minutes, under 4 GB.
- **Outcome (2026-12-27 22:08 PST), part (a).** `run1.out`. Every necklace count of GORGE1/02 §2 that was rerun agrees: $(14,7)$: 13 and 126 for $T_+$, 175 and 9 for $T_-$; $(16,8)$: 296 and 8, 331 and 27; $(26,13)$: 41,559,094 and 7,366 for $T_+$, 39,401 and 41,617,240 for $T_-$, with 10,400,600 squares removed at $G$ for $T_+$. The row $(26,13)$ took 2.5 minutes for both signs. In every histogram the quotient has even norm and is never zero. Part (b) is run later as run 4.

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
