# GORGE1/03 · FM01 wave 3 · Exact experiments

Local Apple arm64, Apple clang 17 and Python 3.9.6, no paid or distributed execution. Each run limited to 1800 seconds wall time and 8 GB. All estimates and decisions on integer or rational values. Elapsed seconds report performance only. No recount of the prior necklace or 16377 ladder experiments. T+ and T- use B=tau with M=+mu and -mu. Directory names for replay assume the sibling 02-files directory.

## A · Design below 28 and disk counts · before execution

Command `python3 design.py 14 27 fit && python3 bins.py`. m=14..27, v=floor and ceil of m/2 without duplicates. The even rows are the balanced comparisons, odd rows are bracketing controls. Compute K, sum of c and sum of N(c) for all halves by weight recursion, both signs. Use the exact mean of N(c_U-c_V) over ordered distinct halves to choose the nearest odd rational h for target mean after division equal to 5, with four adjacent odd moduli on each side. Keep the sum event at these same h and its own nearest target. Include nearest odd h to the square root of each power of two from exponent m-8 through m+2. Distinguish arbitrary h from actual factors. In the existing cycles.csv of GORGE1/02, group nonzero cycles by map and least norm at most the six positive powers of ten through a million, periods and increments, preserving censorship. No orbit iteration. Expected under 100 MB. No m>=28 data before the forecast.

**A outcome.** Exit 0. [Design](design.py), [grid](fit_grid.csv), [binning](bins.py), [counts and lengths](bins.csv). Even-row central h at 14 and 26 changed from 109 to 12361 for plus and from 177 to 20019 for minus. At 26 the latter has norm about 5.97 times 2^26. Total certified cycles by the outer cut in pp, pm, mp, mm order are 23, 23, 10, 28. The input was checked byte for byte against the remote table, blob 8edb14a54.

## B · Training panel · before execution

Command `clang++ -std=c++17 -O3 -ftrapv pairs.cpp -o pairs && ./pairs fit && python3 summarize.py fit`. A's grid on 14..27 only. T+ and T-, distinct ordered pairs at one equal-weight cut, including nonsquare repetitions. Count both events and zero residues, report raw counts and normalize with K²/h² for odd scalar h. Check streaming moments against A. Use direct pair tests for a small sample of complete m=14 cells, assert parity and diagonal removal. Nine local h around mean 5 for the difference diagnose modulus sensitivity, with the center and median reported separately, plus one central h for the sum. Mean matching may require extending past the ladder endpoints. The ladder itself uses one nearby odd scalar at each dyadic norm target. All comparisons of ratios use exact fractions. Checkpoint each modulus. 1800 s wall, 8 GB, estimated <1 GB. No held-out data.

**B outcome.** The count completed in 32 s with reported peak RSS 737837056 bytes, four direct checks and 873 data rows. The combined command exited 1 after the count. The summarizer looked up D in the pair file instead of the grid. Swapped the two row bindings. The counts are unchanged.

## C · Reformat B · before execution

Command `python3 summarize.py fit`. B's saved 873 rows only. Check all grid and count labels in order and report central, median and extreme ratios. 1800 s, 8 GB, estimated <100 MB.

**C outcome.** Exit 0. All grid keys agree. Even-row local medians for m=14,16,18,20,22,24,26 are 0.567, 0.678, 0.633, 0.507, 0.576, 0.577, 0.527 for T+ and 0.495, 0.616, 0.536, 0.455, 0.501, 0.535, 0.442 for T-. At m=24 the single central value for T- is 1.204. Its neighboring values make the median 0.535. The nine-modulus median is the primary statistic.

## D · Frozen forecast for 28 · before any design or count at 28 or 30

I predict **no weakening**. From the last four even training rows I expect the median normalized difference in [0.40,0.65] for T+ and [0.33,0.60] for T- at 28, lower than the respective median of the first three balanced rows (0.633177 and 0.536230 rounded), and below the local median for the sum at the same h. I expect the single central difference below 1 for both, with lower confidence. At 30 I predict the same inequalities and use the same ranges.

Decision rule for these scalar panels. Call the depletion persistent if at least three of four new sign-row difference medians are at or below their sign's early reference and all four are below the corresponding sum medians. Call weakening if at least three are above their early references and the gap to 1 shrinks in those cells. Otherwise undecided. If only 28 fits, require both signs in place of three of four. Use unrounded comparisons. This tests a finite trend, without a power fit or a claim for determinant factors.

Command `python3 design.py 28 28 hold && ./pairs hold && python3 summarize.py hold`. Both signs, balanced m=28 v=14, A's grid rule, B's executable and C's reporting. Bound 1800 s, 8 GB, expected under 1.3 GB.

**D outcome.** Exit 0 in 20 s. Peak RSS 964247552 bytes. At m=28 the respective medians 0.595841 and 0.486120 meet both intervals and both inequalities. Single centers 0.632255 and 0.457675. Proceed at 30 under the frozen rule.

## E · Larger balanced row · before execution

Command `python3 design.py 30 30 high && ./pairs high && python3 summarize.py high`. Both signs, m=30 v=15, K=155117520, same grid, executable and checks as D. Three buffers of 8K bytes each, expected under 4 GB. Stream over moduli, no pair storage. 1800 s, 8 GB.

**E outcome.** Exit 0 in 116.74 s. Reported peak RSS 3724181504 bytes. D9 0.475570 and 0.549562, S9 0.838247 and 0.793493. Three of four new D9 values at or below the early reference, all four below S9. Persistence by the frozen rule. One miss in the comparison to the early reference. See [report §2](../2026-12-28-fm01-GORGE1-03-work.md) for links to all of B–E.

## F · Directions · before execution

Command `clang++ -std=c++17 -O3 -ftrapv control.cpp -o control && python3 controls.py ring && ./control ring && python3 controls.py ring report`. Same two signs. Balanced m=14,16,...,28,30. For each of nine directions (u,2) with u=-13,-7,-4,-2,-1,0,2,5,11 choose a primitive odd element near the ray at target squared size L_D/5, using a local box around the componentwise floor. Minimize squared distance to that lattice anchor, then norm error and coordinates. Use the cyclic quotient for each. Also test exact zero sums with an injective signed encoding. Direct small-cell checks. Forecast the median difference below the paired sum at 28 and 30 for both signs. The scalar decision stands either way. 1800 s, 8 GB, estimate under 4 GB.

## G · Integer control and further C43 test · before execution

Command `python3 controls.py integer && ./control integer && python3 controls.py integer report` with F's executable. Integer B=2, M=3, unit translation (negating it preserves both events). v=14..19, m nearest to v log2(3) by exact comparison of powers. Ordered distinct halves. Test G=2^m+3^v and the four offsets ±2, ±4, also the five odd h around the mean-five center using squared Euclidean size. Integer index h. Direct histogram check for v=14 at G. Forecast the C43 difference ratio in [0.8,1.25] at G, and test the proposed extension that the median over G and the four offsets is also in this interval. Test the same prediction as a control around the mean-five center without assuming it there. No primitive necklace counts. 1800 s, 8 GB, estimate below 1.5 GB. Run after F exits.

**F outcome.** Exit 0 in 105 s. Peak RSS 3724279808 bytes, both direct checks passed, no exact zero sums or distinct zero differences. Median D below median S on all 18 sign rows, including the four forecast cells.

**G outcome.** Exit 0 in 19.17 s. Peak RSS 2353496064 bytes, higher than estimated and within the allowance. Histogram check passed. All six D values at G and all six five-offset medians inside [0.8,1.25]. All six D medians around mean five below 0.8. [Grid and summary program](controls.py), [counter](control.cpp). Compiled once. The integer upper endpoint in the grid program was set to v=19 before G. F used only its ring branch.

| Domain | Grid | Ordered counts | Summary |
|---|---|---|---|
|Nonreal|[grid](ring_grid.csv)|[pairs](ring_pairs.csv)|[ratios](ring_summary.csv)|
|Integer|[grid](integer_grid.csv)|[pairs](integer_pairs.csv)|[ratios](integer_summary.csv)|

## H · Final normalization and internal checks · before execution

Command `python3 audit.py`. Saved tables A–G only. Export both ratios and both unconditional means on every scalar tag for m=14..28 and 30. Recompute ratios as exact fractions from raw counts, check the decision rule and interval predictions, verify F's direct zero checks and medians and G's bands. Reconcile the total and period counts with the stored bins. No new walk, necklace, pair generation or prior divisor recount. 1800 s, 8 GB, estimated under 100 MB.

**H outcome.** Exit 0 in 0.14 s. [Checks](audit.py) on all 46 sign-weight cells and [966 normalized entries](ratios.csv), including shared tags. Frozen comparisons pass in three cells and all four lie in range. Counts by cut give 84 total, 49 distinct (map, period) pairs, 27 new 1504-cycles in the final interval. F and G checks passed. All eight wave slots accounted for, including the failed B reporting step repaired in C. No independent recount.
