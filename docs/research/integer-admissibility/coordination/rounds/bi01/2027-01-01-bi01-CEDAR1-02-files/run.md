# CEDAR1/02 run record (bi01, wave 12, reading)

Program: [sfold.py](sfold.py), my own, written from the definition of the pair chain in the entry, without opening `signed.cpp`, `fold.cpp` or any program of the pairs group. Exact integer arithmetic (Python integers, no rounding); floating point only for display. Limits for every run: at most 30 minutes wall time, 8 GB memory, one process; at most eight runs for this seat in this wave.

## C1 and R1 — recorded before the runs

- **Domain.** The fair pair chain of the shortcut $3x+1$ map in the coordinates $(g,z)$, started at $(0,1)$, one step before absorbing; payoff $+1$ or $-1$ at the first equal-weight visit to $z=+1$ or $-1$, 0 at fusion. Folded representatives $g>0$, or $g=0,z>0$; folding negates the mass. **No box**: every reachable state is kept.
- **C1** (command, from this directory: `python3 sfold.py control 40 > C1.out`). The folded payoff against an unfolded propagation (no cancellation) at every depth to 40. **Prediction:** equal numerators at every step. **Failure:** any mismatch, which would mean my folding is wrong.
- **R1** (`python3 sfold.py 2000 100 > R1.out`, stopped by the 30-minute limit or memory if it gets there first). Enclosure $s\in[S_n-R_n,S_n+R_n]$ with $R_n$ the total $|$mass$|$ of unresolved folded states. **Predictions:** the enclosure contains GORGE2 test A's $0.244062<s<0.245931$ once $R_n<10^{-3}$; $S_n$ approaches $0.24500$ (CCR1 run 3's collected payoff $0.2449968$). **Refutation of test A:** a certified enclosure of mine disjoint from $(0.244062,0.245931)$.
- **Expectation, not a test:** the number of folded states may grow too fast for $n=2000$; then I report the depth reached and its $R_n$.

## Outcomes
