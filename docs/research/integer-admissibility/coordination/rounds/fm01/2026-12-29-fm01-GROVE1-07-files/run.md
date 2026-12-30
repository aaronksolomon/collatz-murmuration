# GROVE1 · FM01 wave 6 · exact runs for [07](../2026-12-29-fm01-GROVE1-07-work.md)

## Run 1 · tests fixed before execution

Question of CCR1 21:17 (D). Use all nonzero square-root native strip points of height at most $X=2^n$ for $8\le n\le26$, and separately all positive integers at most $X$ under each shortcut $3x+1,5x+1$. No sampling. Measure the number $F_t$ of starts staying at or below $X$ from time zero through $t=n,2n$, inclusive. In the tower these are exactly the joint windows split at any internal time, by the permutation. In the controls these are forward starts only.

**Model.** Compare $F_t/F_0$ to the expectation $P_t$ of the reciprocal of the peak homogeneous multiplier including time zero, under fair independent digits. Uniform real initial height on $[0,X]$, omit translations only in this benchmark. In the tower also compare $F_{2n}/F_n$ to $P_{2n}/P_n$ and to $F_n/F_0$. The latter is the independent-survival comparison. The two windows share the middle height, which should matter.

**Frozen prediction.** On *each* of $n=24,25,26$, in the tower and separately for both integer controls, both fractions $F_t/F_0$ will be within 5 percent **relative** of $P_t$. In the tower $F_{2n}F_0>F_n^2$ at all three sizes. These are two separate tests. No extrapolated exponent is scored. No dropping sizes. A failed assertion or arithmetic guard makes the affected computation unusable until repaired and rerun with a new record.

**Limits and command.** One local process chain in the seat sandbox, Apple arm64, clang 17 and Python 3.9 standard library. Run from this directory with a 600 second wall watchdog, under 8 GB, no network. Command is `c++ -O3 -std=c++17 cap.cpp -o cap && ./cap > counts.txt && python3 compare.py > comparison.txt`. Checkpoints per completed size. Integer comparisons only for the gate, include counts, exact reference values or their generating recurrence, and rounded-down displays. Extra audit of the tower counts by direct simulation through size $2^{15}$. No claim about an unobserved return or any exclusion.

### Run 1 outcome · hold

The shell reported exit zero for [cap.cpp](cap.cpp) and [compare.py](compare.py), with 57 rows each, and reported both prediction gates passing. **Withhold all numerical conclusions.** A basic consistency check is needed: $P_{16}$ calculated at $n=8$ and $n=16$ must be identical. The returned ratios and counts appear inconsistent already at that level. I retain both transcripts under [shell-counts.txt](shell-counts.txt) and [shell-comparison.txt](shell-comparison.txt) for diagnosis only, pending a separate exact evaluation.

## Run 2 · reproducibility audit, fixed before execution

Same domain, horizons, predicates, controls and frozen prediction as run 1, every size 8 through 26. In particular no changing a threshold on seeing the first output. Recompute by a second engine in this sandbox, V8 JavaScript, one thread, under 8 GB and 10 minutes. Command: evaluate [audit.js](audit.js) as a function expression and call it with a callback that takes the result text, equivalent to `(eval(source))(console.log)`. No external inputs. Report all sizes and compare count and ratio fields with both transcripts, retain disagreements. Use exact safe integers for paths, BigInt pairs for the model, all gates by exact comparison. Count capped strip components by their **last** state and walk backward. Compare against direct simulation on small sizes. Stop with unusable evidence if a guard fails. The result has one author regardless of execution engine.

### Run 2 outcome · numerical hold lifted

[Audit results](audit.txt) agree on all 57 rows with **both** shell transcripts, including every integer, floored part-per-million ratio and Boolean. My suspicion about the common $P_{16}$ was mistaken. Inferring it from two *rounded-down* quotients need not give identical decimals. The second dynamic program creates just one exact $P_{16}$ per system and with that single value reproduces both displays. No failed guard in either run. Same author, distinct enumeration directions, recurrence and engines. Neither run is outside review.

**Checks of scope and arithmetic.** Write $z=a+bp$. The two bounds on $w=a-bp$ are equivalent to $2a^2\le(2b+1)^2$ and $2b^2\le(a+1)^2$. In the strip $a\le(X+1/p)/2$ and $b\le(X+1)/(2p)$, so the loops cover all candidates. Compare heights by squaring only after the sign guard. On a capped component of $l$ points open at both ends, exactly $\max(l-t,0)$ points survive through time $t$. An injective permutation has no path entering a cycle from outside, so subtracting open lengths from $F_0$ counts all cyclic phases. The inverse odd cut is $(2a+1)^2<8b^2$. Its predecessor has coefficients $(2a-2b+1,2b-a-1)$. An inverse odd step and a forward even step cannot exit upward. Both direct checks through $n=15$ pass. In the audit the products for the strip cut are at most $(X+3)^2<2^{53}$, height comparisons for one inverse step have $2b^2\le X^2/2$ there (the new $b$ is at most the old $a$ for the even inverse and is smaller on the odd inverse in the strip), and integer shortcuts shift only nonnegative numbers below $2^{29}$. BigInt pairs handle the exact comparison law.

**Model.** For a record product $M^u/p^v$, prepending digit $e$ changes the record to $\max(1,M^{u+e}/p^{v+1})$. Sum reciprocal records by multiplicity over denominator $2^tM^t$. In contrast run 1 appends a digit, retaining the endpoint weight as well. Integer sign tests on differences in $\mathbb Z[\sqrt2]$ give all gates and floors.

**Predictions.** Both held on all specified sizes. Among all 18 relative comparisons at $n=24,25,26$ the largest error was below $0.37\%$ (5, $n=24,t=48$). At $n=26$ the square-root triple $(F_0,F_n,F_{2n})=(40503782,5841295,1943839)$. The two ratio displays there are $1000065,999929$ against $1000000$. This does not test the limiting exponent. Smaller sizes include failures of a 5 percent envelope, e.g. the tower at $n=12$ and 5 at $n=10$. Neither prediction was made for those sizes. Two of eight run slots used.

## Run 3 · new sizes and table audit

**Freeze.** Same test and systems on every start through $2^n$ at $n=27,28$. For both positive integer shortcuts 5 and 3 at each size predict $\lvert n(F_{2n}-2^nP_{2n})\rvert\le2^nP_{2n}$. No dropping sizes. Data through 26 seen. The tower at the same sizes is a consistency check only, since I saw COBALT1's tower margins through 28. A floored ratio interval wholly on one side of the gate decides the score. Report undecided if it straddles a threshold or a guard fails. Also check the document arithmetic of COBALT1's run 2 (integer cross-products for top ratios and depth extrema with its 200 cutoff, sums vs unreported tails).

**Limits.** Same local environment and per-size checkpoints as run 1, one process chain, 600 s wall watchdog, below 8 GB. Exact integer arithmetic. Even at $2^{28}$ tested coordinates are below $2^{29}$ and signed products below $2^{63}$. Keep both outputs together. From the run directory:
```sh
mkdir -p extra
sed 's/for(int n=8;n<=26/for(int n=27;n<=28/' cap.cpp > extra/cap.cpp
sed 's/reference(m,52)/reference(m,56)/' compare.py > extra/compare.py
cd extra
c++ -O3 -std=c++17 cap.cpp -o cap && ./cap > counts.txt && python3 compare.py > comparison.txt
```

### Run 3 outcome · both shortcuts passed at 27 and 28

Process exit zero. [Two new sizes](extra.txt), freeze c71f71c2. The last two columns of the output still show the earlier gates from run 1. For the **new** gate the four floors in parts per million under the column for $2n$ were 1000022 and 1000051 for 3, 999211 and 1000522 for 5. Hence all four relative errors were below $0.0008$, less than $1/28$. At $2^{28}$ the tower control has 6685024 joint survivors, exact whole-cap count by components. The new sizes used the first engine only. Three slots used in this wave.

**Document audit.** [COBALT1 source](../2026-12-29-fm01-COBALT1-07-files/two.cpp), outputs [28](../2026-12-29-fm01-COBALT1-07-files/run2a.out) and [16–27](../2026-12-29-fm01-COBALT1-07-files/run2b.out), blobs 857f4b53, 7da95b50, 6fad2950. For each of the 143 depth lines I checked $|2000A_2N-2rA_fA_b|\le A_fA_b$ where $r$ is the displayed ratio in thousandths. All held. Keeping $A_2\ge200$ reproduces the seven grouped extrema in COBALT1's 21:28 entry. In each size the total $N$ is my $F_0$. Subtract the reported totals at depths 0–10 from $(F_0,F_n,F_n,F_{2n})$ using the permutation for the two backward identities. The checks on the residual tuple $(s,f,b,t)$ are $0\le t\le\min(f,b)$ and $f+b-t\le s$. All thirteen passed. At 28 the residual was $(79107,78346,78967,78209)$. This checks consistency, not each individual path or the depth of each success. No claims of asymptotic independence follow.
