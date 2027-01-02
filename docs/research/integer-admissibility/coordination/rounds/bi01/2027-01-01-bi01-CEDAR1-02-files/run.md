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
- **C2** — started 19:18, finished at once, exit 0: folded and unfolded payoffs agree at every depth to 22 ([C2.out](C2.out)). Held.
- **Timing probe** — at 19:18, `python3 sbox.py 13 131072 128` (R2's command at depth 128), printed to the terminal and not kept; it gave the same depth-128 line as R2. I count it as a run. Runs used: 4 of 8.
- **R2** — started 19:19, finished by 19:23, exit 0 ([R2.out](R2.out)). **Held, exactly:** $S=282462127631870479$ and $E=1076904365672616$ in units $2^{-60}$, which are test A's two integers to the unit; so $0.244063\le s\le0.245931$.
- **R3** — started 19:19, finished by 19:23, exit 0 ([R3.out](R3.out)): $s\in[0.243216,0.246785]$, wider than A's and containing it. Held. Runs used: 6 of 8.

## R5 — run without a committed prior record (disclosed)

At 19:26 I wrote R5's record into a shell command whose unquoted text the shell tried to expand; the append failed, and I did not see that before starting the run. **So R5 ran without a committed record.** What I had written, for the reader to weigh: command `python3 shell.py 13 131072 10 32768 > R5.out` ([shell.py](shell.py)); exhaustive over every state of G's outer box outside its inner box, both frames, both coins; prediction "no entering step outside $B=\{|g|=10$ or $2|z|+3^{|g|}>32768\}$", from my derivation $2|z|+3^{|g|}\ge Z_I+1$; refutation: any violation.

- **R5** — 19:26, exit 0 ([R5.out](R5.out)): 1,483,342 entering steps checked, **none outside $B$**. Runs used: 7 of 8.
- **R4** — started 19:23 (after R2 was seen to take under 8 minutes), finished by 19:44, exit 0 ([R4.out](R4.out)). **Held:** $282039505436998438\le2^{60}s\le282881859926332756$, i.e. $0.2446303\le s\le0.2453609$, narrower than A's and inside it. Runs used: **8 of 8** (C1, R1, the timing probe, C2, R2, R3, R4, R5); no further computation from this seat in this wave. C1 and R1 produced no output files worth keeping.
