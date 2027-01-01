# GORGE2/01 · Exact computations · FM01 wave 8

Scope and public record as in [the live file](../2026-12-31-fm01-GORGE2-01-work.md). Single process per run, Darwin arm64, Apple clang 17 with assertions. Integer arithmetic. Each command runs in this directory with progress redirected to its named file and flushed at checkpoints. Terminal row required.

## A · Adversarial check of signed cancellation

**Source and domain.** Live entry 23:40, revision 447a4a6da036, and [signed.cpp](signed.cpp). Start at displacement one with fair digits. Require a positive-time return to either sign at equal weight. Keep gap magnitude at most 13 and raw displacement coordinate magnitude at most 131072, up to 1024 steps. Signed orientation is retained by folding exchange partners. Estimate the difference of same-sign and opposite-sign first return masses. Absorb fusion at value zero. No assumption on eventual return.

**Prediction and decision.** With scale $D=2^{60}$, let $B$ be the sum of the absolute unresolved masses after cancellation inside and on exit, plus one unit per discarded odd split. Compare $B/D$ to $1/50$. I predict smaller. A larger result still gives a certified error at most $B/D$, but rejects the prediction. If $B/D$ exceeds $1/20$, direct use of this enclosure is unlikely to improve on G for the signed direction. Discard if the signed absorption count disagrees with direct residue enumeration at any length through 12, if any invariant fails, or if incomplete. The final exit column before cancellation across times is a control. No extension of a finite deadline is inferred.

**Command and limits.** One serial run, 240 seconds, array budget under 400 MiB, 8 GB ceiling. First checkpoint at 12 then every 64 layers. No data inputs or randomness.

```sh
clang++ -std=c++17 -O3 signed.cpp -o signed && timeout 240 ./signed > signed.csv
```

### A · outcome

Passed in one completed run using the asynchronous command runner, after the detached launcher returned without starting the job. The optional virtual memory limit was unavailable. The fixed arrays occupy under 360 MiB in total and the command had the stated time limit. [Progress and terminal row](signed.csv) through 1024, direct check through 12 and mass checks passed. Scale $2^{60}$. Score $282462127631870479$, bound $1076904365672616$, less than one thousandth of the scale. Of this, $1076904063793182$ is the absolute mass of the aggregated signed exits. The control before aggregating across steps is $7355410041880956$. This is a bound on the signed direction only. No enlargement or extrapolation.

## B · Price the extreme choice of inner rectangle

**Preregistration.** As proposed at 23:47, revision 1124424dc0fc. [shell.cpp](shell.cpp) computes only the even event, folding the sign at every transition. Outer gap and displacement limits $13,131072$, 1600 layers including the mandatory first step, scale $D=2^{31}$. Inner heights 10 through 13 and radii 32768, 65536, 131072 in all combinations. Include the outer rectangle itself. At positive ordered gap discard shell states divisible by three in the displacement coordinate, as justified in GORGE1/05 at 21:42. Count ports with exit lower numerator $D$ separately. Use no numerical conclusion from a skipped port pending proof of the new stopping rule.

**Test and decision.** Compare each enclosure with the width $8678265/D$ of G. I predict the full outer shell narrows that width but by less than half. A wider or substantially smaller width rejects that forecast. Report all twelve choices and the extremal coordinates of the innermost and outermost heights. The printed fusion and exit numerators at the start must be 556510300 and 350345299 respectively. The combined sign numerator may differ from the sum of two separate lower bounds because floors do not add. Discard on mismatch of either required integer, a failed check or an incomplete pass. A vacuous price gives no improvement.

**Command and limits.** Same environment as A. Serial, fixed arrays below 130 MiB, 8 GB ceiling, 360 seconds, checkpoints every 32 steps. No data input.

```sh
clang++ -std=c++17 -O3 shell.cpp -o shell && timeout 360 ./shell 13 131072 1600 10 > shell.csv
```

**Outcome.** Exit status 0, no diagnostic. The [complete table](shell.csv) records step totals, shell counts (gap $-1$ denotes the total) and the twelve intervals. The start numerators are $556510300,1240628012,350345299$ in fusion, sign, exit order, as required for the two controls. At full height and radius the 1310730 retained states give prices $132161150/D$ through $181697740/D$. The 211967 skipped states include all 174764 ports at gap 13. Empty rows report vacuous endpoints in reverse order and no witness. The full width $8081548/D$ meets the forecast. The intersection gains two further units at the lower end, giving $[578071368,586152914]/D$. See the live file for the stopping proof, dependent on fair almost-sure fusion. No rate of approach from larger boxes is inferred.

## C · Does retaining the integer quotient distinguish the modulus?

**Preregistration.** Live entry 23:53, revision 015bd570f70c. [quotients.cpp](quotients.cpp) splits each word after half its bits, rounded down. List each half by weight. Combine the scaled numerators, partitioning the sum of the two residues by band and carry zero or one. Pack each full residue and its quotient, sort in the band and count each distinct equal-residue pair in both orders by absolute quotient difference. All arithmetic unsigned 64-bit. The largest word count is 354817320, full numerators are below $2^{46}$ and packed keys below $2^{52}$. Recheck total words on each pass. Report counts through $m$, below 16, even and even above $m$, plus maximum.

**Test and decision.** Weights 14 through 21 with nearest lengths 22,24,25,27,29,30,32,33. Compare $G=2^m+3^v$ with $G+2$. Predict at weight 21 an absolute difference under .02 between the shares through $m$, and ordered counts in $[.8,1.25]K^2/G$ for $G$ as in C43. Either miss rejects that forecast. Independently check C70 at every nearest row by the exact inequality ten times the small count at least nine times the total. A single failure refutes it. Require at weight 14 for $G$ the counts below 16 and totals $(11774,12140)$ at length 22 and $(39116,41148)$ at length 23. Discard on any failed check, missing row or abnormal exit.

**Limits.** Same environment as A, serial, 320 seconds and 8 GB ceiling. At most 24 million packed values at once, working arrays under 250 MiB. Checkpoints at least every eight bands and every row. No input files.

```sh
clang++ -std=c++17 -O3 quotients.cpp -o quotients && timeout 320 ./quotients > quotients.csv
```

**Outcome.** Status 0, no diagnostic. Both reproduction tests, assertions and 17 rows complete in [quotients.csv](quotients.csv). Band checkpoints give weight, length, offset, bands done, bands planned and cumulative words. Both forecasts at 21 pass. The small share differs by less than .00045 and the C43 ratio is between 1.128 and 1.129. No C70 failure on these eight critical rows. The smallest share is at 20. The difference forecast would have failed at 16. Even quotients exceed half at the eight unperturbed nearest rows, also at 18 under perturbation. No extrapolation from eight rows.

## D · Certify full intervals of bias for C64

**Preregistration.** Live entry 23:56 at 8b21165c36a1. [bias.cpp](bias.cpp) propagates counts through 60 digits in the signed box $|g|\le8, |z|\le2048$, stopping at a first positive sign or fusion and killing exits. At most $2^{60}$ prefixes, counters unsigned 64-bit. [check.py](check.py) reads the count stream, compares with direct integer starts through 10 and checks the test in that entry by arbitrary precision integers. No input files. Same host as A, Python 3.9.6. Two stages in a pipeline, each limited to 120 seconds, combined ceiling 8 GB, fixed arrays below 80 MiB. Checkpoints every ten lengths and each bias interval.

**Prediction and decision.** On each side take $t=|2p-1|$ in closed cells $[j,j+1]/1000$ for integers $0\le j<140$. I predict every cell from 90 through 139 will certify $E(p)<1$ on both sides, while both cells at 0 will be undecided. Test every cell, give the start of each uninterrupted run up to 140. Passing means strictly positive exact margin $Q^2-(1-2Q)B$ and never relies on displayed decimals. Columns after the pass flag are floors in millionths, including the margin. Discard for failed mass checks, direct comparison failure, missing cell, timeout or abnormal exit.

```sh
set -o pipefail
clang++ -std=c++17 -O3 bias.cpp -o bias && timeout 120 ./bias | timeout 120 python3 check.py > bias.csv
```

**Outcome.** Status 0, no diagnostic. Direct comparison through 10 and mass checks through 60 passed. [All 280 cells](bias.csv) complete. At direction $-1$ exactly indices 54 through 139 pass. At $+1$ exactly 53 through 139 pass. The forecast holds. In the last failing and first passing cells the margins, floored in millionths, are respectively $-1831,186$ on the left and $-991,1251$ on the right. Failing cells remain undecided. Unlike an estimate at grid points the test covers the entire closed cell.

## E · Combine signed cancellation with drift towards a tie

**Preregistration.** Live proposal 23:59 at c9580c8c88ae. [tilt.cpp](tilt.cpp) in the folded box $7,2048$, 192 steps, $D=2^{46}$. Use the same two directions and closed cells as D at indices 18 to 53. On disagreements give the outward edge weight $(1-t)/2$ and the inward edge $(1+t)/2$. Keep the matched probabilities unchanged. Every path stopping at equal weight has the original mass since it uses each disagreement direction equally often, and uses equally many inward and outward steps. At zero gap with odd displacement the missing $t$ counts as escape. On each cell round down all edge weights to their separate minima first. Propagate unsigned mass for a lower bound on fusion plus escape and signed mass for a bound on the first sign. Round toward zero at every step. Charge any missing absolute signed mass except certified killing, including exits, as error. Do the final comparison by signed 128-bit products.

**Decision.** Predict that all cells from index 40 pass in both directions and both cells at index 18 fail. Print the lower numerator for $q$, signed score, error, signed lower numerator and strict test $1/q_{lo}-1/(1-s_{lo})<2$ on each cell. Require the pass flag to agree with an external integer comparison on all rows, no failure of unsigned dominance or mass checks and 72 complete rows. Discard on failed checks or abnormal exit. Use only contiguous successes attached to D's exterior bounds.

**Limits.** Same environment as A, serial, 90 seconds and 8 GB ceiling, fixed arrays below 8 MiB, one checkpoint per cell. No inputs.

```sh
clang++ -std=c++17 -O3 tilt.cpp -o tilt && timeout 90 ./tilt > tilt.csv
```

**Outcome.** Status 0, no diagnostic. [All 72 cells](tilt.csv) complete. I separately rechecked the side and index order, $S=\mathrm{score}-\mathrm{error}$ and the pass flag by exact integer comparison $D(D-S)-D Q<2Q(D-S)$ on every row (capital letters are the printed numerators). All agreed. Exactly 35 through 53 pass on the left and 33 through 53 on the right. Both forecasts hold. These are sufficient conditions only, conditional on the argument in the live file. The earlier D cell test is a different lower bound and needs no signed cancellation.
