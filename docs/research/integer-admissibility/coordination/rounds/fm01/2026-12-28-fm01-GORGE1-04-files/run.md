# GORGE1/04 · Runs · FM01 wave 4

Apple arm64, clang 17, Python 3.9.6 in the seat sandbox. Each run capped at 1800 seconds and 8 GB, local exact integer arithmetic. No necklace recount or previous divisor ladder. [Live file](../2026-12-28-fm01-GORGE1-04-work.md).

## A · First comparison · before execution

Command `clang++ -std=c++17 -O3 -ftrapv couple.cpp -o couple && ./couple 10 24 fit && python3 report.py fit`. Both multipliers at B=tau, even lengths 10..24, balanced weight. For each signed a of norm 1..16 divisible by conjugate tau and each coupling sign, count equal weights including any diagonal, subtract it separately, and count residual endpoints zero and ±a on distinct halves. Resolve at both actual factors. Direct independent pair check on length 10. Report totals by factor with sums over these a. Checkpoint each row. Estimated <0.3 GB. Explore whether removing coalesced paths explains a shortage. No prediction on this panel. No rows 26 or above.

**A outcome.** Exit 0 in 7.7 s, peak 119177216 bytes. Direct conjugate divisibility checks at 10 pass. No zero endpoint on the sum side. At m=24 with plus, the 22 offsets give 44720 D and 164726 S at G, with 5192706 coalescences. [Counts](fit.csv), [summary](fit_summary.csv). In all summaries Nq=0 means pooled, back means endpoint −a, keep means a. Da and Sa are the eligible counts after removing equal words. Dz, Sz are counts at zero. Dh, Sh are hits at the specified endpoint. *_scaled divides observed hits on the listed quotient set by the full uniform count, without claiming that all possible quotients were included.

## B · Forecast and registration before the held-out rows

Run `./couple 28 28 hold && python3 report.py hold` on both signs and the same 22 signed offsets as A. Use A's unchanged executable and summaries. At the two offsets of norm 2 alone I predict for **each** multiplier (1) more than 65% of weight-matched distinct D pairs have coalesced, (2) at both F and G, the D target rate after removing these is still below the S target rate among survivors. For the pooled 22, predict D/S below 1 for the factor of larger norm in each sign. Compare all counts, no discards. 1800 s, 8 GB, estimated below 1.6 GB. Stop after m=28 for this run.

**B outcome.** Exit 0 in 52 s, peak 1395916800 bytes. [Counts](hold.csv), [summary](hold_summary.csv). Both coalesced shares exceed 65%, four conditional D/S ratios below 1, both pooled ratios for G below 1. [Source](couple.cpp), [summary code](report.py).

## C · Fair M0 first return · before execution

Command `python3 first.py`. Polynomial variable X, B=X and M=1+X+X², start state (0,1). Integer propagation of two branches with swaps as in the live file. For each D=3..8 run 512 letters, stopping a branch on first positive return or when max(h,deg P−h)>D. Output first-hit and first-exit counts, surviving counts, cumulative lower bounds and exit mass at fixed checkpoints, and renewal lower counts for all visits. Check against direct cylinder counts at small lengths. Expect the mass returning before exit by 512 to exceed 0.65 at D=8. No claim on the infinite sum from a cutoff. Checkpoint each D, stop cleanly at 1550 seconds. 1800 s wall, 8 GB, expected under 1 GB.

**C outcome.** Exit 1 in the graph check before propagation. I imposed $P(1)=1$ at *all* states. The forced bit has this form only at an equal-weight cut. The two extra bits in the update give $P(1)+h=1$ in the field. Corrected the assertion.

## D · Corrected C · before execution

Command `python3 first.py`. Same domain, forecast and limits as C. Enforce the invariant $P(1)+h=1$ on every retained state.

**D outcome.** Exit 0 in 8.4 s, peak RSS 36421632 bytes. [Propagation](first.py), [checkpoints](first.csv). At D=8 there are 42772 reachable retained states. First-return mass by step 512 before exit .763389338, above .65. Exit first .236610363. Live .000000300. Rounded separately in parts per billion. The small direct checks through step 8 pass. New counts in the CSV are at the particular step. Cumulative and renewal values use every intervening step. First-return masses by 512 for D=3,4,5,6,7,8 are .696819, .722872, .737651, .749011, .757295, .763389.

## E · Exact later lengths · before execution

Command `clang++ -std=c++17 -O3 -ftrapv join.cpp -o join && ./join`. Same fair M0 start and terminal (0,1). Join unbounded prefix states at depths through 26 to exact predecessors at depth 16. Report every length 23..42 reached and check at 16,18 against L6. Integral counts, no height truncation. If a layer needs more than 80 million records, stop at the last complete layer and keep all earlier results. Estimated <4 GB. 1800 s, 8 GB, internal elapsed check at 1550 s. Frozen predictions for CAIRN-7 from L6: all scaled shares nH/2^n in [0.70,0.95] in the new range, and the final one above 0.85 (a guess from the slow rise at even n through 22). A failure on a finite window does not alone refute an asymptotic limit.

**E outcome.** Exit 0 in 0.97 s. 303725 predecessor states and 101570 prefix states at the last join. Peak RSS 14794752 bytes. Both L6 checks pass. The band forecast holds and the late-rise guess fails. [Join](join.cpp), [exact counts](join.csv).

## F · Longer exact join and first returns · before execution

Command `clang++ -std=c++17 -O3 -ftrapv far.cpp -o far && ./far && python3 renewal.py`. M0, same start and finish, all lengths through 59. Predecessor depth 20, prefix depth through 39. Prune only states of height above 59 minus prefix depth as they cannot reach the target in time. Check agreement with E on 20..42. Exact renewal inversion including the short lengths by forward counts. Thresholds for the extension: predict all scaled values in [0.70,0.95] from 43 to 59, final value below .79, first-return cumulative by 59 below .76. 80 million records per array, 1550 s internal cutoff, 1800 s and 8 GB total limits. Estimated below 4.5 GB. If interrupted preserve complete rows.

**F outcome.** Exit 0 in 10.5 s, peak RSS 1512931328 bytes. [Long join](far.cpp), [state counts and hits](far.csv), [inversion](renewal.py), [first and cumulative returns](renewal.csv). All three forecast checks pass. E and F agree at 16..42, including short counts below 20. The inputs through 59 give 0.745389593 for the final scaled share and 0.743147521 for the cumulative probability. Both are finite-depth measurements. Six slots total, including C's failed invariant check.
