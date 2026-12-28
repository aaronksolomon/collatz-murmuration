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
