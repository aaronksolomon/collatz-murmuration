# GORGE1/05 · FM01 wave 6 · exact run record

## A · A lower certificate for one integer quotient

- **Domain and predicate.** Positive shortcut $3x+1$, pairs $(x,x+1)$ with equal weights and final displacement $+1$ or $-1$. Count by length $0$ to $125$ and weight with the state recurrence in 05 at 21:30. Retain paths with $|g|\le6$, $|z|\le512$ at every step. Fused states may be dropped. Compare at lengths 124 and 125, weights 78 and 79, both signs. These are bounded lower counts. Emit also small rows through 12 with a direct residue check, and selected intermediate rows.
- **Prediction and decisions before run.** I predict all eight counts exceed $2^{(4/5)n}$. The weaker certificate threshold $2^{(3/5)n}$ in all eight already excludes the uniform full-volume method at large length. Check by fifth powers or integer ceilings as appropriate. A missed threshold is a failure of that test only. Do not extrapolate a limiting rate. Discard the certificate on any invariant or validation failure, timeout or incomplete target rows.
- **Command.** In the matching files directory on Darwin arm64 with system clang++, `clang++ -O3 -std=c++17 blocks.cpp -o blocks && ./blocks > blocks.csv`. One process, fixed arrays below 100 MiB, unsigned 128-bit counts (all prefixes together at most $2^{125}$), 30 minutes wall and 8 GB maximum with earlier stop at 1,650 seconds. Check progress by length, no resume needed. No external computation.

### A · outcome

Discarded. Compiled with Apple clang++ and reached the depth 3 checkpoint (55,427,072 bytes reported peak RSS). The next direct comparison stopped with assertion at line 37, status 134 after 1.354 s. No count from A is used. The failed source is retained as `blocks.cpp`. No completed evidence file for A.

## B · Independent implementation and cross-check

Same domain, predictions, thresholds, box, timeout and ceiling as A. Exact Python integer polynomials with coefficient radix $2^{128}$, support pruned by the height box, compared against direct enumeration through depth 12 for **all** surviving states and weights. A further check prints the same C++ comparisons in case of a mismatch and runs the same source with optimisation disabled. No C++ count used for the certificate. Any Python mismatch, time limit, missing target or coefficient overflow invalidates B. Record any disagreement separately. Command in the same directory on Darwin arm64 (system Python 3, clang++, serial), early wall stop at 1,650 s, model memory under 200 MiB, check every twenty lengths plus targets.

```sh
python3 blocks.py > certificate.csv && clang++ -O0 -std=c++17 diagnose.cpp -o diagnose && ./diagnose > check.csv
```

### B · outcome

Discarded. Python's full state check stopped at depth 1 after 0.053 s, exposing the algebra error in the live entry of 21:30. No diagnostic C++ program ran in B. At $g=0,z=1$, the first-step states are $(1,2)$ and $(-1,1)$, contradicting the minimum-increment formula. Source of the failed Python run retained as `blocks.py`. Diagnostic variant was never run.

## C · Corrected maximum transition

Same predictions, thresholds, environment, resource limits, direct checks, domain and stopping rules as B and A. Change only the coefficient on the affine state to the maximum increment in both programs (05 at 21:32), retaining the minimum increment in the count. Python compares all states at all lengths through 12 and both implementations must agree exactly on all emitted rows, otherwise discard. C++ uses A's assertions again. The two implementations share the recurrence and author. Command

```sh
python3 verified.py > verified.csv && clang++ -O3 -std=c++17 verified.cpp -o verified && ./verified > second.csv && cmp verified.csv second.csv
```

### C · outcome

Successful. [Python](verified.py) and [C++](verified.cpp) gave byte-identical [counts](verified.csv). The Python full-state validation at depths 0–12 passed, including 405 surviving states at depth 12. There were 4,294 states at 125. Reported maximum resident sizes at checkpoints were 96,927,744 and 55,427,072 bytes respectively, combined sequential wall time including compilation 3.285 s. The smallest target count is 4,245,873,857,525,493,999,530,603,004. All eight miss the predicted four-fifths rate but exceed the three-fifths decision threshold. Each exceeds $2^{91}$ by inspection (post hoc). The full-volume method fails as detailed in 05 at 21:33. The failed sources [A](blocks.cpp) and [B](blocks.py) retain the wrong recurrence to document the error only.

## D · CCR2 21:36 · double both cutoffs in bits

- **Registered predicate.** Repeat C with $|g|\le6,|z|\le512$ as control and with $|g|\le12,|z|\le262144$ throughout. Start $(0,1)$, equal weights, endpoints both signs, $n=124,125$ at $w=78,79$ and $n=62,63$ at $w=39,40$. Retain $\max(0,n-47)\le\min(u,v)\le79$ only: the desired final minimum increments by zero or one and no target has $n-w>47$. Numerical basis: four pairwise coprime moduli whose product exceeds $2^{125}$. Reconstruct counts exactly, verify range and match all eight C targets. No inference about the unlimited process from these data alone.
- **Prediction.** I expect less than the proposed 0.05 bits gain at $(125,79)$ but at least 0.02 in reversal log count divided by length. CCR2's model asks about 0.05, with much less than 0.02 evidence against. Report exact comparisons to 0.02 and 0.05 by integer powers for every cell. A cutoff effect can refute the model for the cutoff, never establish an asymptotic rate. Discard on validation failure or incomplete pass.
- **Command on Darwin arm64.** Single process at a time, 8 GB, 30 minutes maximum. Stop early at 720 wall seconds (checked each layer), two arrays of at most $25(524289)\cdot48$ 32-bit words each, state indexes and transitions under 500 MB. Log by pass and length. System clang++ and Python 3.

```sh
clang++ -O3 -std=c++17 wide.cpp -o wide && ./wide > residues.csv && python3 decode.py > wide.csv
```

### D · outcome

Passed. [State transitions](wide.cpp), [decoder](decode.py), [residues](residues.csv), [exact counts](wide.csv). The smaller box had 4,294 states and the larger had 3,048,694. All four residue passes per box completed, total wall time 44.201 seconds including compilation and decoding. Peak reported resident size at checkpoints 1,285,881,856 bytes. Validation against C passed. For $(125,79)$ reversal the gain is between .009 and .010 bits per step. All 16 gains are below .011, so both the registered interval and the proposed .05 prediction failed. No limiting rate inferred. The two lengths in the shorter control give gains below .003. All rate comparisons are integer inequalities.

## E · Re-entry bounds for the hitting probability of negative one

**Domain.** Fair $3x+1$ pairs. Signed gap $g$ and unnormalized oriented $z$ from 21:32. Backward propagation for first equal visit to displacement $-1$, stopping at that target or fusion. At the initial states $(0,\pm1)$ take one step before applying that test. Outer rectangle $|g|\le10, |z|\le32768$. Check depths 100, 400, 1200, with inner rectangles $1\le H\le9$ and $Z=2^i$, $4\le i\le14$, $|g|\le H$, $|z|\le Z$. Entry means there is an affine predecessor outside the inner rectangle. Include extra states if needed. Exclude impossible starts with nonzero gap and $3\mid z$ (the higher-clock path has had an odd step, so has nonzero residue mod 3). Exit-bound justification in 05 at 21:40. Compute lower masses of target, fusion and exit by integer halves rounded down with fixed denominator $2^{60}$. This widens both bounds. Report all rectangles and best lower and upper, allowed to come from different rectangles.

**Prediction.** At 1200, I expect the best upper bound for $E_{+1}N_-$ below 1.4 but above one. I expect a positive uniform lower bound from the bin. A certified upper at most one would settle C58. A certified lower exceeding one refutes it. Use outward rounding, no silent discards of bad ports or unresolved mass. For a possible zero denominator fall back to the trivial interval. Discard on incomplete horizon, negative mass, saturation or conflict with the direct $N=26$ data from CAIRN1 M2 at their printed precision. Mark any conflicting comparison for investigation.

**Command.** Darwin arm64, system clang++, one process, state count below 1.4 million, two probability tables plus edges under 250 MB, limit 8 GB and 30 minutes, stop at 420 s CPU-independent wall clock, check progress each 100 layers.

```sh
clang++ -std=c++17 -O3 reentry.cpp -o reentry && ./reentry > reentry.csv
```

### E · outcome

[Source](reentry.cpp) and [table](reentry.csv). The 26-step compatibility inequalities passed, along with mass, bounds and horizon checks. Total wall 4.076 s, peak reported resident memory 78,872,576 bytes. At depth 1200 the lower and upper bin values rounded outward in billionths are 574307077 and 787274578. The row with $H=8,Z=8192$ suffices by itself. The resulting interval for C58 is $[1.038454172,1.339229845]$. Both predeclared expectations held, and the lower exceeds one. The 400-step lower is already above one. All bounds are candidate evidence. The extremes among inner boxes bound the same exterior probability, so simultaneous use is valid.

## F · A single-payoff check of the candidate counterexample

**Predicate and prediction.** Same integer starts, target and outer box as E. Independent implementation by the same author. Give a path stopped upon leaving the outer rectangle the provisional payoff $11/20$, the target one, fusion and deadline zero. Compute one lower array with scale $20\cdot2^{40}$, rounding down. Check after 1200 layers that every state in the inner rectangle $|g|\le8$, $|z|\le8192$ with $|g|=8$ or $2|z|+3^{|g|}>8192$ has value at least $11/20$. Try including **all** such states, also separately the necessary $g=0$ or $3\nmid z$ subset. No inverse transition or exact-exit ratio used. I predict the boundary test passes at least on that subset and $r+R>1$ under the provisional charge. Both the port test on a superset of reachable entries and the strict sum are required. Failure means this certificate is insufficient. No selection of another threshold. Discard on overflow, incomplete or failed arithmetic checks.

**Command and limits.** Darwin arm64, system clang++, single process, integer half-sums, fixed buffers below 100 MB, 30 minutes and 8 GB maximum, earlier stop at 300 s wall, checkpoints every 300 layers. The online proof can be checked from this source and a proof of almost-sure return to gap zero followed by fusion.

```sh
clang++ -O3 -std=c++17 witness.cpp -o witness && ./witness > witness.txt
```

### F · outcome

Passed. [Source](witness.cpp) and [integer transcript](witness.txt). Total wall 7.253 s including compilation, peak reported resident size 23,707,648 bytes. Monotonicity and range passed. The minimum over **all** shell states and that over the restricted subset both give 12,152,696,847,026 versus the provisional 12,094,627,905,536. The mandatory first step plus 1200 layers gives combined lower numerator larger than the unit by 79,075,263,460. F uses no residue exclusion in the argument in 05 at 21:44. Its relative simplicity makes it preferable for checking the strict inequality. It is a second implementation by this author.

## G · Direct escape and first signed return

**Domain.** Fair signed states as E, from $+1$ taking a mandatory first step. Stop on fusion or either sign at gap zero. Propagate lower masses for fusion, first hit at negative sign, exit, and first hit at positive sign. Price the unresolved exterior using 21:40 on the whole shell of 21:44 ($|g|=H$ or $2|z|+3^{|g|}>Z$ inside the inner rectangle). Outer bounds $(13,131072)$, inner bounds $(10,32768)$, horizon 1600. Round down each probability with denominator $2^{31}$, half sums in wider arithmetic. Report conditional first negative hit $b$ (unconditional mass from the positive start), no later sign $q$ and the raw counts. Use the lower and upper prices for each event against the sum of both competing events. No residue exclusion.

**Prediction and disposition.** Expect $1/4<q<.295$ certified. Compare $b/[q(q+2b)]$ by outward bounds with E. If the intervals do not overlap, suspend the disputed conclusions. Discard G on incomplete layers, invalid mass or zero denominator on a shell state. No target selected after measurement.

**Command and limits.** Darwin arm64, system clang++, serial. Two arrays below 250 MB together, transitions below 100 MB, cap 8 GB. Time limit 30 minutes, stop at 200 s wall, checkpoints every 200 layers.

```sh
clang++ -O3 -std=c++17 escape.cpp -o escape && ./escape > escape.txt
```

### G · outcome

Passed. [Source](escape.cpp) and [integer transcript](escape.txt). Total wall 15.284 seconds, peak reported resident size 284,884,992 bytes. All masses fit, all shell denominator tests passed. In units of $2^{-31}$ the unconditional bounds for $q$ are 577807405 to 586485670, so the predeclared strict interval holds. For $b$ the bounds in those units are 471773243 to 571412683. The implied interval $(1.129,1.235)$ is inside E's. Run G computes $b$ as the unconditional mass of a first return of negative sign. The bin column is the range for starts outside the outer box. No independent check of this narrower interval reported at this entry.
