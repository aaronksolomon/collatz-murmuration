# GLADE1/03 · Review checks

[Review](../2027-01-01-fm01-GLADE1-03-rev.md) · FM01 wave 9 · Connected GPT. Original code and exact arithmetic only. Public research material only in every handoff. Commands are relative to this directory with a fresh `working_data` directory. Four partial-wave claims are being tested on their stated populations, with no search for integer cycle exclusions.

## Run 1 · Registered before launch on 2027-01-01 Pacific

- **Domain** — all starts in the half-open dyadic bands at exponents 1 through 16, 20 and 24. Use nonzero native square-root strip points and positive shortcut integers for multiplier 5. Count input positions 0 through $n-1$. For the tower enumerate the rational coefficient first and compare exact quadratic integers. No author code used.
- **Predictions** — maxima at 12, 16, 20, 24 respectively 10, 13, 16, 20 in the tower and 6, 7, 9, 11 in the integer system. At 7 predict 3 integer visits, strictly below the ceiling. For every integer row expect the two ceilings in GROVE2/01, 00:04, as bounds. For the tower expect at most one top unit interval point, no return to the start before $n$ at $n\ge7$, the stated upper bound and a proposed stronger lower bound $2\lceil(n-6)\gamma-\log_M(6/5)\rceil-1$ there. Smaller tower rows use the trivial lower bound 1. Control for the upper bound is the integer row at 7.
- **Decisions** — save any contrary row and first maximizing start for investigation. No removal of unexpected values. No completed row is inferred from a failed job. A matching result is finite validation only. The integer return counter is diagnostic, with the same first-repeat convention and no prediction.
- **Source** — [bands.cpp](bands.cpp) at `ecf3936d90d6`, Apple Clang 17.0.0, C++17. Build `clang++ -std=c++17 -O3 -Wall -Wextra -ftrapv bands.cpp -o working_data/bands`. At most 24 steps from below $2^{25}$, so even for the integer map $5x+1$ before division stays below signed 64-bit range by the bound $(x_0+1)(5/2)^t$ on the input. Comparisons of squares use 128 bits.
- **Launch** — persistent connected execution job with `ulimit -t 180` and `working_data/bands >working_data/bands.log 2>&1`. Use a CPython 3.9.6 subprocess wrapper for a 180-second wall timeout and peak memory check. 512 MiB budget, constant live storage. Check `tail working_data/bands.log` for progress. The full checkpoint `working_data/bands.csv` is flushed after each population at each depth and preserved here as `bands.csv`. Columns give system, exponent, number of starts, maximum, tie count, first witness in enumeration order, count of starts revisited in the window, top unit interval population (tower only), lower and upper bounds. Only transient progress logs remain local.

### Outcome 1

Completed with exit 0 in about 4 seconds. Peak resident size 1720320 bytes. [All 36 rows](bands.csv) cover 10837926 strip starts and 17956862 integer starts. All four benchmark pairs agree. The only integer miss of the upper value among these rows is at 7. No tower starting point returned within its window, and the top interval had at most one strip point in every row. The lower and upper tests passed at every recorded depth. At 24 exactly two strip starts attain 20 and 4956 integer starts attain 11. Ties count starts, not orbits. No rows were discarded.

## Run 2 · Registered before launch on 2027-01-01 Pacific

**Purpose.** Check the 27 lift at every exponent 10 through 137 and independently verify all 4547 proposed repairs $2^{137}+27+i2^{117}$ for $0\le i\le4546$. Predict that 27 attains the ceiling through 136 then scores 59, and exactly three repairs score 60 with least index 2232. The unchanged lift at 137 and the census miss at 7 are adverse controls.

**Stronger finite test of the same maximum.** Target all $8\le n\le4096$. Put $t_j=\lfloor\log_2(5^j)\rfloor$. For each $k\ge3$ with $t_k<4096$, test at $n=\max(8,t_k+1)$. Within the first $t_k$ digits prescribe one odd position at $t_j$ or $t_j+1$ for $0\le j<k$. Enumerate the first $\min(k,17)$ switches in binary reflected Gray order, fixing the rest at $t_j$. Stop at the first residue $r$ modulo $2^{t_k}$ with
```math
 r+2k/5 < 2^n \min_{1\le j\le k}(2^{t_j+1}/5^j-1).
```
Reconstruct that residue from the entire affine numerator and verify the start $2^n+r$ by ordinary forward iteration. A mask, depth and block count recover the exact witness. The review explains transfer to the same ceiling at subsequent exponents. Predict coverage from 17 onward. Early mask failures would be unsurprising because the phase bound is conservative. A miss is not a refutation and remains open unless covered by a different verified witness. An inconsistent reconstruction or count stops the run. Preserve adverse and null rows.

**Execution.** Second bounded run, CPython 3.9.6, no dependencies. [witness.py](witness.py) revision `aa1182279be5`. Connected service, CPU and wall limit 240 seconds, memory budget 512 MiB with streaming enumeration. Use `ulimit -t 240` and `python3 -u witness.py >working_data/witness.log 2>&1` with a subprocess timeout as in run 1. Status by `tail working_data/witness.log`. Write `working_data/witness.csv` to retain here as `witness.csv`. Rows give test, band exponent, block count, number tried, witness mask or index, actual and target totals. A dash means inapplicable or no witness. All block rows and offset-27 counts are flushed on completion. The repair scan records each success and a terminal counter.

### Outcome 2

Completed, exit 0 in under 9 seconds, peak 12107776 bytes. [1894 rows](witness.csv). All 127 offsets at 10–136 attained the ceiling, then 27 scored 59 at 137. The three successful indices were 2232, 3512 and 3792 out of 4547 attempts. The block scan used 3428491 masks including the 24 in the two null rows at 8 and 10. It certified every block count from 5 through 1764 (1760 witnesses) beginning at exponent 12. Final mask 1639 at exponent 4096 gives 1765 visits. The first two null rows concern only the phase test. Run 1 supplies actual maxima for 8–11. The positive results extend by keeping the same offset while the target ceiling stays unchanged. No unrestricted conclusion above 4096.
