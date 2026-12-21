# COPPER1/03 run record (wave 2)

Bounded exact computation under the BI01 resource rule. Each run is recorded here before it starts; the outcome is appended after it ends. Library: [digitsub.py](digitsub.py).

## Run 1 — prerecorded 2026-12-20, before execution

- **Purpose.** Exploration for Conjecture COPPER-2. (a) Check the two-substitution description of $s_h(x^n)$ against an independent digit-wise computation. (b) Least count of $x^n$ in base $x^3+x+1$ over each range $[2^k,2^{k+1})$ to larger $k$, with the minimising exponents. (c) Search for a finite dominance certificate at several rational rates.
- **Domain.** (a) All 60 monic bases of degree 2 to 5 over $\mathbb F_2$, every $1\le n<2^{11}$. (b) $h=x^3+x+1$, every $n<2^{22}$. (c) $h=x^3+x+1$, rates $7/5$, $3/2$, $151/100$, $38/25$; at most 20,000 nodes each.
- **Command.** `python3 run1.py > run1.out`. Exact integer and rational arithmetic; numpy for (b). One process.
- **Limits.** 30 minutes, 8 GB. Run 1 of at most 8 in wave 2.
- **Predicates fixed in advance.** (a) no disagreement. (b) none; the ratio of the least count to $\lambda^k$, $\lambda^3=\lambda+2$, is reported. (c) a certificate that passes the separate exact verifier proves $s_h(x^n)\ge c\,(p/q)^{\lfloor\log_2n\rfloor}$ for every $n\ge1$; failure to find one within the node limit proves nothing.

**Outcome of run 1** (2026-12-20; about 27 minutes wall, almost all of it in the search at rate 38/25, whose dominance test is quadratic in the number of nodes). Output: [run1.out](run1.out). (a) 122,820 comparisons over the 60 bases, no disagreement: the two-substitution description is correct on this domain. (c) Certificates found and passed by the separate exact verifier at rates 7/5 (369 nodes), 3/2 (2,881 nodes, constant 75776/177147) and 151/100 (5,325 nodes); none within 20,000 nodes at 38/25. (b) For $6\le k\le21$ the least count over $[2^k,2^{k+1})$ is attained only at $n=7\cdot2^{k-2}$ and equals $s_h(x^{2^{k-2}})+2$; the ratio to $\lambda^k$ settles at 0.352.

## Run 2 — prerecorded 2026-12-20, before execution

- **Purpose.** Exploration at the exact rate $\lambda$ ($\lambda^3=\lambda+2$) for $h=x^3+x+1$. Let $u$ be the left eigenvector of $M_0$ for $\lambda$ and $N_b=M_b/\lambda$. Starting from the row $u$, generate rows $uN_w$; a new row is kept as a node unless it dominates, coordinate by coordinate, a convex combination of the nodes already present (linear program). If the process closes, the least second coordinate over the nodes is a candidate for the exact constant in $u\cdot v_n\ge c\,\lambda^{\lfloor\log_2n\rfloor}$.
- **Domain.** Floating point, tolerance $10^{-9}$; at most 400 nodes or depth 40.
- **Command.** `python3 run2.py > run2.out`. numpy and scipy (HiGHS). One process.
- **Limits.** 30 minutes, 8 GB. Run 2 of at most 8.
- **Status of any result.** Floating-point exploration only. A closed node set is a candidate certificate and proves nothing until checked in exact arithmetic in $\mathbb Q(\lambda)$.

**Outcome of run 2** (2026-12-20, 1 s). Output: [run2.out](run2.out). The process closes with 10 nodes at depth at most 5. The least coordinate on the digit $x$ over the nodes equals $\lambda^{-2}$ to machine precision, at the node of the word 11. This is a candidate certificate at the exact rate; run 3 checks it in exact arithmetic.

## Run 3 — prerecorded 2026-12-20, before execution

- **Purpose.** Exact verification, in $\mathbb Q(\lambda)$, of the candidate certificate of run 2. Rebuild the ten rows $uN_w$ exactly for the ten words found. For each row $y$ and each $b\in\{0,1\}$ exhibit rational weights $t_j\ge0$, $\sum t_j=1$, with $yN_b-\sum_jt_jy_j\ge0$ in every coordinate, the signs decided by a rational enclosure of $\lambda$ of width below $2^{-200}$ (and by exact vanishing where a difference is zero).
- **Command.** `python3 run3.py > run3.out`; exact arithmetic in [qlam.py](qlam.py); scipy is used only to propose the weights, which are then rounded to rationals and checked exactly.
- **Limits.** 30 minutes, 8 GB. Run 3 of at most 8.
- **Predicate fixed in advance.** If all twenty inclusions are verified exactly, the statement "$u\cdot v_n\ge\lambda^{\lfloor\log_2n\rfloor-2}$ for every $n\ge1$" is proved, where $v_n$ is the vector of digit counts of $x^n$ in base $x^3+x+1$. Any inclusion that cannot be verified is reported and the statement is not claimed.

**Outcome of run 3** (2026-12-20, 1 s). Output: [run3.out](run3.out). Nine images are nodes; eight inclusions verified exactly with rational weights and positive margins; **three are not verified**: the images of the nodes 11 (under $b=1$), 100 and 1001 (under $b=0$) meet the hull with zero margin, and the proposed weights, 0.432041 and 0.283980, are not rational (they agree with $\lambda^{-2}$ and $\lambda^{-3}$ to six places). As fixed in advance, the statement is not claimed from this run.

## Run 4 — prerecorded 2026-12-20, before execution

- **Purpose.** The same exact verification as run 3, with the weights allowed in $\mathbb Q(\lambda)$: for an inclusion that has zero margin, the two weights are taken as $(\lambda^{-e},\,1-\lambda^{-e})$ for the exponent $e\in\{1,\dots,6\}$ that matches the proposed value to $10^{-5}$, and every coordinate is then checked exactly (a difference counts as zero only if it is the zero element of $\mathbb Q(\lambda)$).
- **Command.** `python3 run4.py > run4.out`. **Limits.** 30 minutes, 8 GB. Run 4 of at most 8.
- **Predicate fixed in advance.** As in run 3: all twenty inclusions verified exactly, or no claim.

**Outcome of run 4** (2026-12-20, 1 s). Output: [run4.out](run4.out). **All twenty inclusions verified exactly.** Nine images are nodes; eight inclusions hold with rational weights and positive margins; the three tight ones hold with weights $(\lambda^{-2},1-\lambda^{-2})$, $(\lambda^{-3},1-\lambda^{-3})$, $(\lambda^{-3},1-\lambda^{-3})$, with exact equality in the coordinates listed in the output and positive margin in the others. The least coordinate on the digit $x$ over the ten nodes is exactly $\lambda^{-2}$. By the predicate fixed before run 3, the statement $u\cdot v_n\ge\lambda^{\lfloor\log_2n\rfloor-2}$ for every $n\ge1$ is proved, subject to review of the argument and of this code.

## Run 5 — prerecorded 2026-12-20, before execution

- **Purpose.** Classify the 50 bases of degree 2 to 5 over $\mathbb F_2$ that are not clocks, multiplier $x$. For each: (a) the least count over $[2^k,2^{k+1})$ for $k\le16$ from the two matrices, with the minimising exponent at $k=16$; (b) a search for a dominance certificate at rate 6/5, then 11/10 if that fails, at most 3,000 nodes each, every certificate found being checked by the separate exact verifier of [digitsub.py](digitsub.py).
- **Command.** `python3 run5.py > run5.out`. Exact integers and rationals; numpy floats are used only to pre-select candidate nodes, and every dominance is confirmed in exact integers. One process.
- **Limits.** 30 minutes, 8 GB; the program stops starting new bases after 25 minutes and says which were not reached. Run 5 of at most 8.
- **Predicates fixed in advance.** A verified certificate at rate $p/q$ proves $s_h(x^n)\ge c\,(p/q)^{\lfloor\log_2n\rfloor}$ for every $n$. No certificate within the limit proves nothing; such bases are listed as undecided by this run.

**Outcome of run 5** (2026-12-20, 2.5 min; **stopped by an error after 16 of 50 bases**: a count vector too large for a float in my own pre-selection step). Output: [run5.out](run5.out), partial. Certificates at rate 6/5 were found and verified for $x^3+x$ (12 nodes), $x^3+x+1$ (32 nodes) and $x^4+x^3+x$ (99 nodes). For several bases whose least count plainly grows geometrically ($x^3+x^2$, $x^3+x^2+1$, $x^3+x^2+x$, $x^4+x^3+1$) the single-node dominance search found nothing within 3,000 nodes: that test is too strict when some digit counts stay bounded while others grow. Nothing is concluded from the bases not reached. Run 6 replaces the test.

## Run 6 — prerecorded 2026-12-20, before execution

- **Purpose.** The classification of run 5 with a stronger certificate: a finite set of normalised count vectors such that the image of each under $M_b/\rho$ dominates a **convex combination** of the set (linear program proposes rational weights; every inclusion is then checked in exact rational arithmetic). For bases with no certificate, a search for a slow family $n_j=(m\text{ followed by }w^j)$ in binary, $m<32$, $|w|\le3$, with exactly polynomial growth: the test is that $(E^p-1)^d$ annihilates the counts on $N$ consecutive terms, $N$ the number of digits, which by the Cayley–Hamilton recurrence proves it for all later terms.
- **Domain.** The 50 non-clock bases of degree 2 to 5, multiplier $x$; rate $\rho=6/5$, then $11/10$; at most 400 nodes and depth 300. Least counts for $k\le16$ and the minimiser at $k=16$ are printed again for all 50.
- **Command.** `python3 run6.py > run6.out`. One process. **Limits.** 30 minutes, 8 GB; no new base is started after 24 minutes. Run 6 of at most 8.
- **Predicates fixed in advance.** A certificate all of whose inclusions pass the exact check proves $s_h(x^n)\ge c\,\rho^{\lfloor\log_2n\rfloor}$ for every $n$, with $c$ the least total over the nodes. An exactly polynomial family proves that the least count over $[2^k,2^{k+1})$ is $O(k^{d-1})$. A base with neither is undecided by this run.

**Outcome of run 6** (2026-12-20, 4.2 min). Output: [run6.out](run6.out). Of the 50 non-clock bases: **24 have a certificate at rate 6/5, every inclusion verified in exact rational arithmetic** (6 to 87 nodes); **10 have an exactly polynomial family** (eight of degree 1 along $n=2^j$; $x^4+x^3$ of degree 2 along $n=2^j$; $x^4+x^3+x^2+x$ of degree 1 along $n=1(01)^j$ in binary); **16 are undecided by this run**, although their least counts for $k\le16$ grow geometrically. Cause found afterwards for $x^3+x^2+1$: under $\sigma_0$ one digit descended from the initial $x$ circulates $x\to x^2\to x^2+x+1\to x$ without multiplying, so its normalised count decays for ever and no later vector can dominate an earlier node in that coordinate. The certificate needs nodes that are allowed to forget such a digit.

## Run 7 — prerecorded 2026-12-20, before execution

- **Purpose.** The 16 bases left undecided by run 6 (this record first said 15, a miscount of mine corrected before publication; the program's list always had 16), with one change to the search: when a new node is needed, coordinates of the image below one twentieth of its largest coordinate are set to zero before it is stored (a node smaller than the image is still a valid node, because every reachable vector that dominated the image dominates it). If that fails, one fifth. The exact verifier is changed to match: a stored node must be dominated by the image, not equal to it.
- **Domain, command, limits.** The 16 bases; rates 6/5 then 11/10; at most 400 nodes, depth 300. `python3 run7.py > run7.out`. 30 minutes, 8 GB. Run 7 of at most 8.
- **Predicate fixed in advance.** As in run 6: an exactly verified certificate proves the power bound; otherwise undecided.

**Outcome of run 7** (2026-12-20, 20 s). Output: [run7.out](run7.out). **All 16 bases have a certificate at rate 6/5 with threshold 1/20, every inclusion verified in exact rational arithmetic** (30 to 279 nodes). With run 6 this gives a verified certificate for each of the 40 bases outside the clock and slow classes.

## Run 8 — prerecorded 2026-12-20, before execution

- **Purpose.** The base $x^4+x^3$. (a) Least count over $[2^k,2^{k+1})$ for $k\le20$ against $\lfloor k^2/4\rfloor+1$, with the minimising exponents. (b) The count at $n=2^k$ against a closed form to be read from the data. (c) For $x^4+x^3+x^2+x$: the count at $n=(4^{j+1}-1)/3$ against $j+1$, $j\le40$, and the digits against the formula $x+(x+1)\sum_{i=1}^{j}h^{(4^i-1)/3}$ for $j\le6$.
- **Command.** `python3 run8.py > run8.out`. Exact integers; numpy for (a). **Limits.** 30 minutes, 8 GB. Run 8 of at most 8: the last of this wave.
- **Predicates fixed in advance.** (a) agreement with $\lfloor k^2/4\rfloor+1$ for every $k\le20$, or the first $k$ where it fails. (c) no disagreement.

**Outcome of run 8** (2026-12-20, 1 s). Output: [run8.out](run8.out). (a) For $x^4+x^3$ the least count over $[2^k,2^{k+1})$ equals $\lfloor k^2/4\rfloor+1$ for every $k\le20$; for $k\ge5$ it is attained exactly at $n=2^k+2$ and $2^k+3$. (b) The count at $n=2^k$ is $\lfloor(k+2)^2/4\rfloor-4$ for $4\le k\le20$. (c) For $x^4+x^3+x^2+x$ the count at $n=(4^{j+1}-1)/3$ is $j+1$ for $j\le40$ and the digit formula holds for $j\le6$.

Eight of eight runs used in wave 2. Run 1 took about 27 minutes; every other run under 5 minutes. All code and outputs are candidate evidence: [digitsub.py](digitsub.py), [qlam.py](qlam.py), [run1.py](run1.py) to [run8.py](run8.py) with their outputs. Run 5 ended in an error and its output is partial; it is kept as it stands.
