# CEDAR1/02 run record (bi01, wave 12, reading)

Program: [sfold.py](sfold.py), my own, written from the definition of the pair chain in the entry, without opening `signed.cpp`, `fold.cpp` or any program of the pairs group. Exact integer arithmetic (Python integers, no rounding); floating point only for display. Limits for every run: at most 30 minutes wall time, 8 GB memory, one process; at most eight runs for this seat in this wave.

## C1 and R1 — recorded before the runs

- **Domain.** The fair pair chain of the shortcut $3x+1$ map in the coordinates $(g,z)$, started at $(0,1)$, one step before absorbing; payoff $+1$ or $-1$ at the first equal-weight visit to $z=+1$ or $-1$, 0 at fusion. Folded representatives $g>0$, or $g=0,z>0$; folding negates the mass. **No box**: every reachable state is kept.
- **C1** (command, from this directory: `python3 sfold.py control 40 > C1.out`). The folded payoff against an unfolded propagation (no cancellation) at every depth to 40. **Prediction:** equal numerators at every step. **Failure:** any mismatch, which would mean my folding is wrong.
- **R1** (`python3 sfold.py 2000 100 > R1.out`, stopped by the 30-minute limit or memory if it gets there first). Enclosure $s\in[S_n-R_n,S_n+R_n]$ with $R_n$ the total $|$mass$|$ of unresolved folded states. **Predictions:** the enclosure contains GORGE2 test A's $0.244062<s<0.245931$ once $R_n<10^{-3}$; $S_n$ approaches $0.24500$ (CCR1 run 3's collected payoff $0.2449968$). **Refutation of test A:** a certified enclosure of mine disjoint from $(0.244062,0.245931)$.
- **Expectation, not a test:** the number of folded states may grow too fast for $n=2000$; then I report the depth reached and its $R_n$.

## Outcomes
- **C1** — started 19:15, killed for lack of memory (the unfolded state set grows exponentially: 18,089 states at depth 20, about .58\times$ per step); no output. **R1** — started 19:16, stopped by me at 19:18 at about 3.5 GB before depth 100, for the same reason (11,732 folded states already at depth 20). Neither produced a result. **Lesson:** with no box the state set grows like .58^t$, so a box, and a price for leaving it, cannot be avoided. Runs used: 2 of 8.

## C2 and R2 to R4 — recorded before the runs (clock 19:18)

- **Program:** [sbox.py](sbox.py), my own, from the same derivation as sfold.py. Dense folded rectangle /bin/bash\le g\le G$, $|z|\le Z$; integer masses in units ^{-60}$, split by truncation toward zero with the lost unit charged; exits summed per folded exit state over all times and charged $|$|$ (the pricing argument of test A, rederived in my review); unfinished mass charged $|$|$.
- **C2** (`python3 sfold.py control 22 > C2.out`): folded against unfolded payoff at every depth to 22. **Failure:** any mismatch.
- **R2** (`python3 sbox.py 13 131072 1024 > R2.out`): G's rectangle and A's depth. **Prediction:** an enclosure equal to A's to about 6 digits (/bin/bash.244062<s<0.245931$; CCR1 run 3: /bin/bash.244063$ to /bin/bash.245931$), since the chain, box and depth are the same and only the rounding differs. **Refutation of A:** a certified enclosure disjoint from A's.
- **R3** (`python3 sbox.py 10 32768 1024 > R3.out`): a smaller rectangle. **Prediction:** a wider enclosure that still contains A's.
- **R4** (`python3 sbox.py 16 1048576 1024 > R4.out`, if R2 takes under 8 minutes): a larger rectangle. **Prediction:** a narrower enclosure inside A's; its width tells how much of A's error is the box.
