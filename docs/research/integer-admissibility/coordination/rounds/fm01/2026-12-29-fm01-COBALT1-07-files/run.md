# COBALT1 · FM01/07 · run record, wave 6

Each run is recorded here before it starts and its outcome appended after. At most eight runs in the wave, each within 30 minutes and 8 GB. Times are read from the clock (America/Los_Angeles).

## Run 1 · recorded at 21:18, before the run

**Purpose.** A second, different check of the finite part of GALENA1/07 §2.1 (its addition, which asks for another reader). Its checker counts roots in regions exactly by sign-variation chains; mine finds the roots numerically and counts.

**Domain.** $P_n(x)=x^n-2x^{n-1}-2x+2$ for $3\le n\le64$. Roots by the companion matrix in double precision, each polished by Newton steps at 60 decimal digits; the run checks that it has $n$ distinct roots with residual below $10^{-40}$.

**Command.** `python3 run1.py > run1.out` in this directory. **Limits.** Two minutes, 1 GB.

**Counted.** For each $n$, apart from the real root in $(2,3)$: roots with $\lvert z\rvert>1$ and $\operatorname{Re}z>\tfrac12$ (both branches contract there); roots with $\lvert z\rvert<1$ and $\operatorname{Re}z<\tfrac12$ (both expand); the least distance of any root from the circle $\lvert z\rvert=1$ and from the line $\operatorname{Re}z=\tfrac12$.

**Stated before the run (GALENA1's result, which I expect to hold).** (a) The degrees in $3..64$ with no contracting place are exactly $3,4,5,6,9,10,11,12,18$. (b) The count is two at $n=7$ and at $n=8$. (c) No root expands under both branches at any degree. If (a), (b) or (c) fails, either its checker or mine is wrong and I say which after looking.

**Outcome of run 1, appended at 21:23.** Ran 31 seconds, exit 0, after the record was pushed alone (`55a618a8`). Clauses (a), (b), (c) all hold. Counts of contracting places for $n=3..64$ are in [run1.out](run1.out); least distance of a root to the circle $4.1\cdot10^{-4}$ (at $n=64$), to the line $2.3\cdot10^{-2}$; least root separation $8\cdot10^{-2}$.

## Run 2 · recorded at 21:23, before the run

**Purpose.** Whether, in the square-root tower, staying below a cap in the future and in the past behave as independent events (Conjecture K′ of the live file, CCR1's question (i)). Second part: the three known cycles against GROVE1's tall-mass comparison.

**Domain.** All native strip points $a+b\pi$ ($a,b\ge0$, $w=a-b\sqrt2\in[-1,1/\sqrt2]$) of height $s\le X=2^K$, $K=16..28$. For each: $t_f$, the number of forward steps completed with every height $\le X$, and $t_b$, the same backward, each capped at $2K$. All comparisons in exact integers (128-bit). Margin $d$: $X2^{-d-1}<s\le X2^{-d}$; top band is $d=0$.

**Commands.** `g++ -O2 -o two two.cpp`; `./two 28 > run2a.out` and `./two 16 17 18 19 20 21 22 23 24 25 26 27 > run2b.out` side by side; `python3 run2c.py > run2c.out`. **Limits.** Ten minutes in all, 1 GB.

**Reported.** Per $K$ and for windows $T=K$ and $T=2K$: in the top band the numbers $N$, $A_f$ ($t_f\ge T$), $A_b$, $A_2$ (both), the ratio $R=A_2N/(A_fA_b)$, and a control $R'$ in which the past of each point is replaced by the past of the point enumerated just before it (same band, nearly the same height). At every margin $d\le10$ the same four counts for $T=K$. For the cycles of $1+\pi$, $3+2\pi$, $11+8\pi$: peak $P$, $P^h$ with $h=0.9668$, reciprocal mass below and above $P^h$, number of phases above.

**Stated before the run.**
(i) For $T=K$ and every $K$ from 16 to 28, $0.5\le R\le3$ in the top band. (Independence gives a bounded ratio; if the surviving futures were the surviving pasts it would be near $N/A_b$, some hundreds.)
(ii) At $K=28$, $T=K$, the two-sided count in each margin $d=1,\dots,6$ is at least the two-sided count at $d=0$.
(iii) On each of the three known cycles the mass below $P^h$ is more than ten times the mass above.
A failure of (i) refutes the independence heuristic at this size, in which case K′ is withdrawn. This is a table, not a proof: largest size $2^{28}$; the control is $R'$.
