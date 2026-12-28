# CHALK1 run record · VR01 wave 2

Seat CHALK1, resumed 2026-12-27 19:48 Pacific; Claude Opus 5.5 (5.6 for the first call). Sandbox: Linux, 2 cores, 7 GB, Python 3 standard library and gcc; exact integers. Limits: 30 minutes and 8 GB a run, at most twelve runs this wave. No author's program was opened.

## Run 1 · item 13, the rings $R_j$ (CYGNUS1/01 §4.2)

- **Before.** $T_j(A)=A/\alpha$ or $(mA+1)/\alpha$, $m=1+\alpha+\alpha^2$, $\alpha^j=-2$, $j=1..8$; every nonzero digit string of length at most 14 (16,383 starts); a start is periodic if preperiod plus period is at most 3000 steps, escapes if its digit length passes 240 within 3000 steps, otherwise undecided. Controls as in the table: the model over $\mathbb F_2$ with the same rule, and the Collatz shortcut on $1..16383$. Also the run-5b exponents, max and mean over the $j$ embeddings of $\tfrac12\log\lvert m(\alpha_\sigma)\rvert-\log\lvert\alpha_\sigma\rvert$. Predicate: the table of §4.2 and its sentences.
- Command: `timeout 1800 python3 rings.py rings > out/run1.txt`
- **After.** 10 s. [Output](out/run1.txt). Every predicate held.

## Run 2 · item 13, the layer-carry maps (CYGNUS1/01 §4.3)

- **Before.** On $(\mathbb Z/4)[x]$, $c=A(0)$: $A\mapsto(mA-c)/x$ for $c\in S$, $(A-c)/x$ otherwise, $m=1+x+x^2$; $S=\{1,3\},\{1,2\},\{0,1\},\{0,2\}$ and, as a control, the conjugates $\{2,3\},\{0,3\}$. Every nonzero start of degree at most 7 (65,535); 4000 steps; escape above degree 64; fates as in run 1. Cycles reached cumulatively by degree of start, $\{0\}$ counted as a cycle. Predicate: the table of §4.3.
- Command: `timeout 1800 python3 rings.py layer > out/run2.txt`
- **After.** 4 s. [Output](out/run2.txt). Every predicate held; each conjugate gives its partner's counts.

## Run 3 · item 14 (a), every cycle of $T_+$ of least norm at most $10^5$

- **Before.** Program check already done (not counted as a run, under 1 minute): every start of norm at most 3200 with a cap of 200000 steps gives the steward's digest exactly: 7606 starts, 2 open, seven cycles of lengths 3, 52, 226, 426, 452, 1304, 4512 and least norms 1, 25, 301, 1537, 441, 737, 19891, each beyond the first half odd; 4, 4, 7, 7 cycles reached from norms 50, 200, 800, 3200. Odd step checked against ring arithmetic on 20000 random points. This run: every $z\ne0$ with $N(z)\le10^5$ (237,494 starts), cap $5\cdot10^6$ steps past the last point of norm at most $2^{24}$; merging through those points. Complete for least norm $\le10^5$ and length $\le5\cdot10^6$ (argument in `crit.py`). Predicate: COBALT1/02 §3.2's $T_+$ rows of least norm at most $10^5$ (the seven and $29-144\tau$); the starts of norm $\le20000$ reaching each.
- Command: `timeout 1800 python3 crit.py census 1 100000 5000000 > out/run3.txt`
- **After.** 50 s. [Output](out/run3.txt). Exactly eight cycles of least norm $\le10^5$, as COBALT1/02; its twelve $T_+$ rows reproduced; four new cycles of larger least norm; 9 walks open, none from norm $\le20000$.

## Run 4 · item 14, the same for $T_-$ (comparison with COBALT1/02 §3.2, addendum of 12-26)

- **Before.** As run 3 with $\varepsilon=-1$. Predicate: COBALT1/02's $T_-$ rows of least norm at most $10^5$, including the cycle of length 1,307,244 at $247$.
- Command: `timeout 1800 python3 crit.py census -1 100000 5000000 > out/run4.txt`
- **After.** 59 s. [Output](out/run4.txt). Eleven cycles of least norm $\le10^5$; COBALT1/02's twelve $T_-$ rows reproduced; six new of larger least norm (seven in the first version of this line; corrected 20:09), one of length 2,760,754; 11 walks open, 96 starts of norm $\le20000$ in them.

## Run 5 · item 14 (b), GCR3/01 §4's survival replay at the cut $2^{16}$

- **Before.** For each sign: sources are the odd $x$ with $N(x)\le2^{16}$ and $N(T x)>2^{16}$; $y_0=Tx$; a source survives to $n$ if $y_1,\dots,y_n$ all have norm above $2^{16}$, and the other reading (exit counted as step one) is $S(n-1)$. Ratios $S(n)/(\text{exits}\cdot F_n)$, $F_n=2^{-n}\binom n{\lfloor n/2\rfloor}$, at $n=2^4..2^{17}$. At $n=2^{17}$: distinct endpoints; groups, joining sources with the same endpoint and a source whose segment $y_1..y_n$ visits another's endpoint; survivors whose window contains a repeated state, hence a whole cycle above the cut, by cycle. Predicate: 38,915 exits each; $(7634,7697)$ at 16 and $(5423,5424)$ at 32, or $(7635,7699)$ and $(5424,5425)$; ranges 0.928150–1.107700 and 0.932063–1.609081; 95 and 138 endpoints; 47 and 36 groups; 25 ($11,7,3,4$ at $-151-262\tau$, $-395+192\tau$, $-7-286\tau$, $133+224\tau$) and 6 (at $379-188\tau$).
- Command: `timeout 1800 python3 crit.py survive 1 > out/run5_plus.txt; timeout 1800 python3 crit.py survive -1 > out/run5_minus.txt`
- **After.** About a minute a sign. [$T_+$](out/run5_plus.txt), [$T_-$](out/run5_minus.txt). A dispatch error in `crit.py` (any mode other than `census` and `depth` fell through to `survive`) had already executed this run's computation at the head of run 7, before this record's command. The dispatch was fixed and this command run as written; its output is identical to the copy at the head of run 7. Every printed number agrees except the survivors on cycles above the cut: 28 and 7, against 25 and 6 (work file §2.3).

## Run 6 · item 14, steps to the cycle for the starts of norm at most 20000 (after runs 3 and 4)

- **Before.** Chosen after seeing runs 3–4: they leave no $T_+$ start of norm $\le20000$ open, against COBALT1/02's 2,697 after $5\cdot10^6$ steps (5,072 for $T_-$, mine 96). My stopping rule (the cap counted from the last point of norm $\le2^{24}$) lets a walk run longer than $5\cdot10^6$ steps. This run gives, for each start of norm $\le20000$, the exact number of steps to its first cycle point. It uses the same census with distances carried through the merging; the entry is found as the least $i$ with $s_i=s_{i+\lambda}$. Predicate: how many starts need more than $10^6$ and more than $5\cdot10^6$ steps, entry plus one period, by cycle.
- Command: `timeout 1800 python3 crit.py depth 1 100000 5000000 > out/run6_plus.txt; timeout 1800 python3 crit.py depth -1 100000 5000000 > out/run6_minus.txt`
- **After.** 50 s and 62 s. [$T_+$](out/run6_plus.txt), [$T_-$](out/run6_minus.txt). $T_+$: every start of norm $\le20000$ is on its cycle within 2,265,722 steps; 26 need more than $10^6$, none more than $5\cdot10^6$. $T_-$: 3,534 need $10^6$ to $5\cdot10^6$, 666 more than $5\cdot10^6$ (at most 5,128,490), 96 open.

## Run 7 · item 14, a direct check of the long entries (after run 6)

- **Before.** Chosen after run 6. With no merging and no memo, walk the five starts of norm $\le20000$ with the longest entries by the census, five random others with entry above $10^6$, and 300 random starts of norm $\le20000$, for each sign. Each walk runs until it lands on a point of one of COBALT1/02's twelve cycles of that sign, at most $6\cdot10^6$ steps. Predicate: the direct entry steps equal the census's; the random starts land within $6\cdot10^6$.
- Command: `timeout 1800 python3 crit.py direct 1 > out/run7_plus.txt; timeout 1800 python3 crit.py direct -1 > out/run7_minus.txt`
- **After.** 81 s and 220 s. [$T_+$](out/run7_plus.txt), [$T_-$](out/run7_minus.txt). Each output begins with run 5's lines (see run 5). Every direct entry equals the census's; all 600 random starts land on a listed cycle within $6\cdot10^6$ steps.
