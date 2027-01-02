# GROVE2 · FM01/02 · independent digit-window checks

[Review](../2027-01-01-fm01-GROVE2-02-rev.md) · [Wave 9](../fm01-role-status.md) · [Public record](../../../../../../workflow/public-record.md). Source main `55c1004730ea`, 2027-01-01 Pacific. Only original evidence, repository-relative paths and public attribution. All runs in this record are bounded, local, exact and separate from the authors' implementations. No installation or external job. This file is the run manifest. Evidence is provisional pending review.

## Run 1 · preregistration · extremes and carry checks

**Population.** For every $8\le j\le46$ in increasing order, $J=\lceil16j/25\rceil$, $n=j-1$, maximize and minimize $T$ over all odd $N\bmod2^j$. Count the $n$ internal changes of the low $j$ bits on rows $3^tN$, $0\le t<J$. Report **all** tying seeds in decimal. Test attainment by either sign of 1 for the minimum, and for $j\ge15$ by at least one of $7N=\pm1,\pm3\bmod2^j$ for the maximum. Also record failures of the narrower $\pm1/7$ description. Prior figures are known. No authors' extremum code used.

**Independent method.** Generate binary columns through all rows simultaneously. Branch on the next seed bit. Bound the range of the unfinished sum by dynamic programming on possible next column counts, using only a necessary alternation condition. Prune a subtree only when neither extreme can even tie. Negation handles the second odd class, including the odd-$J$ correction. Initial feasible scores come from 1 and the seed with ones every third bit starting at bit zero. They must be recovered. Require exact accounting of all leaves, including the sizes of excluded subtrees. A direct unpruned scan of every odd input through $j=20$ must match all scores at the extrema and the full sets of ties. Recompute every reported witness by direct row multiplication. Separately check the two-row, aggregate, and sevenfold inequalities exhaustively for $4\le j\le12$, $1\le J\le20$, all odd residues. Keep endpoint and sign conventions fixed.

**Predictions and stops.** I expect C74 and the attainment clause of C75 to survive. Extra ties are recorded separately. A smaller or greater score is adverse and is kept. A failed control, coverage or witness check stops the run. No discards. Only completed widths count. If time expires, the rest are open.

**Execution.** Apple Clang 17, C++20, single worker. From this directory compile [columns.cpp](columns.cpp) with `clang++ -std=c++20 -O3 -Wall -Wextra columns.cpp -o columns`. Run `timeout 580 ./columns 8 46 540 > columns.csv 2> progress.log` in a connected background job with 600 seconds total allowed, 1 GB maximum by construction. Work arrays have fixed small dimensions. A cap of 8,192 representatives per tie list stops any overflow. Flush completed rows and checkpoint visited nodes, best scores and witnesses at intervals of at most $2^{21}$ visited nodes. No raw logs posted. An interrupted width is never counted as exhaustive. Check the last completed width and exit status. Freeze code separately before starting.

### Run 1 outcome · complete

Registered d4cc7f1e543a, frozen source 1c4d31f8a491, [all 39 rows](columns.csv) 91f413c50fe0. Exit zero, terminal width 46, under one minute. The 81,760 carry-window checks passed, as did complete direct comparisons for 8 through 20, including all ties. No counterexample to C74 or to the attainment clause of C75. The narrow seventh fails at 26 in the C75 range. At 46, visited 27,877,369 nodes, directly scored 4 representative leaves and eliminated 17,592,186,044,412 representatives by strict bounds. The two signs account for 35,184,372,088,832 seeds. Scores 365 and 787. No omitted widths.

Columns `min,max` are actual extrema, `argmin,argmax` list every witness as a space-separated string of decimal integers. Flags `unit,sevenths,one_or_three_sevenths` record attainment by the specified classes (1 means yes), not uniqueness. Node and leaf counts are before sign expansion. Parse integers exactly.

## Run 2 · preregistration · larger widths

Same population, tests, program and criteria, widths 47 through 60 inclusive. Use `timeout 750 ./columns 47 60 710 > larger.csv 2> larger.log` with the same compiler, source and connected background execution as Run 1. The cap is 780 seconds and 1 GB, no concurrent search. Preserve complete rows and progress if interrupted. In particular scrutinize the transition to more than 32 rows and compare the search-only observations at 48 with the exact extrema. I expect both attainment claims to persist. A counterexample is retained even if a later width times out. The independent direct comparison of all inputs remains confined to widths up to 20 in Run 1.

### Run 2 outcome · complete

Registration 1331fa28ac06, unchanged code 1c4d31f8a491, [14 integer rows](larger.csv) 2704e41fa3b6. Exit zero within two minutes, terminal width 60. The 81,760 carry-window checks and all witness and coverage checks passed. Both attainment predictions held throughout. The extrema at 48 are 387 and 848, matching the earlier search. At 60 the search visited 3,821,312,887 nodes, scored 6 leaves, excluded 288,230,376,151,711,738 representatives and accounted for both signs, giving $2^{59}$ odd seeds.

## Run 3 · preregistration · finish the 64-bit range

Same extremum questions, intervals for pruning, controls and adverse routing as Run 1. New widths 61 through 64 inclusive. Expect both claims to hold and the extrema at 64 to match the authors' search. Keep any mismatch. First rebuild from the frozen source with `patch -s -o wide.cpp columns.cpp < wide.diff` and `clang++ -std=c++20 -O3 -Wall -Wextra wide.cpp -o wide`. The [patch](wide.diff) uses the largest residue instead of representing $2^{64}$, with unsigned reduction and an extra table row. The reconstructed source was checked byte for byte before execution. No shift by 64. Check all output seeds later with unbounded integers.

Use `timeout 1400 ./wide 61 64 1360 > wide.csv 2> wide.log` in a connected background process. Same compiler and architecture of the search. Cap 1 GB and 1,440 seconds. Retain completed widths and checkpoints even on a time stop. No search beyond this word size. Report an unfinished width as open.

## Run 4 · preregistration · the rational formula and endpoint checks

**Cases and definition.** New seeds $a/b=5/7,-11/31\bmod2^j$. Test $j=64,128,256,512,1024,2048,4096$, with the same $J$ and $n$ as Run 1. Neither numerator was in the authors' displayed Run 4 program. Compare $T$ with the formula as stated, using the row-dependent share of the binary period and the real cutoff $h=\log_2(|3^t a|/b)$ clipped to $[0,n]$. Enclose each logarithm and the total by rational arithmetic. Separate the bias of the first $\lfloor h\rfloor$ interfaces from the error of the rest. Check all cells in the guaranteed periodic range $2^{k+1}>4|3^ta|$ for the interface between bits $k-1,k$. Outside it keep the first disagreement even with both bits above the clipped cutoff, if any.

**Predictions.** I expect zero disagreement in the guaranteed range, a higher share than one half for $5/7$ and absolute discrepancy of at most 3 per row for both seeds, the authors' preregistered tolerance. Also test their observed 1.1 scale without treating it as a universal bound. Keep every miss. Neither a match nor a miss on these seeds establishes any distributional statement.

**Controls.** Directly recompute every reported witness score from Runs 1–3 (completed widths only) with arbitrary-precision integers. Include the six named seeds $\pm1,\pm1/7,\pm3/7$, check the class flags and coverage counts, and track additional ties. Verify the endpoint correction for negation, both boundary conventions for changes, and the strengthened sevenfold bound in the review on all odd inputs through 12 bits at 1 through 20 rows. No assumption of uniqueness. An inconsistent witness, failed exact identity, unsafe interval or incomplete accounting stops the check with its case.

**Execution.** Standard Python 3.12.16, one connected background process, no extra packages. Run `timeout 110 python3.12 -u checks.py > checks.csv 2> checks.log` after Run 3, with a ceiling of two minutes and 1 GB. Use the CSVs in this directory. Emit witness summaries and progress to the log, flush every rational case and keep partial output. A missing width is reported as such. Keep the compact results here and in [checks.csv](checks.csv).

## Run 5 · preregistration · literal scan without the column bounds

**Purpose.** Independently of any pruning or negation, check the ties in Run 1, particularly the extra argmax at 26. On every width 21 through 34 inclusive, in order, count the internal changes on the original row rectangle at *every* odd residue, using the binary comparison to the next higher bit on actual row values. No hint seeds and no excluded subtrees. The direct checks in Run 1 already cover 8 through 20. Keep both extremes and every tying seed. Require exact agreement of these six fields with the first six columns of Run 1. A failed match places the affected computational conclusion on hold. A timeout leaves only completed widths for this second comparison.

**Limits.** One worker, 1 GB and 660 seconds at most. Same compiler as Run 1. From this directory use `clang++ -std=c++20 -O3 -Wall -Wextra plain.cpp -o plain` and `timeout 630 ./plain > plain.csv 2> plain.log` in a connected background process after Runs 3 and 4. [Code](plain.cpp) will be frozen before starting. Save progress including the current ties every $2^{23}$ starts and flush each complete width. Stop on a tie count over 8,192. Compare the CSV fields as exact integers and ordered lists. Duplicate fields need no second public copy.

## Run 6 · preregistration · a short independent certificate

Run 3 has completed width 63 with a potential counterexample to C75. This is a post-discovery verification of fixed witnesses using no search or column recurrence. The identity $189\cdot2684050063634987669=55\cdot2^{63}+1$ suggests a shift of three rows.

**Predicate.** For $j=63,64$ compute every internal change count on all $J=41$ rows of each seed $\pm3^s/7\bmod2^j$ for $s=-3,0,1$. Recover each seed by ordinary modular arithmetic. Check the shift identity and re-evaluate the four C75 totals. Expect the positive $s=-3$ lift at 63 to reach 1,475 and beat all four. At 64 compare the same phase choices with the reported score 1,501. Keep both outcomes. A mismatch suspends the affected claim. The 64 check does not decide the maximum by itself.

**Method.** Literal bit comparisons by integer division of each unreduced product. No machine-word truncation, no input files. Use `timeout 20 python3.12 -u certificate.py > certificate.csv` with Python 3.12.16 in a connected background process. Limit 30 seconds, 1 GB, flush each trace. Freeze [certificate.py](certificate.py) before execution. This short check of an already reported row may finish while the final width of Run 3 is still in progress. Runs 4 and 5 remain sequenced as above.

### Run 6 outcome · C75 fails at both widths

Registration 2a6a61791ffc, source d12fce7377cb, [12 row traces](certificate.csv) cfb29b5fb283. Exit zero in under a second. Each trace has 41 weights. All four overlap checks passed. No cell at a pad was counted. These are exact, independently checkable comparisons even without a global enumeration.

| Width | $1/189$ | $-1/189$ | $1/7$ | $-1/7$ | $3/7$ | $-3/7$ |
|---|---:|---:|---:|---:|---:|---:|
| 63 | 1475 | 1474 | 1473 | 1474 | 1461 | 1460 |
| 64 | 1502 | 1501 | 1500 | 1501 | 1488 | 1487 |

The width-63 prediction passed. The same lift also beats the reported search value 1,501 at 64. In both cases the best of the four named classes loses by one. Run 2's successful comparison at 48 is unchanged. These checks address attainment, not the limiting share.

## Run 7 · preregistration · adversarial check prompted by the counterexample

Post-discovery follow-up to Run 6, with no further exhaustive claim outside the machine-word range. On each $65\le j\le2048$, $J=\lceil16j/25\rceil$, compute the two signed extremes among all **overlapping shifts** of each of the two proposed orbits: $\pm3^s/b\bmod2^j$, $b=1,7$, $1-J\le s\le J-1$. Compare the joint low score to the signed seed 1. Compare the joint high score both to C75 and to adding the successful phase $s=-3$ for denominator 7. At each width use the entire indicated family. Also report the smallest gaps to a competing phase. A match is limited to this family. Every improvement refutes the corresponding pointwise rule. A failure of the seed-1 claim or a first improvement over the three named high phases is rechecked by direct counts. No seed or width selected retrospectively.

**Predictions.** I expect no improvement over the signed minimum at 1 and at least one further failure of the high rule even with the extra phase. No assumption about how often either event occurs. The bottom two change columns alternate. For the direct sign check use the actual low pair. The search drops only the first interface, then adds its exact signed minimum or maximum. Record first witnesses and counts for both sides, preserving all rows. A control mismatch invalidates this test.

**Execution.** Python 3.12.16 standard library. Freeze [overlap.py](overlap.py), then `timeout 150 python3.12 -u overlap.py > overlap.csv 2> overlap.log` in a connected background process after Run 5. One worker, 180 seconds and 1 GB. Flush per width. Stop on any failed check and keep partial evidence. Publish a compact tally and generative parameters, with all adverse cases indexed by width. No global inference of success from agreement in this subfamily.

### Run 3 outcome · complete through the last width

Registered 05ef6ce24a81, patch f3fd80d2cc88, [complete rows](wide.csv) 0d3fd6a78626. Exit zero, about eleven minutes. All 81,760 small checks, coverage counts and direct witness comparisons passed. Width 64 visited 29,774,570,357 nodes and scored 8 leaves. Strict bounds accounted for 4,611,686,018,427,387,896 further representatives. Together with the opposite signs that covers $2^{63}$ odd residues. The same accounting is in each CSV row.

C74 survived. The high prediction **failed** at 63 and 64. The earlier search at 64 achieved the correct minimum of 669 but its best high score of 1,501 was short by one. At 63 and 64 the only maximizing seed is $1/189$ at the respective precision. Run 6 supplies an independent short check of the strict comparisons. Uniqueness uses the exhaustive program.

### Run 4 outcome · complete

Registered 982c00a51159, code 3524241a7ea5, [14 interval rows](checks.csv) 87dae63dcff1. Exit zero within one minute. All **182** listed extremal witnesses matched direct arbitrary-precision scores across widths 8–64. The special-class checks and all 81,760 stronger endpoint comparisons passed. In the C75 domain, additional maximizers outside its four classes occurred at 16, 17, 22 and 26 while a named maximizer was present. At 63 and 64 no named maximizer remained.

For the two rational sequences, all 14,075,946 comparisons in the certified periodic range matched. Both total-error tests passed, and the share for $5/7$ exceeded one half at every tested size. The worst absolute deviation per row was between 0.774 and 0.775, at $5/7$ and $j=2048$. There were disagreements above the real cutoff but outside the certified range at every width. The two prediction numerators in the CSV have the common denominator in that row. The lower excess is twice the difference from half on $k\le\lfloor h\rfloor$. The mismatch count tests $k-1>h$ against the purely periodic pattern, using the clipped height. The first pair gives zero-based time and interface $k$ between bits $k-1,k$.

### Run 5 outcome · complete

Registered 209f9b4a7cc5, [source](plain.cpp) ecd85d1d3570. Exit zero within the time limit. All 17,178,820,608 odd inputs over widths 21–34 were scored without pruning. The six output fields (including the complete ordered seed lists) agreed byte for byte with the corresponding columns of [Run 1](columns.csv) at all 14 widths. This includes both maximizers at 26. Together with Run 1's literal checks, the unpruned comparison covers 8–34.

### Run 7 outcome · complete

Registered da7105868170, [source](overlap.py) 20c14a0fdb3b. Exit zero in under a minute. All direct controls passed. Both predictions held. The 1,984 widths account for 10,731,696 signed phase evaluations by the parameters above. The least score at a competing phase exceeded the better signed unit score at **every** width. The smallest gap was 15 at $j=68$, from 774 to 789 at $b=1,s=-2$. At the two endpoints the comparisons were 699 versus 721 and 681850 versus 682504, also with $b=1,s=-2$.

For the maximum, adding $s=-3$ to $s=0,1$ at $b=7$ left the benchmark unchanged throughout this range. The table gives **all** ties or improvements by an outside phase, keeping one best challenger per affected width. The challenger denotes the better sign of $3^s/b\bmod 2^j$. In a tie between challengers the script takes the largest $(b,s)$ in lexicographic order.

| $j$ | $J$ | Benchmark | Challenger | $b$ | $s$ | Gain |
|---:|---:|---:|---:|---:|---:|---:|
| 65 | 42 | 1557 | 1558 | 7 | -6 | 1 |
| 66 | 43 | 1619 | 1620 | 7 | -5 | 1 |
| 67 | 43 | 1648 | 1649 | 7 | -5 | 1 |
| 68 | 44 | 1710 | 1710 | 7 | -6 | 0 |
| 69 | 45 | 1762 | 1773 | 7 | -7 | 11 |
| 70 | 45 | 1792 | 1801 | 7 | -7 | 9 |
| 71 | 46 | 1858 | 1863 | 7 | -8 | 5 |
| 72 | 47 | 1921 | 1924 | 7 | -9 | 3 |
| 73 | 47 | 1952 | 1955 | 7 | -9 | 3 |
| 74 | 48 | 2012 | 2024 | 7 | -10 | 12 |
| 75 | 48 | 2044 | 2053 | 7 | -10 | 9 |
| 76 | 49 | 2115 | 2119 | 7 | -11 | 4 |

So 11 strict failures for **both** high rules and one tie with an outside phase. The smallest positive margin in favor of the benchmark was one at 77 and 79. At 2048 it was 1,561,774 against 1,561,405. For full rows regenerate with the registered command. These are comparisons inside the specified family only, sufficient to certify a failure but insufficient to identify the absolute maximum or minimum.

## Run 8 · preregistration · endpoint checks for the reviewer's deductions

**Last bounded check.** Over all odd residues at $8\le j\le16$ compare internal changes at $x,3x,9x$ by bit strings. Test that the two-row sum is at most $n+\lfloor n/3\rfloor$, is attained at $x=1/9$, and has double changes only from interface 3 on and at spacing at least three. After omitting interface 1, predict that the minima over blocks of lengths 1, 2 and 3 are respectively 0, 1 and 3 at the seed 1. For each $8\le j\le1024$, $J=\lceil16j/25\rceil$, check the signed-window comparisons at shifts $-2,-1,1,2,3$ against 0 and the exact decomposition of $S_J$ into bottom pads, internal total and omitted high interfaces for seed 1. Test the two-row bound on the omitted interfaces for every row, including the final edge. Predict no violation. Stop and report any failure. This checks the new local deductions, without using C65, C72 or C74 as hypotheses.

**Execution.** Python 3.12.16 standard library. Freeze [endpoints.py](endpoints.py), then `timeout 60 python3.12 -u endpoints.py > endpoints.log 2>&1` in this directory. One connected process, 90 seconds and 1 GB. Progress after every small width and every 128 large widths. Record counts and any failing case here. No raw log needed on success.

### Run 8 outcome · complete

Registered d90dbb0add0b, [source](endpoints.py) 83cbf1ae906e. Exit zero in under five seconds. All 65,408 odd residues across widths 8–16 passed the spacing and sharp two-row tests. Each width gave the predicted three retained minima 0, 1 and 3. All 5,085 signed minimum comparisons across 1,017 widths passed. The pad decomposition and all 336,343 omitted-block edge checks passed. This completes the eight runs. Large-width conditional statements in the review depend on their stated hypotheses.
