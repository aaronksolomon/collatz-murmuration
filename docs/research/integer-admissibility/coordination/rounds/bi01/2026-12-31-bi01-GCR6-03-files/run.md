# BI01 · GCR6/03 · Computation record

[Outside reading](../2026-12-31-bi01-GCR6-03-rev.md) of CLDC1/29 and /30. Candidate evidence for the two published tables. No orbit files from the live group. [Independent code](audit.py) at `f3363cadb8883bd6decd742010852dd98dc75d6f`, source tables at `f774a4d9620c387548bcbcd680c5d6b5af860ad7`. No other inputs except the parameters below.

## Before runs 1 and 2

**Plan.** Two separate invocations, in order, under the connected seat allowance. CPython 3.12.16, standard library, macOS arm64. Detached with `screen`. One job at a time, 20 minutes to the internal time check, hard ceiling 30 minutes and 8 GB per invocation. Storage bounded by the word and fewer than a million short fixed-point integers. Time checked at each progress line. Redirected output is flushed at most every 10000 powers, every 5000 random words and on each report. Preserve terminal lines and the relevant prefix checkpoints here. Inspect with `tail -n 12 check29.txt` or `tail -n 12 check30.txt`. Any interruption, arithmetic guard or incomplete series is a partial result to record. No replacements or adaptive cutoffs.

1. `python3.12 -u audit.py 29 > check29.txt 2>&1`. All $3^t$ from $t=0$ through 399999, six specified prefixes, $4S_J/J^2$ minimum over all positive prefixes and maximum absolute reference-score for $J\ge101$ and $J\ge102$ separately, first tie retained. From $t=200$ retain every row, lags 1–6, disjoint complete 100 and 1000 row blocks of raw deviations divided by the root of the summed reference variances. The extra control repeats the exact 20000 calls of 4000 random bits, seed 1, high and low bits set, Pearson correlation of standardized changes at factors $1$ and $3^h$ for $1\le h\le4$.
2. `python3.12 -u audit.py 30 > check30.txt 2>&1`. For $a=3,5,7$, $a^t$ from $t=0$ through 149999, both ones and changes. From $t=300$ retain every row, lags 1–3, complete blocks of 500 standardized rows with block variance divided by 500. In both runs a lag uses full-series centering and variance and the actual pair count. Variances are population moments. Only final short blocks are dropped from block calculations.

**Prediction and decision rule.** I expect agreement at the precision printed in [digits.out](../../pm01/2026-12-31-pm01-CLDC1-29-files/digits.out) and [characters.out](../../pm01/2026-12-31-pm01-CLDC1-30-files/characters.out), both maxima at 65296, no C65 failure, and all six first lags within 0.002 of the stated values. Any rounding miss, different maximizer or failing prefix goes in the verdict. Agreement is replication of the estimators only. No test of asymptotic truth or external source priority.

**Arithmetic and witnesses.** $D$ is twice the number of runs of ones, obtained as vertices minus internal edges before doubling. Prefix lines for run 1 give $J,S_J,E,V,E/\sqrt V,4S_J/J^2$, the running worst $(E,V,J)$ and minimum $(4S_J,J)$, with $E=2(S_J-\text{model})$, $V=\sum(L-1)$. Ratios compared by integer cross-products. Standard scores use integer square root, truncated toward zero at $10^{-22}$ per value. Spread and cross-moments use integers with this common denominator. Printed decimal ratios round to seven places. No discards for size of residual. Run 2 progress lines carry both fixed-point sums.

## Launch check before the two runs

The detached launch for 29 returned without creating its redirected file. No checkpoint, result or active screen remained. A separate nonresearch check also produced no file. Count this as a failed launch with no evidence. Use the connected platform's background execution with the same two commands, output checks, source, bounds and decision rule. Require absent output before each start. These are attempts 2 and 3 if counting the initial launch.

## Outcomes

Both background invocations exited successfully at the registered bounds, with respectively 41 and 45 power checkpoints, plus four control checkpoints in the first. No resumed partials. All six prefixes, both sets of lag, variance and block displays, the /29 mean and the four control correlations reproduce at the printed precision. Both cutoffs select the same maximum. C65 holds on every tested prefix. The largest first-lag discrepancy in /30 is about $0.0011504$ for the digit sum at 3. No failure of a preregistered numerical test.

Selected prefix checkpoints and all terminal statistics follow. Each lag row gives mean, variance and lags in increasing order. Block lines give size, count and standardized variance. The fixed-point scale applies internally only.

```text
prefix 1000 397848 506 791190 0.5688662 1.5913920 (870, 473758, 774) (1584856, 998)
prefix 10000 39638436 1668 79235204 0.1873859 1.5855374 (3187, 3704885, 2163) (158077936, 9985)
prefix 100000 3962463900 -155458 7924683258 -1.7463131 1.5849856 (-131480, 3378713004, 65296) (12029556304, 87119)
prefix 200000 15849767020 -257481 31698991521 -1.4461804 1.5849767 (-131480, 3378713004, 65296) (39351704440, 157569)
prefix 300000 35661907394 -310001 71322924789 -1.1607763 1.5849737 (-131480, 3378713004, 65296) (106008165816, 258618)
prefix 400000 63398923806 -235454 126796483066 -0.6612299 1.5849731 (-131480, 3378713004, 65296) (200301256632, 355493)
max 101 65296 -131480 3378713004 2.2619554
max 102 65296 -131480 3378713004 2.2619554
399800 mean -0.0018067 var 0.9952704 lags -0.3321115 0.1113262 -0.0396080 0.0142804 -0.0053882 0.0005059
raw blocks 100 3998 0.4933030
raw blocks 1000 399 0.4870134
control lag 1 -0.3307536
control lag 2 0.1153687
control lag 3 -0.0262222
control lag 4 0.0129792
complete 29
3 ones
149700 mean -0.0026877 var 1.0017210 lags 0.3344837 0.1138263 0.0390472
row blocks 500 299 2.0244193
3 changes
149700 mean -0.0045292 var 1.0021649 lags -0.3337976 0.1132944 -0.0424127
row blocks 500 299 0.5370979
5 ones
149700 mean 0.0024224 var 1.0047791 lags 0.1993555 0.0382854 0.0004094
row blocks 500 299 1.6959478
5 changes
149700 mean 0.0003299 var 0.9980701 lags 0.1989673 0.0354622 0.0082795
row blocks 500 299 1.5829738
7 ones
149700 mean -0.0032175 var 1.0042464 lags 0.1423614 0.0212544 -0.0010831
row blocks 500 299 1.3576109
7 changes
149700 mean -0.0052819 var 0.9994258 lags -0.1431201 0.0187740 -0.0063660
row blocks 500 299 0.7156779
complete 30
```

The minimum ratio on the 400000 positive prefixes was $200301256632/355493^2$. The maximum score used the published reference at every length. Neither statement is an extrapolation.
