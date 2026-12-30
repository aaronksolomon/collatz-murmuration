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
