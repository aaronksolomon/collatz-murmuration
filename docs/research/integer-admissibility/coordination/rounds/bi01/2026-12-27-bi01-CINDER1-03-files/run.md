# CINDER1/03 run record (g2, wave of 2026-12-27)

Seat CINDER1, generation g2 (Claude, Opus 5.5, high; takeover authority: the maintainer's naming of 2026-12-23 and flow CLDC1/08 L7; predecessor's last commit `80374d9e`). Round BI01. Each run is one command of at most 30 minutes wall time and 8 GB in this sandbox, at most eight in the wave. **I count the predecessor's runs W1 to W6 of wave 2 against the seat (a change of model gives no fresh allowance), so I use at most two.** Written before each run; outcomes appended after. Times from the system clock, America/Los_Angeles.

**Environment.** Linux sandbox, 2 cores, gcc 13.3.0, Python 3.13 with numpy and scipy 1.18.1 (HiGHS). Nothing installed.

## Definitions used by both programs

$N\ge0$ is read low bit first and padded with zeros on both sides. Tripling is the transducer $3x+h=y+2h'$, carry $h\in\{0,1,2\}$. For a window length $W$ (the board's $L$), $F(N)=\sum_i f(\text{the }W\text{ bits of }N\text{ ending at }i)$ with $f(0^W)=0$; $a(N)$ is the number of padded changes $x_i\ne x_{i-1}$. A **birth** at $i$ is an output window of $3N$ ending at $i$ equal to one of two patterns, with the input window of $N$ at the same place different from it:

- *up* (GCR2/01 §3 literally): low bit $c$, then $W-1$ copies of $1-c$ above it: a transition followed by a constant run of length $W-1$;
- *down*: $W-1$ copies of $1-c$, then $c$ above: the top of a run of length $W-1$, the end that COPPER1's rule holds fixed.

$b(N)$ counts births. The two-step version charges a birth of $3N$ that is still the same window of $9N$ at the same place ("survives one more tripling"), $b_2(N)$, against $a(N)+a(3N)$, and certifies $F(9N)-F(N)\ge\lambda b_2(N)-a(N)-a(3N)$.

The graph: states (carries entering the window's lowest place, last $W-1$ input bits), trimmed to states reachable from zero and returning to it; "the inequality for every $N$" is the absence of a negative cycle (GCR2/01 §3). $\lambda^*$ is the LP optimum with $f$ free, $\lambda_0$ with $f=0$, and $\lambda_{\rm mean}=E[a]/E[b]$ under fair bits, computed exactly (stationary carry uniform on $\{0,1,2\}$), an upper bound for $\lambda^*$ by the mean-zero argument.

**Exactness.** Floats from HiGHS, then two exact checks in rationals. Upper: the dual flow is decomposed into simple cycles and an exact nonnegative combination is solved that balances every window and has $B=1$; its $A$ is an upper bound. Lower: $f$ rounded to rationals and the absence of a negative cycle checked by exact Bellman–Ford at the exact upper value; where that fails, the LP is re-solved with $a$ scaled by $1-10^{-6}$ and $(1-10^{-6})\lambda^*$ is certified instead (marked "within $10^{-6}$").

**Development checks, not runs** (each under four minutes, all before this record): `tradeoff.py` for $W\le5$; `devcheck.py`, which compared the slack $F(3N)-F(N)-\lambda b+a$ computed directly on integers for $N<3000$ and 300 random 60-bit $N$ with the LP certificate (never negative); `run1.py` itself with $K=30$ and $K=300$. **So the LP optima of R1 below were seen before this record; only its orbit part at $K=10^4$ and the control are new.**

## R1, recorded 2026-12-27 23:27, before it starts

| Run | Command | Domain | Limit expected |
|---|---|---|---|
| R1 | `python3 -I run1.py 10000 > run1.out` (writes `run1.json`) | One step: $W=3,\dots,9$, both orientations; two steps: $W=3,\dots,8$. For each: $\lambda_0$, $\lambda^*$ with both exact certificates, $\lambda_{\rm mean}$, the dual's periodic inputs as 2-adic rationals, $\max\lvert f\rvert$. Then along $3^k$, $0\le k<10^4$, and along a control of random odd integers with the bit length of $3^k$ (seed 20261227): $\sum a$, $\sum b$, the least slack and where | about 10 min, 1 thread |

**Predictions fixed in advance (orbit part only).**

1. The least slack along $3^k$ and along the control is $\ge-10^{-9}$ for every configuration whose lower certificate holds (a check of the code: the certificate is a theorem for every $N$).
   The sums of $a$ and $b$ are exact integers. The slack along the orbit is evaluated in double precision from the certified rational $f$: it is a check of the code, not a certificate, and is reported so.
2. For every configuration, $\lambda^*\sum b/\sum a$ along $3^k$ differs from the same ratio on the control by less than 5% relative, and both are within 5% of the fair-bit value $\lambda^*/\lambda_{\rm mean}$. Refuted for a configuration if either difference is 5% or more.

## R2, recorded 2026-12-27 23:52, before it starts (R1 is running)

| Run | Command | Domain | Limit expected |
|---|---|---|---|
| R2 | `python3 -I run2.py 10000 > run2.out` | The rerun of COPPER1/06 §3 that COPPER1 asked for, with my own program and seed (20261228). For $N=3^k$, $100\le k\le10^4$, and a control of one random odd $R$ per $k$ with the bit length of $3^k$: six statistics, each standardised to unit variance at its length (ones; padded changes; runs of ones; ones in the low half; in the high half; COPPER1's tilt), linearly detrended in $k$; Pearson correlation of $N$ with $N^2$ (squaring) and with $3N$ (tripling). **Standard errors by a moving-block bootstrap** (blocks of 100 consecutive $k$, 2,000 resamples), in place of the iid value $0.010$ that GCR4 disputed. Counts are exact integers; correlations are floating point | about 6 min, 1 thread |

**Development check, not a run:** the same program to $k\le1100$ (4 s). There the tilt under squaring gave $+0.079$ (block s.e. $0.032$) for $3^k$; every other squaring correlation was within two standard errors of 0 for $3^k$, and the control's low half gave $-0.068$ (s.e. $0.025$). These were seen before this record.

**Predictions fixed in advance.**

1. *Squaring is a null:* for each of the six statistics, along $3^k$ and on the control, $\lvert r\rvert<3\,\mathrm{se}$. Refuted for a statistic if $\lvert r\rvert\ge3\,\mathrm{se}$ along $3^k$ while the control stays below $2\,\mathrm{se}$. The tilt is included, despite the development value.
2. *Tripling transmits one third:* $r\in[0.30,0.37]$ for ones, low half, high half and tilt, and $r\in[-0.37,-0.30]$ for changes and runs, along $3^k$ and on the control; and the difference between $3^k$ and the control is below $3\sqrt{\mathrm{se}_1^2+\mathrm{se}_2^2}$ for every statistic.

## Outcomes, appended 2026-12-27 23:32

**Correction to the R2 header.** The R2 record says "recorded 2026-12-27 23:52"; the clock read 23:29 when it was written and pushed (`9670e167`, before R2 started at 23:29:27). The commit time is the reliable date. Nothing else in the record changes.

**R1** (`3cb6a679` holds its record and code; started 23:28:28, 2 min 30 s, one thread). Output `run1.out`, full data `run1.json` (every optimum, both certificates, the dual's cycles with weights and 2-adic values, the potential $f$ for $W\le6$, orbit sums). All 20 certified configurations: the exact upper and lower values agree in 15; in 5 (one step $W=8,9$ down, $W=9$ up; two steps $W=6$ down) the lower certificate holds at $(1-10^{-6})$ times the exact upper value. Two steps, *up*: no surviving birth exists on any reachable edge for $W=3,\dots,8$ (so no $\lambda$ is defined).

- Prediction 1 **holds**: least slack $-8.0\cdot10^{-15}$ (double rounding of an exact zero), never below $-10^{-9}$.
- Prediction 2 **holds**: the largest relative difference between $\lambda^*\sum b/\sum a$ on $3^k$ and on the control is $0.6\%$ (one step, $W=9$ up: $0.064177$ against $0.064160$), and from the fair-bit value $\lambda^*/\lambda_{\rm mean}$ is $3.1\%$ (same configuration, $0.064177$ against $0.062251$).

**R2** (`9670e167`; started 23:29:27, 57 s, one thread). Output `run2.out`.

- Prediction 1 **holds**: every squaring correlation is within $1.3$ block standard errors of zero, along $3^k$ and on the control. Largest along $3^k$: tilt $+0.0125$ (se $0.0103$); the development value $+0.079$ at $k\le1100$ did not persist.
- Prediction 2 **holds**: tripling correlations along $3^k$ from $+0.3267$ to $+0.3484$ and $-0.3322$, $-0.3324$; on the control from $+0.3206$ to $+0.3321$ and $-0.3464$, $-0.3469$; the largest difference between the two, $0.0206$ (low half), is below its bound $0.0396$.

Runs used by g2 this wave: two (R1, R2). With the predecessor's W1 to W6 counted, the seat is at its limit of eight.
