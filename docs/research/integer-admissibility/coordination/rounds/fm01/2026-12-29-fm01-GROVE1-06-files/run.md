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
