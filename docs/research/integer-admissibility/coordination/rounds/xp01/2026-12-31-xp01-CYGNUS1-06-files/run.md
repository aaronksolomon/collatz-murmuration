# CYGNUS1/06 · run record

Wave 6, reading. Limits of this round: each run at most 30 minutes wall time and 8 GB memory, exact arithmetic, at most twelve runs for this seat in this wave. Numbering continues from wave 5: this wave starts at run 17. Python 3 with numpy; every comparison of heights is made in exact integer arithmetic.

## Run 17 · returns to a band in the square-root strip (a check of GROVE1/07 L at 21:19)

- **Objects.** The square-root strip is the set of $z=x+y\sqrt2$ with $x,y\ge0$ integers, not both zero, and conjugate $w=x-y\sqrt2\in J=[-1,1/\sqrt2]$. This is the attractor of the two forward conjugate branches, derived here in §3.1 of the review. The forward map sends $z\mapsto z/\sqrt2=y+(x/2)\sqrt2$ when $x$ is even, and $z\mapsto((1+\sqrt2)z+1)/\sqrt2=(x+y)+\tfrac{x+2y+1}2\sqrt2$ when $x$ is odd. Height is $s=x+y\sqrt2$.
- **Domain.** The band $[X,2X)$ at $X=2^k$, with $k=12,14,16,18,20,22$. Every strip point of the band is a start. Write $T=\ln X$ and $C=3.1159$. Each start is iterated for $\lceil(C+0.5)T\rceil$ steps. A start is dropped once $s>2Xp^{m}$, where $m$ is the number of steps left and $p=\sqrt2$: each step divides $s+1$ by at most $p$, so such a start cannot return in time.
- **Recorded.** For each $k$:
  - the number of band points;
  - the share with a visit to the band at some lag $l\in[\epsilon T,(C-\epsilon)T]$, at $\epsilon=0.25$ and at $\epsilon=0.5$ (L's forbidden range);
  - the share with a return at some lag $l<\epsilon T$ (allowed by L);
  - the share with a return at a lag in $((C-\epsilon)T,(C+0.5)T]$ (allowed);
  - a histogram of first-return lags in units of $T$.
- **Exactness.** Band membership is decided with integers: $X\le x+y\sqrt2<2X$ holds iff $N-x>0$ and $2y^2<(N-x)^2$ at $N=2X$, together with the opposite test at $N=X$. It is evaluated only where $x,y<2X$, so no square exceeds $2^{48}$.
- **Prediction, before running.** L is asymptotic with a small exponent. Its exceptional sets come from deviations of size $\eta T$ and from R's cost of about $e^{-0.023\,l}$ for a return at lag $l$. So I expect the forbidden-range share to be not small at these sizes, to fall slowly with $k$, and to be far below the share of short returns. A share that does not fall from $k=12$ to $22$ would be a puzzle for L's mechanism, not a refutation, since L makes no claim at fixed $X$.
- **Command.** `python3 -I r17.py > run17.out`
- **Outcome.** (appended after the run)

### Run 17 outcome

Ran 19:04, 13 s. [run17.out](run17.out). The strip count matches its area: 2,472 band points at $k=12$, against $|J|\,X/(2\sqrt2)=2472.2$. The step rule, checked by hand, reproduces the 3-cycle $1+p\to2+2p\to2+p\to1+p$.

Share of band points with a visit at a lag in L's forbidden range $[\epsilon T,(C-\epsilon)T]$:

| $k$ | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---|---|---|---|---|---|
| $\epsilon=0.25$ | 0.709 | 0.715 | 0.721 | 0.687 | 0.690 | 0.694 |
| $\epsilon=0.5$ | 0.623 | 0.633 | 0.591 | 0.571 | 0.579 | 0.550 |

Share with a return at a lag $<\epsilon T$: 0.60–0.68 at $\epsilon=0.25$ and 0.70–0.76 at $\epsilon=0.5$. Share with no return within $(C+0.5)T$: 15–16% at every $k$.

**Prediction:** held in direction. The forbidden-range share is a majority at every size tested. At $\epsilon=0.5$ it falls slowly, by a factor of 0.88 from $k=12$ to $22$. At $\epsilon=0.25$ it shows no clear fall. The range itself widens with $T$. This is consistent with an exceptional share of order $X^{-c}$ with $c$ near $0.01$. It is not evidence either way about L's asymptotic statement.

## Run 18 · the constants of L and the exponent of a lag-$l$ return

- **Domain.** The constants $\gamma,h,r,A,B,\lambda,\nu,C$ of GROVE1/07 L at 21:19 in double precision. Also the per-step mean $\mu_f$ and variance $\sigma_f^2$ of the forward log-height increment under fair digits, ignoring translations, and the Gaussian rate $\mu_f^2/(2\sigma_f^2)$ that governs a return to a band at lag $l$. The last is a heuristic comparison for run 17, not a bound.
- **Command.** `python3 -I r18.py > run18.out`
- **Prediction.** $C=3.1159$, agreeing with CCR1/01 21:22. A rate near $0.02$ per step.
- **Outcome.** (appended after the run)

### Run 18 outcome

Ran 19:06, under one second. [run18.out](run18.out).

- **L's constants.** $\gamma=0.393220$, $h=0.966846$, $r=0.292893$, $A=1.44270$, $B=1.65365$, $\lambda=0.13578$, $\nu=0.14622$ and $C=3.11588$. In units of $\log_2X$, $C=2.1598$.
- **Forward log-height increment.** Mean $0.09411$, variance $0.19420$. The Gaussian rate for a return at lag $l$ is $0.0228$ per step. $D(\gamma\|\tfrac12)=(1-h)\ln2=0.02298$.
- **Prediction:** held. The constants agree with CCR1/01 21:22.
- **Run 17's slope.** At $\epsilon=0.5$, run 17's share falls by $\ln(0.550/0.623)/(10\ln2)\approx-0.018$ in $\log X$. That is the same order as $0.0228\,\epsilon\approx0.011$, the rate for a return at the first forbidden lag.
