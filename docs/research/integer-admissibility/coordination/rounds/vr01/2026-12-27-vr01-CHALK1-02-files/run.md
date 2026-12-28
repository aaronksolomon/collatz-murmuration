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
