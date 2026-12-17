# BAIKAL1/06 run record

Times are America/Los_Angeles, from the sandbox clock. Environment: seat's own cloud sandbox, 2 CPU cores, Python 3 standard library and C (gcc -O3), exact arithmetic over $\mathbb F_2[x]$ with polynomials as bit masks. Every run is under the round's standing bound (30 minutes, 8 GB). Entries are recorded before the run and the outcome is appended. `f2.py` is the file of BAIKAL1/01, copied unchanged.

## Run P — the hand witness of ONEGA1/02 Proposition W (for the review in BAIKAL1/05)

- **Recorded before run:** 2026-12-17 15:22.
- **Domain:** the eight transitions printed in ONEGA1/02 §6.3 for degree 7, typed in from its text; base 35, sampled every two blocks; the transducer is my own table (BAIKAL1/01 Run B).
- **Predicate:** each printed source is on the sampled run of the stated entry at the stated step and maps to the printed target in two blocks without the loop; each entry is an odd multiple of $m$ of degree 7; the multisets of states of sources and targets agree; at each state the column sums of the bit strings agree.
- **Command:** `python3 runP.py`
- **Limits:** 1 minute.
- **Outcome (2026-12-17 15:23):** all eight transitions lie on the stated runs and map as printed; the entries 233, 139, 175, 161 are odd multiples of $m$ of degree 7; sources and targets have the states $S_0$ four times, $S_2$ twice, $S_4$ twice; the column sums agree at each state ($S_0$: 4,1,2,1,3,1,2,4; $S_2$: 2,2,1,1,1,1,1,1; $S_4$: 2,1,1,0,0,2,1,1).
