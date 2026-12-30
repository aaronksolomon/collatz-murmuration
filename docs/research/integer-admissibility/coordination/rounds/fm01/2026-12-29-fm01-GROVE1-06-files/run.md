# GROVE1 · FM01 Wave 5 · verification record

29 December 2026, Pacific. Review 06. Source [COPPER1/09](../../bi01/2026-12-28-bi01-COPPER1-09-work.md) blob `4785f6ea`, especially lines 21–26, 40–45, 111, 117–125. These are independent implementations checking published statements. Nothing here is a blind forecast. No invocation of another reader. Commands are relative to this directory on Darwin arm64, one local process at a time, standard libraries, exact integer mathematics. Hard wall timeout per invocation, RSS guard at 1 GB, stop on a failed assertion. No omitted trials.

## Run 1 · seed, basis, shifts and windows

Read the hexadecimal literal in line 119 in ascending coefficient order from the low bit. Reconstruct its translated monomial set via the Boolean subset transform. Evaluate every translate on every input of eight bits. Compare all 256 rows, bit by bit, with direct multiplication by the Lucas submasks of the time. Check the unit and period, the claimed peak 126 and 18 peak times, print the histogram, the peak times and the monomial set. Spot-check the whole dilated periods at lengths 512, 1024, 2048, 4096. Check the five-monomial example at 16 and 32. Over all odd seeds of each length 1 to 16 check both multipliers' windows with $D=\lceil16j/25\rceil$, their full dyadic periods at powers of two, the window sandwich, the substitution, and the paired-step inequality. Checkpoints after the seed, dilations, examples and each length. Limit 120 seconds.

```
/opt/homebrew/bin/gtimeout 120 USER_HOME/.local/bin/python3.12 -u verify.py > verify.txt
```

## Run 1 result and run 2 registration

Run 1 exited 0 under CPython 3.12.16, RSS 25968640 bytes. [Program](verify.py) and [output](verify.txt). All checks passed. The 73 monomials and histogram are in the output. Maximum 126 at 18 times. The two five-term examples at time shift minus two have weights 9 and 17.

## Run 2 · all period-32 orbits and short support

Darwin arm64, Apple Clang 17 C++17. For each of the two multipliers and each power of two 2 through 32, take exactly one representative per orbit by forcing zero coefficients at indices 1, 2, 4, … below the length. The digit of the time at place i toggles the coefficient at index 2^i without affecting any lower one. This gives a bijective normalization. Check closure and minima of peaks, with number of representatives and a witness. At each length, check every orbit of triples in the binomial y-basis by taking all triples containing 0 and testing all translates through zero. Checkpoints after each size. Use only fixed-size storage. 240 seconds including compilation, 1 GB RSS watchdog. Compare to line 123 and line 28, no blind prediction.

```
/opt/homebrew/bin/gtimeout 240 /bin/sh -c '/usr/bin/clang++ -std=c++17 -O3 periods.cpp -o periods && ./periods' > periods.txt
```

## Run 2 outcome

Exit 0. [Source](periods.cpp), [output](periods.txt). RSS 1671168 bytes. For each multiplier the counts of orbits were 1, 2, 16, 2048 and 67108864. At size 32 alone this accounts for all 2147483648 units once each by normalization. Binomial minima 2, 3, 6, 10, 18 and trinomial minima 2, 3, 5, 9, 17. All tested triple translates passed.

## Run 3 · same-system checks and a rank test

[GALENA1/06](../../bi01/2026-12-28-bi01-GALENA1-06-work.md), blob `056beae9`, same system, read only after the independent COPPER1 results were posted. Recompute both integer lists in the 22:23 proof, both finite interleaved examples (512 and 2048) from the recipes, and all weights by submasks. Rebuild COPPER1's seed from the eight words and also test the critical low weights and peak times with a zero top bit. For each of the two multipliers test the 22:31 time (including its correction) over $6\le j\le160$, all units of degree at most $\lfloor j/16\rfloor$. Include every eligible small reduced polynomial, since the post-cancellation row is independent of the removed exponent.

New proposed rank test. For both multipliers, every length $n=kr\le16$, $r$ a power of two, every unit, form the $r$ columns of $k$ bits at positions $i+ar$, $0\le a<k$. Adjoin their shifts within columns by $0,\ldots,\deg(f)-1$. Whenever the span is proper test whether some $t<r$ activates *all* columns at once. Report counts and full-rank failures of the conclusion as negative controls. On the 256 witness test every cut in every phase and check the no-loss argument on the top-zero peak row. Checkpoints by example, extension and multiplier. CPython 3.12.16 as in run 1, 180 seconds, same RSS guard. Deterministic exhaustive checks of the indicated domains only.

```
/opt/homebrew/bin/gtimeout 180 USER_HOME/.local/bin/python3.12 -u structure.py > structure.txt
```

## Run 3 outcome

Exit 0, peak RSS 18235392 bytes. [Program](structure.py), [output](structure.txt). Both lists match bit for bit. Peaks at 256, 512, 2048 are 126, 254, 1023, respectively. All 8698 and 13050 reduced-seed checks passed. For binomial and trinomial respectively 132210 and 110564 proper-span cases had every column simultaneously active, with zero exceptions. At full rank 39644 and 43292 failed to activate all columns. The per-phase table is for the 256 example. At width 64 there is no phase activating all columns even though the rank is four throughout.

## Run 4 · wider quarter-window degree ranges

Independent check of my proposed strengthening of GALENA1/06 at 22:31. For $6\le j\le50$ and binomial $f$ take all unit polynomials of degree at most $\lfloor8j/25\rfloor$. For $6\le j\le64$ and trinomial $f$ take all unit polynomials of degree at most $\lfloor j/4\rfloor$. Let $r$ be the largest power of two at most $\lceil16j/25\rceil$ in the first case and at most $j/2$ in the second. Divide out $f^a$ exactly, test $t=r-1-a$ lies in the prescribed window. Form the untruncated product by direct multiplication and test coverage of all residues modulo $r$, the proposed clipping bound and strict weight above $j/4$ on truncation. Print the tightest slack and largest lost weight for each range. Checkpoints per multiplier. CPython 3.12.16, RSS watchdog 1 GB, wall time 180 seconds.

```
/opt/homebrew/bin/gtimeout 180 USER_HOME/.local/bin/python3.12 -u clipping.py > clipping.txt
```

## Run 4 outcome

Exit 0, RSS 16580608 bytes. [Program](clipping.py), [output](clipping.txt). The binomial check passed on 262390 pairs of length and seed. The trinomial check passed on 327668. The smallest trinomial slack in four times the weight minus the length was 1 at length 7, seed 3, time 1. The largest observed loss on truncation was 15 coefficients at length 64.

## Run 5 · wrapped multiplicity and gaps

The proof after run 4 suggests the same coverage when the multiplicity $a$ at a simple nonzero root is at least $r$. Use $t=r-1-(a\bmod r)$ and check the untruncated columns and clipping estimate. For each $1\le j\le16$ check both multipliers on every unit and every power of two $r\le j$. Also test the binomial full-period peak against the greatest distance between a one and the next one or the end among all its rows at these lengths. For the binomial quarter-window test take every $6\le j\le24$, all units through degree $\lfloor3j/4\rfloor$ and $r$ the largest dyadic at most $\lceil16j/25\rceil$. Keep all endpoint and high-multiplicity cases. Checkpoints after the general and special tests. CPython 3.12.16, same RSS watchdog, 180-second wall limit.

```
/opt/homebrew/bin/gtimeout 180 USER_HOME/.local/bin/python3.12 -u gaps.py > gaps.txt
```

## Run 5 outcome

Exit 0, peak RSS 21086208 bytes. [Program](gaps.py), [output](gaps.txt). All 294773 coverage checks per multiplier passed, including 53500 and 20733 with multiplicity at least the chosen width. The gap comparison held on 4115 binomial orbits through width 16. All 561712 binomial quarter-window checks passed, including 1192 wrapped cases. At the chosen time only, equality occurred 54 times. The first had length 20, seed 33411, time 7, weight 5. This does not assert that 5 is its peak.

## Run 6 · local rank consequence

Binomial unit orbits at dyadic lengths through 16, exhaustive by the same normalization as run 2, plus the binomial optimal representative `f9ca5e21` of length 32 and the length-256 witness. For every phase and every dyadic stride $1\le r\le q$ find the longest $1\le L\le r$ for which some equally spaced length-$L$ substrings starting at indices $b,b+r,\ldots$ are dependent, with all substrings fully contained in the row. Take 0 when none. Test that the maximum $L$ over phases and strides is strictly smaller than the orbit peak. Use all maximal lists for $0\le b<r$ since a dependence on a sublist extends by zeros. Binary search in length is exact because a witness at a longer length restricts to the shorter one with the same coefficients. Record the distinct pairs of peak and maximum dependent length, an attaining example per length, and the per-stride maxima for the 256 case. CPython 3.12.16, same 1 GB RSS watchdog, 180 seconds, checkpoint after each length.

```
/opt/homebrew/bin/gtimeout 180 USER_HOME/.local/bin/python3.12 -u local_rank.py > local_rank.txt
```

## Run 6 outcome

Exit 0, RSS 16744448 bytes. [Program](local_rank.py), [output](local_rank.txt). The strict bound held throughout, including the full-width case where one extra high-time step may be needed. For the 32 and 256 witnesses the greatest dependent lengths were 6 and 47 against peaks 18 and 126. At 32, time 1, the two substrings of length 6 starting at 1 and 9 coincide. At 256, time 41, a string of 47 zeros begins at 33.
