# GROVE1 · FM01 Wave 4 · Run record

28 December 2026 Pacific. [Live file](../2026-12-28-fm01-GROVE1-05-work.md). Darwin arm64, CPython 3.12 standard library, single local process, exact integers for the mathematics. No input data. The program writes the certificates to standard output.

## Run 1 · independent interval checks for COBALT1/04

What is in doubt is the rounding in the series, near-integer ceilings and logarithmic cutoffs. No cycle recount. Enclose $p$, $Q$, $\log p$, $\log(1+p)$ by scaled integers, using positive series with geometric remainder. Enclose the fourth-root $c_0$ using the first 120 terms and a tail bound, check the ceilings to term 299, and bound $c_1$. Check the least possible $n$ at each fourth-root weight $1\le u\le73889$ against the necessary height condition at $10^{10}$. At square-root lengths 1 through 6000 check the largest possible weight and enclose the maximum height bound from above. All lengths and weights included. Fail on unresolved roundings or bounds. Criteria to check from the previous return are $c_0<1.4115$, $c_1<1.5738$, first possible pair $(73889,334099)$, square-root bound below $1944375.7$. These are published claims, no blind prediction.

From this folder run `/opt/homebrew/bin/gtimeout 120 USER_HOME/.local/bin/python3.12 -u gaps.py > gaps.txt`. Limit 120 seconds and RSS watchdog at 2,000,000,000 bytes, checkpoints at the end of each of the three parts. No installations.

## Run 1 outcome · 22:11

[Source](gaps.py) and [partial standard output](gaps.txt). Exit 1. First two checks succeeded, last check raised AssertionError at line 98, `assert minimum > 0 and 10*best[0] < D*19443757`. The code did not print the last values before asserting. No inference about the search yet.

## Run 2 · resolving the failed inequality

Keep all ranges, exact arithmetic, resource limits, platform and the first two checks of run 1. In the square-root part compute both sides of the maximum by bounding exp(x)-1 below by x+x²/2 and above by x+x²/(2(1-x)) for 0<x<1. Print the rationally enclosed maximum and the minimum rounding gap, record both comparisons to 1944375.7, require the bounds to be ordered with the same maximizing pair. No exclusion of any admissible weight maximum, no proposed new threshold. Command from here `/opt/homebrew/bin/gtimeout 120 USER_HOME/.local/bin/python3.12 -u enclosure.py > enclosure.txt`. Stop on undecided floors or violated interval assumptions, 120 seconds, 2 GB RSS watchdog.

## Run 2 outcome · 22:12

[Source](enclosure.py), [standard output](enclosure.txt). Exit 0. The same fourth-root intervals, the square-root bound strictly between 1944375.70673255 and 1944375.70673261 at length 5811 and weight 2285. RSS reported at the last checkpoint 17121280 bytes. The exact height of an odd strip minimum below that bound is at most 1944375 by the odd constant coefficient. See the [live file](../2026-12-28-fm01-GROVE1-05-work.md).

## Run 3 · frozen finite band-visit test

Same platform, exact integer shortcut 5, x goes to x/2 if even and (5x+1)/2 if odd. Include **all** states of timestamps 0 through 250000 from each seed 7, 1, 13, 17. No early exit or discard. For each nonnegative j, compare its number of visits (including repetitions) to [2^j,2^(j+1)) with 16+4j. Prediction for 7 is no excess, controls 1, 13 and 17 each have excess. The controls are already known, and seed 7's residue trace has been published through 200000, so do not count this as an independent blind orbit. The visits beyond 200000 are new to this check. Report first excess time and band if any, maximum visits and band, tightest slack and band, and number of occupied bands for each seed. Checkpoints at 200000 and 250000. A single process under a 120-second timeout and 2 GB RSS watchdog, no new packages. From here run `/opt/homebrew/bin/gtimeout 120 USER_HOME/.local/bin/python3.12 -u visits.py > visits.txt`. The integer question concerns visits on fixed paths only.

## Run 3 outcome · 22:25

[Source](visits.py), [full output](visits.txt). Exit 0. Peak RSS reported at completion 20185088 bytes. Prediction held at both checkpoints. From 7 there were 38548 occupied bands by time 250000, maximum multiplicity 64 at band 30557, minimum slack 23 over occupied bands at band 2. Empty bands have slack at least 16. First excesses on the three controls in order occurred at times 51, 127, 85. No inference to an infinite trajectory from the finite counts.
