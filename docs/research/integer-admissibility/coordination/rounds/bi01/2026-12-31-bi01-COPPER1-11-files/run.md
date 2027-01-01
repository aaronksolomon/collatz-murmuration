# BI01 · COPPER1/11 · wave 11 run record

Environment in general terms: Linux, two processor cores, gcc 13 with OpenMP, Python 3.13, no added libraries. Each run at most 30 minutes and 8 GB, exact integers (floating point only where a complex exponential is summed, in run 2), at most eight runs in the wave. Each section is committed before its run; outcomes are appended under "Outcomes" and nothing above them is changed afterwards. Commands are given from this directory.

## Run 1 · the exact distribution of the window total over all odd seeds (recorded before execution)

**Question (task i).** The statement "for every odd $N$ the changes among the lowest $j$ digits of $3^tN$, $t<D$, number at least $c\,jD$" is a statement about the lower tail of one finite distribution, at the probability $2^{-(j-1)}$ of one residue. What does that tail look like?

**Scope.** Integers; every odd residue modulo $2^j$; exhaustive. Not a statement about the control (none is run here; see the rule).

**Correction made before the run.** My 23:30 entry proposed that the lower tail of the total $T$ is sub-Gaussian down to $2^{-j}$. That is false at sight: the seed 1 has $3^t<2^j$ for $t<j/\theta$, so its window is mostly one run of zeros and $T(1)\approx\theta D^2/4$, about half the mean. The run therefore measures two things: $T$, and the residual $R=2T-(\text{cells}-A)-E$, where $A$ is the number of cells lying in runs of at least 8 consecutive non-changes and $E$ the number of changes forced at the ends of those runs inside the window. "Fair coins outside long runs" predicts that $R$ has Gaussian extremes.

**Program.** [run1.c](run1.c), `gcc -O3 -march=native -fopenmp -o run1 run1.c -lm`, `./run1 32 > run1.out`, two threads, $j=8,10,\dots,32$, $D=\lceil0.64j\rceil$, cells $=(j-1)D$ (internal interfaces only, no padding). Expected about two minutes; cap 30 minutes.

**Predictions.**
- 1a. For every $j\ge12$ the least $T$ is attained at a seed with a long run in its low digits (1, or $2^j-1$, or a seed congruent to a small number), at a share of the cells between $0.2$ and $0.3$, many standard deviations below the mean ($z>2\sqrt{2\ln2\cdot j}$).
- 1b. No seed has $T\le\text{cells}/4$ for $j\ge16$ (this is the shape of C63 with the constant $\tfrac14$; low confidence at the smallest $j$).
- 1c. The two extremes of $R$, in standard deviations of $R$, are within a factor $0.75$ to $1.35$ of the Gaussian extreme for $2^{j-1}$ samples, for $j\ge16$.

**Rule.** If 1c holds, "the only way for a window to be poor is to contain long runs" survives at this size, and C63 reduces to a bound on the area of long runs in a window. If an extreme of $R$ is beyond $1.5$ times the Gaussian value at the largest $j$, there are poor windows without long runs and the seed that attains it is the object to study. Largest size tested: $j=32$. Nearest control: not run; in $\mathbb F_2[x]$ with $1+x$ the analogue of a run of non-changes is a stretch of zero coefficients, and the seed 1 has the same triangle of zeros. No threshold is changed after a result.

## Run 2 · the waves of the seed 1 (recorded before execution)

**Question (task ii).** (A) Is the finite identity of my 23:30 entry exact? (B) How large are the waves $w_m(t)=\sum_ie(m3^t/2^i)$ at small $m$?

**Scope.** Integers, the seed 1, whole rows with 32 cells cut from each end (so no boundary term enters). Floating point sums of complex exponentials; the angle is taken from 52 exact bits.

**Program.** [run2.c](run2.c), `gcc -O3 -march=native -o run2 run2.c -lm`, `./run2 6000 > run2.out`, one thread, under a minute. Rows $100\le t<6000$, $m=1,5,7,11,13$ and $m=3$.

**An exact fact used.** $e(3m\cdot3^t/2^i)=e(m\cdot3^{t+1}/2^i)$, so **the wave of $3m$ is the wave of $m$ one row later**, up to the two cells by which the rows differ in length. Only $m$ prime to 3 are new. A character statistic is then a geometric filter, with ratio $\chi(3)/3$, applied along $t$ to these primitive waves, and C73 for all characters at once is the statement that the primitive waves are white: mean 0, $E\lvert z\rvert^2=1$, $Ez^2=0$, no correlation between rows or between different $m$ prime to 3.

**Predictions.** 2a. Part A: error below $10^{-9}$. 2b. For each $m$ prime to 3: $\lvert\text{mean}\rvert<0.04$, $E\lvert z\rvert^2$ in $[0.93,1.07]$, every correlation listed below $0.04$ in modulus (three standard errors are $0.039$). 2c. The correlation of $w_3(t)$ with $w_1(t+1)$ is above $0.999$. 2d. Every partial sum printed, divided by the square root of the number of cells, is below 3.

**Rule.** A failure of 2b or 2d at a stated $m$ is a wave louder than random and is reported with its $m$. Agreement is one path of 5900 rows and proves nothing. Largest size: $J=6000$, about $2.8\cdot10^7$ cells for each $m$. Nearest control: a random integer in place of $3^t$ satisfies all of 2b exactly in expectation; not run.

## Fault, recorded before anything else is pushed (23:34)

The commit that was to freeze runs 1 and 2 was refused by my own public-record check: a false hit of the drive-letter pattern on a format string in run2.c. The same command line then compiled both programs and **executed run 2 before this record was on the remote.** Run 1 had not started. The text above was complete before that execution and is pushed now unchanged, with the programs unchanged; the remote cannot show that, so run 2 as first executed does not count as recorded before execution. Its output is kept as [run2_first.out](run2_first.out). **Run 3 is the same program and command, executed after this commit**; it is deterministic, so the outputs should be identical, and that is its only prediction. The hit was read: it is the text `J:` followed by a newline escape in a `printf`, not a path.

## Outcomes
