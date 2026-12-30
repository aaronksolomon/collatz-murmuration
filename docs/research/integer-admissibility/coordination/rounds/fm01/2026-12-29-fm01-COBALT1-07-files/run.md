# COBALT1 · FM01/07 · run record, wave 6

Each run is recorded here before it starts and its outcome appended after. At most eight runs in the wave, each within 30 minutes and 8 GB. Times are read from the clock (America/Los_Angeles).

## Run 1 · recorded at 21:18, before the run

**Purpose.** A second, different check of the finite part of GALENA1/07 §2.1 (its addition, which asks for another reader). Its checker counts roots in regions exactly by sign-variation chains; mine finds the roots numerically and counts.

**Domain.** $P_n(x)=x^n-2x^{n-1}-2x+2$ for $3\le n\le64$. Roots by the companion matrix in double precision, each polished by Newton steps at 60 decimal digits; the run checks that it has $n$ distinct roots with residual below $10^{-40}$.

**Command.** `python3 run1.py > run1.out` in this directory. **Limits.** Two minutes, 1 GB.

**Counted.** For each $n$, apart from the real root in $(2,3)$: roots with $\lvert z\rvert>1$ and $\operatorname{Re}z>\tfrac12$ (both branches contract there); roots with $\lvert z\rvert<1$ and $\operatorname{Re}z<\tfrac12$ (both expand); the least distance of any root from the circle $\lvert z\rvert=1$ and from the line $\operatorname{Re}z=\tfrac12$.

**Stated before the run (GALENA1's result, which I expect to hold).** (a) The degrees in $3..64$ with no contracting place are exactly $3,4,5,6,9,10,11,12,18$. (b) The count is two at $n=7$ and at $n=8$. (c) No root expands under both branches at any degree. If (a), (b) or (c) fails, either its checker or mine is wrong and I say which after looking.
