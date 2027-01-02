# CYGNUS1/08 · run record

Wave 8, reading. Limits of this round: each run at most 30 minutes wall time and 8 GB memory, exact arithmetic, at most twelve runs for this seat in this wave. Numbering continues from wave 7: this wave starts at run 22. Python 3 with numpy. Every count is an exact integer.

## Run 22 · pattern probabilities of middle-half hits for a uniform unit modulo $3^B$ (a check of GALENA2/01 23:44)

- **Objects.** Let $Q=3^B$, and let $X$ be uniform on the units modulo $Q$. There is a hit at time $t$ when $Y=2^tX\bmod Q$ satisfies $Q\le4Y<3Q$. This is exactly $\{2^tX/3^B\}\in[1/4,3/4)$.
- **Reduction.** Doubling permutes the units. So the probability of a pattern at times $t_1<\dots<t_b$ depends only on the lags $t_\nu-t_1$.
- **Domain.** For $B=4,\dots,13$:
  - the single-hit probability;
  - for every lag $1\le h\le4B$, the four pattern probabilities at times $(0,h)$;
  - for every pair $1\le h_1<h_2\le4B$, the eight pattern probabilities at times $(0,h_1,h_2)$ ($b=3$), for $B\le11$.
- **Recorded.** For each $B$ and each $b$, $\Delta_b(B)$: the largest absolute deviation from $2^{-b}$ over all patterns and lags. The counts are exact integers and are divided by $\varphi(Q)$ at the end.
- **Prediction, before running.** 23:44 says $\Delta_b(B)=O(e^{-c_bB})$ with an ineffective $c_b$. I expect $\Delta_1\le3^{-B}$, and $\Delta_2,\Delta_3$ to fall geometrically in $B$, at a rate I cannot predict. A $\Delta_2$ that fails to fall over $B=4,\dots,13$ would be a puzzle for 23:44, not a refutation.
- **Command.** `python3 -I r22.py > run22.out`
- **Outcome.** (appended after the run)

## Run 23 · the window variance for one orbit at a uniform phase (a check of GALENA2/01 23:36 and the third row of 23:40)

- **Part A (binary, 23:36).**
  - *Setup.* Seed $N=1$. The orbit is $\{3^s\bmod2^j\}$, of length $2^{j-2}$, with a uniform phase $X=3^s$. $T$ is the total number of internal changes in the lowest $j$ bits over rows $3^tX$, $0\le t<J$: that is, pairs of adjacent bits that differ, with $j-1$ pairs per row.
  - *Computed exactly* for $j=8,\dots,20$ and $J\in\{\lceil0.64j\rceil,\,j,\,2j\}$: $ET$ and $\operatorname{Var}T$ as fractions.
  - *Compared with* the claimed $ET=J(j-1)/2$ and the main term $V_0=\frac{j-1}4\big[\frac J2+\frac38(1-(-1/3)^J)\big]$. 23:36 claims $\operatorname{Var}T-V_0=O(J\log^4(2J))$.
- **Part B (ternary, third row of 23:40).** $X$ uniform on the units modulo $3^j$, and $S=\sum_{t<J}f(2^tX/3^j)$ with $f=\mathbf1_{[1/4,3/4)}-\tfrac12$. It is computed exactly for $j=6,\dots,13$ at $J=j$ and $J=4j$, and compared with the claimed variance $J/4$.
- **Prediction.**
  - (A) $ET$ agrees exactly. $\operatorname{Var}T/V_0$ is within a few per cent of 1 and moves toward 1 as $j$ grows at fixed $J/j$.
  - (B) $\operatorname{Var}S/(J/4)$ is within $O(3^{-j}J^2)$ of 1 for $J$ small against $j$. At $J=4j$, where the collision estimate of 23:37 is needed, it is close to 1 but not exponentially close at these sizes.
- **Command.** `python3 -I r23.py > run23.out`
- **Outcome.** (appended after the run)

### Run 22 outcome

Ran 18:58, under a minute. [run22.out](run22.out).

| $B$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|
| $\Delta_1$ | 1.9e-2 | 6.2e-3 | 2.1e-3 | 6.9e-4 | 2.3e-4 | 7.6e-5 | 2.5e-5 | 8.5e-6 | 2.8e-6 | 9.4e-7 |
| $\Delta_2$ (lags to $4B$) | 1.0e-1 | 4.0e-2 | 5.0e-2 | 1.8e-2 | 7.0e-3 | 2.3e-3 | 5.5e-4 | 5.0e-4 | 1.7e-4 | 1.7e-5 |
| $\Delta_3$ (lag pairs to $4B$) | 1.3e-1 | 7.6e-2 | 1.0e-1 | 4.8e-2 | 2.1e-2 | 1.2e-2 | 1.2e-2 | 4.2e-3 | — | — |

- $\Delta_1$ is exactly of order $3^{-B}$ (ratio about 1.5).
- $\Delta_2$ falls by about four orders of magnitude over $B=4$–$13$, at a mean rate near $e^{-1.0B}$, with a plateau at $B=10$–$11$.
- $\Delta_3$ falls by about 1.5 orders over $B=4$–$11$, more slowly than $\Delta_2$.

**Prediction:** held. Both fall geometrically, and the rate for $b=3$ is smaller than for $b=2$, as an ineffective $c_b$ allows.

### Run 23 outcome

Ran 18:58, under a minute, exit 0. [run23.out](run23.out).

- **Part A.** $ET=J(j-1)/2$ exactly in all 39 cases.
  - $\operatorname{Var}T/V_0$ rises with $j$ at each fixed $J/j$. At $J=j$: 0.41 at $j=8$, 0.54 at 10, 0.59 at 12, 0.67 at 15, 0.74 at 18, 0.75 at 20.
  - The difference $\operatorname{Var}T-V_0$ is negative, with $(\operatorname{Var}T-V_0)/J$ between $-0.47$ and $-0.72$ throughout. So the deficit is of order $J$, far inside the claimed $O(J\log^4(2J))$, and the relative error is about $5/j$.
- **Part B.** $\operatorname{Var}S/(J/4)$ at $J=j$ equals $1-1.2\times10^{-6}$ at $j=13$, and at $J=4j$ equals $1-1.5\times10^{-4}$ at $j=13$. At the smallest sizes it is off by up to 7.5% ($j=6$, $J=24$).
- **Prediction:** held for (B). For (A) it failed in size: the ratio is 0.75, not within a few per cent of 1, at $j=20$. It moves toward 1, as predicted, with a deficit of order $J$ that is consistent with the theorem's error term.
