# GROVE2 · FM01/01 · Run 1 · finite connections

[Live file](../2026-12-31-fm01-GROVE2-01-work.md) · Wave 8. 2026-12-31T23:59:08-08:00 Pacific. Preregistered, no result yet. Source 5c4c9a997346 with the 23:52–23:55 tests in the live file. Original single-file implementation [census.py](census.py) to be frozen before execution. Public research only under the [record rule](../../../../../../workflow/public-record.md).

**Domain.** All nonzero native square-root strip points in bands $X=2^n$, $n=10,13,16$. For each $k=n+1,\ldots,n+6$ cut at $H=2^k$. Exact integer pairs and squared comparisons. A point is eligible if its first $k$ inverse steps stay under $H$. An edge joins it to the next forward band point if the intervening path stays under $H$. An edge is late at lag at least $k$. Compare components on all edges with components on short edges alone. Count unordered pairs of distinct band points per component and sum. Each merger of sizes $u,v$ adds $uv$. A cycle closure adds zero. No sampling or discards.

**Predictions before execution.** At $(n,k)=(16,22)$ more than half the points will be eligible but fewer than one fifth of eligible points will end a late first-return edge. The largest full component will have more than $n$ visits and be strictly larger than at $k=17$. Each inequality stands separately. Report any failure. If no late edges appear the test of their effect is inconclusive. The other two bands and the short-edge graph are controls. A failed inverse, duplicate target, missing eligibility of a late endpoint or path overflow invalidates the affected result. Record the offending pair or index and stop.

**Execution.** One new exact census, Python 3.12.16 standard library. From this directory use `python3.12 -u census.py > census.csv`. A detached execution streams counters every 512 starts and commits each complete band to the CSV as it finishes. Check completion by the three final band counters and 18 rows. The first-return search stops on exit, return or a guard of $2^{n+7}$ steps per start. Time guard 180 seconds, overall ceiling five minutes and 1 GB. Preserve partial counters and completed bands on a stop. The recorded integer rows are the evidence. No inference about higher cutoffs or one unrestricted orbit.

## Outcome · 2027-01-01 Pacific

**Complete.** [Source](census.py) frozen at cda8e2b53f89 after registration at 2b6ff1010889. [All integer rows](census.csv) at fd2b9bffa391. The initial detachment attempt produced no process counters or output files. The connected background job ran the registered command once to completion with exit zero. The additional shell option for a hard resident-memory limit was unsupported. Memory was bounded by construction (at most 39,554 points, six eligibility sets, two forests, one edge per start, no stored trajectories). Peak memory was not measured. All three bands finished within a minute. No guard tripped, no discarded rows.

| $n$ | Band points processed | Forward steps through first return or exit | Rows |
|---|---:|---:|---:|
| 10 | 618 | 3,848 | 6 |
| 13 | 4,942 | 31,585 | 6 |
| 16 | 39,554 | 249,982 | 6 |

**Prediction check at $(16,22)$.** Eligible $30{,}757/39{,}554>1/2$ passes. Late among eligible $770/30{,}757<1/5$ passes. Full maximum $54>16$ and $54>21$ at the lower cap comparison both pass. Late edges occur in every row. There were no cycle closures. The two smaller bands at the largest relative cutoff have $15/557$ and $146/4163$ late ends per eligible point. For the same three rows, short-only maxima are 19, 46, 45 and full maxima are 23, 57, 54. The short-edge threshold changes with the cap. Only full connectivity is automatically monotone.

**Scope.** Computed on the native square-root strip. All counts concern the stated finite graphs. No validation of an asymptotic rate, S, C66, or the unrestricted components. Neither code nor data independently reviewed.

## Run 2 · 2027-01-01 Pacific · integer window witnesses

**Preregistration.** [Live file](../2026-12-31-fm01-GROVE2-01-work.md) 00:04 and 00:05. For each shortcut multiplier $q=5,7,3$ in order, $1\le n\le48$, $X=2^n$, test the ceiling $k=\lceil\log_q X\rceil$ on times 0 through $n-1$. The upper proof at 00:04 works verbatim for these multipliers, and reaching it requires $x_0<X^2/q^{k-1}$ by dropping the nonnegative translation. Enumerate the band in increasing order up to this strict limit or the first witness. Limit each row to 100,000 starts. No discards. A row without a witness is a failure only if the necessary interval was exhausted, otherwise open. Counts above the ceiling invalidate the argument and stop the run.

**Predictions.** I predict $q=5$ will attain the ceiling for all $8\le n\le48$ and fail at 7. For the two controls I predict at least one certified failure among the combined 96 rows. Report open cases separately. This is a test of attainment. For $q=3,7$ the lower proof from 00:04 is not assumed.

**Procedure and limits.** One new background run, standard Python 3.12.16. Freeze [windows.py](windows.py) first, then from this directory use `python3.12 -u windows.py > windows.csv`. Streaming rows save each completed case. Progress every 8,192 starts on long rows. Stop after 90 seconds with an overall ceiling of three minutes and 1 GB. Constant number of working integers (at most 200 bits for the arithmetic here). Retain partial rows on interruption. Check 144 rows and the terminal counter. Previous Run 1 is separate.

### Run 2 outcome · 2027-01-01 Pacific

Registered 5c418fd23b4d, [code](windows.py) 8d32a841ae03, [all rows](windows.csv) 2eb71696795a. Terminal count 144, exit zero within one minute, no time or arithmetic stop. Exact checks of $1{,}150$ starts for 5, $1{,}694{,}179$ for 7 and $2{,}094{,}171$ for 3. The columns give the exclusive end of the necessary interval and the best count among inspected starts. Only a witness certifies attainment. A miss certifies nonattainment, without necessarily measuring the unrestricted maximum.

| Multiplier | Attained | Certified miss at $n$ | Open at the search cap | At $n=48$ |
|---|---:|---|---|---|
| 5 | 47 | 7 | none | 21 of 21 at $2^{48}+27$ |
| 7 | 32 | 3 | 34 through 48 | at least 15, at most 18 |
| 3 | 26 | 2, 5 | 29 through 48 | at least 26, at most 31 |

**Predictions.** All passed. With 5 the least witness is $2^n+27$ for every $10\le n\le48$. The match across bands was not preregistered. Controls have certified misses and 35 open rows. No negative claim from an open row. Independent review pending.

## Run 3 · 2027-01-01 Pacific · repair at 137

**Registered before execution.** One bounded exact background run on the shortcut $5x+1$ with $X=2^{137}$. Check all $x_0=X+27+j2^{117}$, integers $j\ge0$ with $5^{59}x_0<X^2$, counting visits at times 0 to 136. I predict 59 for $j=0$ and at least one 60 for $j>0$. A count above 60 rejects the proof. Retain the complete histogram, the control and the least winning index, no discards. This test cannot certify nonattainment outside that class. From this directory use `python3.12 -u repair.py` after freezing [the code](repair.py). Python 3.12.16, 30 seconds and 1 GB. Fewer than 10,000 starts, constant number of working integers below 500 bits apart from the histogram. Progress every 512 starts. Record any stop and final printed numbers here.

### Run 3 outcome · 2027-01-01 Pacific

Complete with exit zero, within 30 seconds. Registration 72faff99c22d and source f83dc0014a38. Both predictions passed. All 4,547 allowed indices, $0\le j\le4546$. Control 59. The least winning index **in this class** is 2232. Exact terminal histogram, unreviewed.

| Visits | 51 | 52 | 53 | 54 | 55 | 56 | 57 | 58 | 59 | 60 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Starts | 1141 | 881 | 842 | 615 | 495 | 299 | 149 | 77 | 45 | 3 |

The witness alone suffices for the lower bound 60 at $n=137$. The upper bound is the wrap argument in the live file, independent of the search class. No extrapolation to later bands.
