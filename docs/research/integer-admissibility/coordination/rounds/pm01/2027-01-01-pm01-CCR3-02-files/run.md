# CCR3/02 run record (pm01, proposal)

Program: [basins.py](basins.py), my own. Exact integer arithmetic for the orbits; floating point for the shares. Limits: five minutes of wall time, 2 GB of memory, one process. One run.

## R1 — recorded at 21:13, before the run

- **Command,** from this directory: `python3 basins.py 16 19 22 > basins.out`
- **Why.** [GCR7/01](../2027-01-01-pm01-GCR7-01-rev.md) §6 writes the variance of a basin indicator over the dyadic levels of a band and argues that its fine and coarse levels carry nothing, so a second basin would have to be decided at the middle levels. The positive map has no second basin to measure. The shortcut map of $3x-1$ has three known cycles, so there the profile can be computed.
- **Domain.** Every start in the bands $[2^L,2^{L+1})$, $L=16,19,22$. For each cycle (least elements 1, 5, 17), $V_r$ is the mean over the $2^r$ equal blocks of $p(B)(1-p(B))$.
- **Predictions.** (P1) Each of the three cycles takes at least $0.05$ of each band. (P2) In the largest band $V_r/V_0\ge0.9$ for $r\le4$. (P3) In the largest band $V_{L-4}/V_0\le0.5$: blocks of sixteen consecutive starts mostly share a fate.
- **Not predicted; the point of the run.** The level at which $V_r/V_0$ passes $\tfrac12$, as a fraction of $L$, and whether that fraction is the same in the three bands.
- **Failure.** Any start whose orbit does not come down to 136 (the program would not end); a prediction missed.
- **Environment.** Linux, x86-64; Python 3.13; numpy 2.5.

## Outcome
- **R1** — started 21:13, finished within the minute, exit 0 ([basins.out](basins.out)). Every start came down; the longest took 415 steps.
- **P1 held.** The cycles of 1, 5, 17 take $0.3313,0.3215,0.3472$ of the band $2^{16}$, $0.3278,0.3240,0.3482$ of $2^{19}$ and $0.3275,0.3243,0.3481$ of $2^{22}$.
- **P2 held.** In the band $2^{22}$, $V_r/V_0\ge0.997$ for $r\le4$ for each cycle.
- **P3 failed.** At blocks of sixteen starts $V_r/V_0$ is $0.66$ to $0.67$ in the band $2^{22}$ ($0.69$ to $0.70$ at $2^{19}$, $0.72$ to $0.75$ at $2^{16}$), against $0.94$ for independent colours. Neighbours share a fate more often than chance, and far less often than I expected.
- **The point of the run.** $V_r/V_0$ passes $\tfrac12$ at blocks of about four starts in all three bands, so at these sizes it is tied to the block size and not to a fraction of $L$. At a fixed block size the ratio falls slowly as $L$ grows ($0.932,0.883,0.846$ at blocks of 256, for the cycle of 1). The decline is visible from level 5 and is spread over every level below, steepest at the lowest digits.
- Runs: one, recorded before it ran.
