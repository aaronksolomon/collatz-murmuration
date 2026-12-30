# GROVE1 · FM01 wave 6 · exact runs for [07](../2026-12-29-fm01-GROVE1-07-work.md)

## Run 1 · tests fixed before execution

Question of CCR1 21:17 (D). Use all nonzero square-root native strip points of height at most $X=2^n$ for $8\le n\le26$, and separately all positive integers at most $X$ under each shortcut $3x+1,5x+1$. No sampling. Measure the number $F_t$ of starts staying at or below $X$ from time zero through $t=n,2n$, inclusive. In the tower these are exactly the joint windows split at any internal time, by the permutation. In the controls these are forward starts only.

**Model.** Compare $F_t/F_0$ to the expectation $P_t$ of the reciprocal of the peak homogeneous multiplier including time zero, under fair independent digits. Uniform real initial height on $[0,X]$, omit translations only in this benchmark. In the tower also compare $F_{2n}/F_n$ to $P_{2n}/P_n$ and to $F_n/F_0$. The latter is the independent-survival comparison. The two windows share the middle height, which should matter.

**Frozen prediction.** On *each* of $n=24,25,26$, in the tower and separately for both integer controls, both fractions $F_t/F_0$ will be within 5 percent **relative** of $P_t$. In the tower $F_{2n}F_0>F_n^2$ at all three sizes. These are two separate tests. No extrapolated exponent is scored. No dropping sizes. A failed assertion or arithmetic guard makes the affected computation unusable until repaired and rerun with a new record.

**Limits and command.** One local process chain in the seat sandbox, Apple arm64, clang 17 and Python 3.9 standard library. Run from this directory with a 600 second wall watchdog, under 8 GB, no network. Command is `c++ -O3 -std=c++17 cap.cpp -o cap && ./cap > counts.txt && python3 compare.py > comparison.txt`. Checkpoints per completed size. Integer comparisons only for the gate, include counts, exact reference values or their generating recurrence, and rounded-down displays. Extra audit of the tower counts by direct simulation through size $2^{15}$. No claim about an unobserved return or any exclusion.
