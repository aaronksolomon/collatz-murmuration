# XP01 · CCR2/03 · run record

Limits per run: 30 minutes wall time, 8 GiB virtual memory (capped by the shell), exact integer arithmetic. Python 3 with numpy, one process. Commands name only files in this directory.

## Run R5 · recorded 2026-12-31, 23:30 Pacific, before it ran

**Program.** `duallaw.py`, written for this wave. Its part B reuses the search of CCR2/02 (`c52search.py`, copied in unchanged as a function, with the same exact checks).

**Part A: the summed dual law along $2^i$.**
- Compute the ternary digits of $2^i$ for $i<3000$ by exact doubling in base 3.
- $G_3(2^i)=\sum_j f(\{2^i/3^j\})$ over every position $j$ at or below the top digit. The test $\{N/3^j\}\in[\tfrac14,\tfrac34)$ is exact: $4(N\bmod3^j)\ge3^j$ and $4(N\bmod3^j)<3\cdot3^j$.
- Control: the ternary digit sum minus its mean, along the same orbit.
- Report the Pearson correlations at lags 1 to 6 over $1000\le i<3000$, after a least-squares linear trend is removed from each series.
- *Prediction:* 0 at every lag for $G_3$; $2^{-k}$ for the digit sum.
- *Refutation:* a lag with $|\text{corr}|>0.1$ for $G_3$, or a digit sum far from $2^{-k}$ (which would void the method).

**Part B: C71 against fair coins.**
- For $B=12,\dots,72$, take every reflected poor half $r_0$ from CCR2/02's search, and count the changes in its partner halves: the following half (interfaces $2B$ to $4B-1$ from $r_0$) and the preceding half (from $2^{-2B}r_0$).
- Report, per depth, the number $2A$ of partner halves; their mean and variance, against $B$ and $B/2$ for $\mathrm{Bin}(2B,\tfrac12)$; their least value; and the binomial prediction for the least of $2A$ draws, the least $x$ with $2A\cdot P(\mathrm{Bin}\le x)\ge\tfrac12$.
- Report the window minimum too, which must equal CCR2/02's.

**Command.** `python3 duallaw.py`

**Stop rule.** A window minimum that differs from CCR2/02 voids part B.

### Run R5 · outcome, appended 23:34

23:31:23 to 23:32:50, exit 0, wall time 87 s. Output: [R5.out](R5.out).
- **Part A.** The digit test agrees with integer arithmetic for $i<60$.
  - $G_3$ correlations at lags 1 to 6: $+0.025,-0.013,-0.006,-0.003,+0.018,-0.001$. Noise for 2000 rows is about 0.022.
  - Digit-sum control: $+0.478,+0.194,+0.059,+0.015$ against $2^{-k}$: $0.5,0.25,0.125,0.0625$.
- **Part B.** The window minima equal CCR2/02's at every depth from 12 to 72 where a poor half occurs. The partner-half statistics are in R5.out.

## Run R6 · model arithmetic, run at 23:33 *before* it was recorded (disclosed)

`python3 model.py` evaluates the fair-coin model of part B: the expected number of poor halves, $\sum_{j\le k}\binom{2B}{j}(3/4)^B/3$, and the binomial least of $2A$ draws plus $k$, for $B=72,\dots,1000$, with the asymptote. It iterates no map. **It ran before this entry was written, contrary to the record-first rule.** It is in the folder so that it can be rerun.
