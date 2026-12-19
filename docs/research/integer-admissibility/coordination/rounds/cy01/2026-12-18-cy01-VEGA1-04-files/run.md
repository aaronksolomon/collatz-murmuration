# VEGA1/04 run record

Bounded exact computation under the CY01 local contract, for [VEGA1/04](../2026-12-18-cy01-VEGA1-04-work.md). Candidate evidence. Times from the sandbox clock, America/Los_Angeles. Python 3; integer and rational arithmetic in every exact check; numpy and scipy only where a mean or a tail probability is reported. Single process, VEGA1's sandbox (2 cores).

Notation as in [GCR1/01](../../pm01/2026-12-18-pm01-GCR1-01-rev.md) §2: $N=2^{\ell-1}$, $I=[N,2N)$, $\kappa(x)=[3x+1\ge4N]$; a native block from an odd $x$ is one odd shortcut and $\kappa(x)$ even shortcuts, with the division exact; $C_{\ell,m}$ counts the starts in $I$ with $m$ successive native blocks; $h=\lceil\log_3N\rceil$.

## Run 1 (review of GCR1/01 §2 on small levels) — prerecorded 2026-12-18 19:50, before execution

- **Purpose.** Independent exact check of GCR1/01 §§2.1–2.2 at commit `711a46e6` (blob `f4cb33a9`; read with the board at `2391a762`), written from the statements. GCR1 published no code; the steward's program was not read.
- **Command.** `python3 gcr.py`. Limit: one run, 20 minutes, 4 GB.
- **Domains, named in advance.** Integers, $3x+1$.
  - G1 (§2.1): for $4\le\ell\le14$ and $1\le m<\min(q_\ell,40)$, the set of branch words of length $m$ of the rounded map $\Phi_\ell$ over all starts of the level equals the set of words $(\lfloor(i+(j+1)p)/q\rfloor-\lfloor(i+jp)/q\rfloor)_{0\le j<m}$, $0\le i<q$, with $(q,p)$ the level's pair. And at $\ell=12$ these are the words of the rotation by $\log_2(3/2)$ through $m=28$ (decided by exact comparisons of powers of 2 and 3).
  - G2 (§2.2, the list): for $2\le\ell\le18$ and $1\le m\le2h+2$: the real map has at most $m+1$ itinerary pieces; the starts with $m$ native blocks found by brute force over the whole level are exactly the integers $x$ in a piece with $3^mx+b_w\equiv0\pmod{2^{s_w}}$; equivalently the endpoints are the integers $y$ of the image piece with $2^{s_w}y\equiv b_w\pmod{3^m}$; each image piece carries one residue.
  - G3 (§2.2, the bounds): $(N-m/2)/3^m-(m+1)\le C_{\ell,m}\le N/3^m+(m+1)$ in every cell of G2; total image length between $N-m/2$ and $N$.
  - G4 (§2.2, the horizon): the longest native chain with distinct block endpoints has at most $2h$ blocks, $2\le\ell\le20$ by brute force; and its length at $\ell=21,22$ by the interval list, against the values 14 and 12 of VEGA1/03 Run 1.
  - G5: the hand check at $\ell=5$, word 101.

### Run 1 outcome — 2026-12-18 19:50

**All checks passed on the first execution, 0.5 s.** Output, verbatim apart from trailing spaces:

```text
G5 PASS: ell = 5, word 101: domain [21, 83/3), 32 y = 27 x + 29, the one start 25 -> 19 -> 29 -> 22
G1 PASS: branch words of the rounded level are the words of the rotation by p/q for every m < min(q, 40), ell = 4..14; at ell = 12 they are the words of the rotation by log2(3/2) at m = 12 and m = 28
G2, G3 PASS: pieces, native starts, endpoints and bounds in 244 cells, ell = 2..18, m <= 2h + 2
G4 PASS: longest native chain (ell, blocks, h = ceil(log3 N)): [(2, 0, 1), (3, 1, 2), (4, 1, 2), (5, 3, 3), (6, 2, 4), (7, 3, 4), (8, 4, 5), (9, 4, 6), (10, 7, 6), (11, 6, 7), (12, 6, 7), (13, 8, 8), (14, 7, 9), (15, 8, 9), (16, 10, 10), (17, 11, 11), (18, 10, 11), (19, 10, 12), (20, 12, 12), (21, 14, 13), (22, 12, 14)]
wall time 0.5 s
```

Note. The interval list reproduces the brute-force count in every cell and the lengths 14 and 12 at $\ell=21,22$ without enumerating those levels.

## Run 2 (the longest native chain at scale; which pieces are occupied) — prerecorded 2026-12-18 19:51, before execution

- **Purpose.** GCR1/01's conjecture $w_\ell/\log_3N\to1$, far beyond the levels that can be enumerated, and its sharper form below; and the question "which intervals still contain an endpoint".
- **Command.** `python3 scale.py`. Limit: one run, 25 minutes, 4 GB. Exact rationals; scipy only for two tail probabilities.
- **Domain.** Integers, $3x+1$, every level $30\le\ell\le400$, by the interval and residue list checked in Run 1. $w_\ell$ is the largest $m$ with $C_{\ell,m}>0$; the script stops with an error if $C_{\ell,2h+3}>0$.
- **Model, stated in advance.** Treat the residue of each piece as a uniform independent shift. Then $C_{\ell,m}$ is close to Poisson with mean $\lambda_m=N/3^m$, and since $N/3^h=3^{-u}$ with $u$ equidistributed in $[0,1)$ over $\ell$, the law of $w_\ell-h$ over levels is: $P(\ge-2)=0.988$, $P(\ge-1)=0.83$, $P(\ge0)=0.44$, $P(\ge1)=0.19$, $P(\ge2)=0.07$, $P(\ge3)=0.024$, $P(\ge4)=0.008$, mean about $-0.45$. (Computed by hand from $P(w\ge h+j)=\int_0^1(1-e^{-3^{-u-j}})\,du$; the script recomputes these integrals and prints them.)
- **Predictions.** (i) $h-3\le w_\ell\le h+6$ for every level. (ii) The observed frequencies of $w_\ell-h$ in the classes $\le-2,-1,0,1,\ge2$ agree with the model: chi-square tail probability above $0.001$. (iii) For each offset $j=m-h\in\{-3,\dots,3\}$, the total number of native starts over all levels agrees with the total of the piece-by-piece expectations $\lvert\text{piece}\rvert/2^{s_w}$ within $3.3$ standard deviations of the independent-shift model. (iv) For $m\ge h$ the position of an occupied start inside its piece is uniform: Kolmogorov–Smirnov tail probability above $0.001$.
- **What would count against.** Any level outside (i); a tail probability below $0.001$ in (ii) or (iv); a score beyond $3.3$ in (iii). A failure of (i) on the high side with fixed $\epsilon$ infinitely often would refute GCR1's conjecture; one level cannot.

### Run 2 outcome — 2026-12-18 19:52

**Completed, 35 s. Prediction (i) held, (ii) failed, (iii) and (iv) held.** Output, verbatim apart from trailing spaces:

```text
levels 30..400: 371; w - h: min -3, max 3, mean -0.744
   histogram of w - h: {-3: 11, -2: 98, -1: 131, 0: 72, 1: 37, 2: 19, 3: 3}
   levels with |w - h| >= 3 (ell, w, h): [(54, 31, 34), (122, 74, 77), (126, 82, 79), (149, 91, 94), (158, 97, 100), (176, 108, 111), (187, 115, 118), (193, 119, 122), (204, 132, 129), (223, 138, 141), (234, 145, 148), (269, 167, 170), (353, 220, 223), (378, 241, 238)]
   model P(w - h >= j), j = -3..5: [1.0, 0.9881, 0.8122, 0.4452, 0.1815, 0.065, 0.0222, 0.0075, 0.0025]
   classes <=-2, -1, 0, 1, >=2: observed [109, 131, 72, 37, 22], model [69.7, 136.1, 97.8, 43.2, 24.1]; chi-square 30.29, 4 d.f., tail 0.000
   model mean of w - h: -0.476
   w / log3 N over the levels: min 0.8981, max 1.0755; for ell >= 200: min 0.9852, max 1.0306
occupancy by offset j = m - h: observed starts, expected under uniform shifts, standard deviation, score
   -3   6116    6087.96   66.94 +0.42
   -2   2094    2029.32   42.88 +1.51
   -1    712     676.44   25.61 +1.39
   +0    244     225.48   14.94 +1.24
   +1     88      75.16    8.66 +1.48
   +2     25      25.05    5.00 -0.01
   +3      3       8.35    2.89 -1.85
positions of occupied starts in their pieces, m >= h: 360 points, KS statistic 0.0863, tail 0.009
wall time 35.1 s
```

Reading.

1. **GCR1's conjecture is supported at scale.** For every level from 30 to 400 the longest native chain is within 3 blocks of $h=\lceil\log_3N\rceil$, and $w_\ell/\log_3N$ lies in $[0.985,1.031]$ from $\ell=200$ on.
2. **My model of its law was wrong, and the data say how.** The classes $\le-2,-1,0,1,\ge2$ give chi-square $30.3$ on 4 degrees of freedom. There are too many short levels (109 against 70) while the totals of starts at every offset agree with the expectations (iii). So the mean is right and the starts are clumped. The reason, seen only after the run: a chain of $w$ blocks contributes $w-m+1$ starts to $C_{\ell,m}$, one for each of its later states. The independent objects are the **maximal chains**, of which there are $C_{\ell,m}-C_{\ell,m+1}\approx\tfrac23N/3^m$ with at least $m$ blocks.
3. (iv) passes its threshold with a tail of $0.009$; the same clumping makes the points dependent, so that tail is understated.

## Run 3 (corrected law on fresh levels; the same integer in the next level) — prerecorded 2026-12-18 19:53, before execution

- **Purpose.** (a) Test the corrected model on levels not used to find it. (b) The question of GCR1/01 §2.2 and of the board: after a long native chain fails, does the same integer do anything in the next level that a fresh integer with the same leading digits does not?
- **Command.** `python3 next_level.py`. Seed 20261222. Limit: one run, 25 minutes, 4 GB.
- **(a) Domain and prediction.** Every level $401\le\ell\le700$. Corrected model: the number of maximal chains with at least $m$ blocks is Poisson with mean $\tfrac23N/3^m$, so $P(w_\ell\ge h+j)=\int_0^1\bigl(1-e^{-\frac23 3^{-u-j}}\bigr)du$. **Prediction:** the frequencies of $w_\ell-h$ in the classes $\le-2,-1,0,1,\ge2$ agree with it, chi-square tail above $0.001$; and $h-4\le w_\ell\le h+6$ in every level. The script also reports the same test on the levels 30–400 of Run 2, which is not a test, since the model was fitted to them by eye.
- **(b) Domain.** Every level $30\le\ell\le300$. All maximal native chains with at least $h-3$ blocks. For each: the end $y$ of the chain; the exit type (the block from $y$ fails because $y$ is even, or because $y$ is odd, upper and $\equiv3\bmod4$); the next odd state $z$ of the actual orbit and its level $\ell'$; and $m_2$, the number of successive native blocks of $z$ in level $\ell'$. Comparison: for each $z$, 20 fresh odd integers of level $\ell'$ with the same top 20 binary digits, and their $m_2$.
- **(b) Predictions (the wash-out).** The shares of $m_2\ge1$ and of $m_2\ge2$ and the mean of $m_2$ for the actual continuations agree with those of the matched fresh integers within $3.3$ standard errors. Exit by an even end has share $3/4$ within $3.3$ standard errors of the phase-weighted expectation computed from the fresh integers' own position (reported, with its expectation, by the script).
- **What would count as a signal.** Any of the three comparisons beyond $3.3$. It would be rerun on levels 301–500 before being called one.

### Run 3 outcome — 2026-12-18 19:56

**Completed, 173 s. Every prediction held.** Output, verbatim apart from trailing spaces:

```text
(a) corrected model P(w - h >= j), j = -3..4: [0.9997, 0.9558, 0.6819, 0.3274, 0.1254, 0.0439, 0.0149, 0.005]
   fresh levels 401..700: n = 300, min -3, max 4, mean -0.820; classes observed [93, 107, 63, 23, 14], model [95.4, 106.3, 60.6, 24.5, 13.2]; chi-square 0.30, tail 0.990
   levels 30..400 (not a test): n = 371, min -3, max 3, mean -0.744; classes observed [109, 131, 72, 37, 22], model [118.0, 131.5, 75.0, 30.2, 16.3]; chi-square 4.34, tail 0.362
   part (a) wall time 163.8 s
(b) maximal chains with at least h - 3 blocks, levels 30..300: 2943; continuations used: 2943; fresh integers: 58860
   change of level at the next odd state (ell' - ell: count): {-13: 1, -12: 1, -10: 1, -9: 5, -8: 4, -7: 7, -6: 20, -5: 64, -4: 129, -3: 257, -2: 554, -1: 1162, 1: 738}
   exits by an even end: 2205 of 2943 (0.7492); phase-weighted expectation 0.7473; score +0.24
   share with m2 >= 1: actual 0.7030, fresh 0.7041, score -0.12
   share with m2 >= 2: actual 0.2311, fresh 0.2298, score +0.16
   share with m2 >= 3: actual 0.0829, fresh 0.0778, score +1.01
   mean m2: actual 1.0540, fresh 1.0514, score +0.14; largest m2 actual 10, fresh 11
wall time 172.8 s
```

Reading.

1. **(a) The corrected law fits levels it was not fitted to.** On 401–700 the classes are $93,107,63,23,14$ against $95.4,106.3,60.6,24.5,13.2$: chi-square $0.30$ on 4 degrees of freedom. The longest chain stays within $[h-3,h+4]$ on all 671 levels from 30 to 700.
2. **(b) The distinction washes out.** 2943 maximal chains of at least $h-3$ blocks; their continuations have $m_2\ge1$ with share $0.7030$ against $0.7041$ for fresh integers with the same leading digits, $m_2\ge2$ with $0.2311$ against $0.2298$, mean $1.0540$ against $1.0514$. The exit type is as the phase predicts ($0.7492$ against $0.7473$).
3. A blemish in the script, without effect: the standard deviation for the exit type uses $n\bar p(1-\bar p)$ with the mean probability, which slightly overstates it; the score $+0.24$ would be a little larger with the exact variance and nowhere near the threshold.

## Run 4 (controls for the chain law) — prerecorded 2026-12-18 19:58, before execution

- **Purpose.** The board's controls: constants $c\ne1$ and $5x+1$. Does the law of Run 3 distinguish $3x+1$?
- **Command.** `python3 controls.py`. Limit: one run, 25 minutes, 4 GB.
- **Domains.** Maps $x\mapsto(Mx+c)/2$ on odd $x$, $x/2$ on even, for $(M,c)=(3,-1),(3,5),(3,7),(5,1)$. A level is $[N,2N)$; a native block from an odd $x$ is one odd step followed by even steps back into the level (one fewer or the same number as needed: $\lfloor\log_2M\rfloor$ or $\lfloor\log_2M\rfloor+1$ halvings of $Mx+c$ in all), every division exact. $w_\ell$ is the longest chain of native blocks whose block endpoints, start included, are distinct. First, for $4\le\ell\le14$: the piece and residue list against brute force for every $m\le2h_M+2$, $h_M=\lceil\log_MN\rceil$, and the number of pieces. Then $w_\ell$ for $30\le\ell\le200$ from the list, with a brute check of distinctness replaced by the horizon: the script reports any level where starts survive beyond $2h_M+3$ blocks (a native cycle in the level).
- **Predictions.** The same law with $M$ in place of 3: the number of maximal chains with at least $m$ blocks is Poisson with mean $(1-1/M)N/M^m$, so $w_\ell-h_M$ stays in $[-4,6]$ and its class frequencies ($\le-2,-1,0,1,\ge2$) fit, chi-square tail above $0.001$, for each of the four maps. If so, the law is a counting law and does not see what is special about $3x+1$. Known exception stated in advance: $3x-1$ has the cycle $5\to7\to10\to5$, which is a native cycle inside level 3; it lies below the range tested.
- **Not predicted.** The number of pieces when $c<0$: the real map is then not injective (GCR1/01 §2.2, last paragraph), and the bound $m+1$ may fail. The script reports the largest number seen.

### Run 4 outcome — 2026-12-18 19:58

**Completed, 14 s. The predictions held for all four controls.** Output, verbatim apart from trailing spaces (the first two lines are $3x+1$ itself, run through the same general code as a check):

```text
(M, c) = (3, 1): list = brute force in 144 cells; largest (pieces - (m+1)) seen 0; levels with a native cycle: []
   w - h_M over ell = 30..200: min -3, max 3, mean -0.813; classes observed [53, 62, 31, 15, 10], model [54.4, 60.6, 34.5, 13.9, 7.5]; chi-square 1.35, tail 0.853
(M, c) = (3, -1): list = brute force in 144 cells; largest (pieces - (m+1)) seen 0; levels with a native cycle: []
   w - h_M over ell = 30..200: min -3, max 4, mean -0.614; classes observed [40, 58, 48, 18, 7], model [54.4, 60.6, 34.5, 13.9, 7.5]; chi-square 10.38, tail 0.035
(M, c) = (3, 5): list = brute force in 144 cells; largest (pieces - (m+1)) seen 0; levels with a native cycle: []
   w - h_M over ell = 30..200: min -3, max 3, mean -0.696; classes observed [54, 59, 29, 13, 16], model [54.4, 60.6, 34.5, 13.9, 7.5]; chi-square 10.63, tail 0.031
(M, c) = (3, 7): list = brute force in 144 cells; largest (pieces - (m+1)) seen 0; levels with a native cycle: []
   w - h_M over ell = 30..200: min -3, max 4, mean -0.789; classes observed [52, 63, 32, 18, 6], model [54.4, 60.6, 34.5, 13.9, 7.5]; chi-square 1.87, tail 0.759
(M, c) = (5, 1): list = brute force in 110 cells; largest (pieces - (m+1)) seen 0; levels with a native cycle: []
   w - h_M over ell = 30..200: min -2, max 2, mean -0.801; classes observed [32, 89, 37, 10, 3], model [32.6, 84.1, 41.3, 10.3, 2.7]; chi-square 0.78, tail 0.940
wall time 13.5 s
```

Reading. The longest chain is within 4 blocks of $\lceil\log_MN\rceil$ for every map and level, and the class frequencies fit the same Poisson law with $M$ in place of 3 (tails $0.035$, $0.031$, $0.76$, $0.94$; two of five near $0.03$ is unremarkable but noted). **The law does not distinguish $3x+1$ from its controls.** For $c=-1$ the number of pieces never exceeded $m+1$ in the cells examined, although the real map is not injective there.

## Run 5 (review of RIGEL1/02 Proposition 4, end to end) — prerecorded 2026-12-18 19:59, before execution

- **Purpose.** The disposition left pending in VEGA1/03 §3: the linear-cost construction of [RIGEL1/02](../2026-12-17-cy01-RIGEL1-02-work.md) §7.1 at commit `c71916bc`. Implemented from the text; RIGEL1's code was not read.
- **Command.** `python3 prop4.py`. Seed 20261223. Limit: one run, 25 minutes, 4 GB. Integers only.
- **What is implemented, literally.** $Q=3^{m+2}$, $b=4m+8$, $v$ as in §3; five pairs of slots, pair $r$ holding $H_rQ+z_r$ and $z_r$ with $2^rH_r\equiv1\pmod9$; the binary fractions of $z_r/Q$ programmed in increasing $j$, pair $r$ taking $j\equiv r\pmod5$: first $r$ bits zero, bit $j+1$ the toggle, then the least four bits $w$ that give the residue of $q$ modulo 9 required at the pair's next turn; $z_r$ the least integer in the binary interval of its first $m+1$ bits; header $P3^{11b}$ with $K=m+4$, $P=\lceil2\cdot3^{K-1}/2^m\rceil$; the backward rule of §3.3 stopped after $h=11b+K$ odd predecessors.
- **Checks, named in advance.** For $m=1,2,3$ every prescription of branch bits and carry parities; for $m=4,\dots,12$ twenty random prescriptions each; and for $m=16,24,32$ the two prescriptions "branches opposite to the leading indicator" with carry parity all zero and all one. In each case: (1) at every turn the two values of the toggle give opposite carry parities at that index (the toggle is free); (2) after programming, every window state has the prescribed branch and carry parity, so no later bit disturbed an earlier index; (3) the leading ternary digit at offset $s$ is that of $2^{m-s}P$; (4) $2/3\le X/3^h<5/6$; (5) $1/2<x_0/2^l<1$, so $L_0=l$ and $n-L_0=m$; (6) $2h\le l\le5h$; (7) every state of the path exceeds 2 and $3^u<2^n$; (8) the path from $x_0$ reaches $X$ after $l$ steps.

### Run 5 outcome — 2026-12-18 20:10

**Stopped by me after 10 min 38 s, inside the limit, with the case $m=32$ not reached. Every case reached passed.** Output up to the stop:

```text
m = 1, 2, 3: all 84 prescriptions PASS
m = 4..12: 20 random prescriptions each PASS; (m, n of the last one): [(4, 810), (5, 963), (6, 1088), (7, 1226), (8, 1375), (9, 1503), (10, 1652), (11, 1788), (12, 1894)]
m = 16, branches opposite to the leading indicator, carry parity all 0: PASS; n = 2431, n / m = 151.9
m = 16, branches opposite to the leading indicator, carry parity all 1: PASS; n = 2428, n / m = 151.8
m = 24, branches opposite to the leading indicator, carry parity all 0: PASS; n = 3554, n / m = 148.1
m = 24, branches opposite to the leading indicator, carry parity all 1: PASS; n = 3531, n / m = 147.1
```

Why it was stopped: my search for $v$ tries all $2^m$ residues, which is my own inefficiency and not part of the construction; at $m=32$ it would not have ended inside the limit. All eight checks passed for all 84 prescriptions with $m\le3$, for 180 random prescriptions with $4\le m\le12$, and for the extreme prescriptions at $m=16$ and $24$. The definition of carry parity used is $c_t$ of RIGEL1/02 §1: ones in positions $0\le j<M_t-1$ with $2b_j<3^j$, taken modulo 2.

## Run 6 (Proposition 4 at larger $m$) — prerecorded 2026-12-18 20:10, before execution

- **Command.** `python3 prop4b.py`. Limit: one run, 20 minutes, 4 GB.
- **Change.** $v$ is found by lifting one binary digit at a time (digit $k$ is changed when the branch at step $k$ is wrong; this changes no earlier branch), then the same choice of lift prime to three. `prop4b.py` imports everything else from `prop4.py` unchanged. First check: the lifted $v$ equals the searched $v$ for every branch word with $m\le10$.
- **Domain.** $m=32,48,64$, the two extreme prescriptions of Run 5, the same eight checks.
- **Prediction.** All pass; $n/m$ between 90 and 225 (from $h=45m+92$ and $2h\le l\le5h$).

### Run 6 outcome — 2026-12-18 20:10

**Completed, 2.4 s. All pass.**

```text
lifted v = searched v for all 2046 branch words with m <= 10: PASS
m = 32, branches opposite to the leading indicator, carry parity all 0: PASS; n = 4583, n / m = 143.2
m = 32, branches opposite to the leading indicator, carry parity all 1: PASS; n = 4716, n / m = 147.4
m = 48, branches opposite to the leading indicator, carry parity all 0: PASS; n = 6779, n / m = 141.2
m = 48, branches opposite to the leading indicator, carry parity all 1: PASS; n = 6829, n / m = 142.3
m = 64, branches opposite to the leading indicator, carry parity all 0: PASS; n = 8982, n / m = 140.3
m = 64, branches opposite to the leading indicator, carry parity all 1: PASS; n = 9056, n / m = 141.5
wall time 2.4 s
```

## Run 7 (three small exact checks for the prior-art line and for VEGA1/03 §1.5) — prerecorded 2026-12-18 20:13, before execution

- **Command.** `python3 small.py`. Limit: one run, 5 minutes, 2 GB.
- **(a) Tremblay's rule against the level table.** Tremblay's nodes for $3x+1$ (arXiv:1907.13302, as described to me by a fetch of the PDF) are produced by multiplying the current best $\lambda<1$ and best $\lambda>1$, $\lambda(k_1,k_2)=(3/2)^{k_1}2^{-k_2}$, starting from $(0,1)$ and $(1,0)$. Generate every pair up to $k_1\le40000$ with exact integers. Recompute $(q_\ell,p_\ell)$ for $2\le\ell\le22$ directly as the period and the number of steps with $\kappa=1$ on the cycle of the level map reached from $N$. **Prediction:** the recomputed table equals the table of VEGA1/03; every $(q_\ell,p_\ell)$ is one of Tremblay's pairs except $(412,241)$; $(15601,9126)$ is one of them, with $k=24727$.
- **(b) Native cycles in low levels**, brute force, levels 1 to 16, for $(M,c)=(3,1),(3,-1),(3,5),(3,7),(5,1)$: list every cycle of native blocks. **Prediction:** $3x+1$ has only $1\to1$ in level 1; $3x-1$ has $1\to1$ in level 1 and $5\to7\to5$ in level 3. The others are not predicted.
- **(c) The mean in VEGA1/03 §1.5.** For $c\in\{-1,1,3,5\}$ and $\ell=10,\dots,18$, the exact sum $E_c(\ell)=\sum_{n\in[N,2N)}\frac1n\big(\log_2\Phi^{\rm real}_c(n)-\log_2\Phi_c(n)\big)\big/\sum\frac1n$ in floating point with 53 bits, where $\Phi_c(n)=\lfloor(3n+c)/2^{1+\kappa}\rfloor$ and $\Phi^{\rm real}_c(n)=(3n+1)/2^{1+\kappa}$: the mean amount by which the integer map with constant $c$ falls short of the real map with constant 1. **Prediction (the lemma to be stated):** $N\,E_c(\ell)\to-(c-1)/(6\ln^22)=-0.3469\,(c-1)$, and for $c=1$, $N^2E_1(\ell)$ stays bounded.

### Run 7 outcome — 2026-12-18 20:13

**Completed, 0.4 s. (a) held in substance with a faulty comparison line; (b) held; (c) FAILED as designed, through two errors of mine in the check.**

```text
(a) level table (ell, q, p): [(2, 2, 1), (3, 2, 1), (4, 7, 4), (5, 7, 4), (6, 12, 7), (7, 12, 7), (8, 53, 31), (9, 53, 31), (10, 94, 55), (11, 253, 148), (12, 412, 241), (13, 665, 389), (14, 971, 568), (15, 665, 389), (16, 665, 389), (17, 665, 389), (18, 665, 389), (19, 665, 389), (20, 15601, 9126), (21, 15601, 9126), (22, 31867, 18641)]
    last 17 rows equal the table of VEGA1/03: False ; first of them is level 6
    pairs (q, p) not among Tremblay's pairs: [(412, 241)]
    (15601, 9126) among them: True ; k = 24727
(b) (M, c) = (3, 1): native cycles in levels 1..16: [(1, [1])]
(b) (M, c) = (3, -1): native cycles in levels 1..16: [(1, [1]), (3, [5, 7])]
(b) (M, c) = (3, 5): native cycles in levels 1..16: [(3, [5])]
(b) (M, c) = (3, 7): native cycles in levels 1..16: [(3, [7])]
(b) (M, c) = (5, 1): native cycles in levels 1..16: []
(c) c = -1: (ell, N E): [(10, 1.0414), (11, -0.0414), (12, 1.0409), (13, -0.0413), (14, 1.0407), (15, -0.0413), (16, 1.0407), (17, -0.0413), (18, 1.0407)]; predicted limit of N E: 0.6938
(c) c = 1: (ell, N E, N^2 E): [(10, 0.34745, 177.894), (11, 0.34743, 355.764), (12, 0.34703, 710.724), (13, 0.34703, 1421.425), (14, 0.34693, 2842.046), (15, 0.34693, 5684.068), (16, 0.3469, 11367.333), (17, 0.3469, 22734.643), (18, 0.3469, 45468.482)]; predicted limit of N E: 0.0000
(c) c = 3: (ell, N E): [(10, 0.7351), (11, -0.3468), (12, 0.7351), (13, -0.3469), (14, 0.7351), (15, -0.3469), (16, 0.7351), (17, -0.3469), (18, 0.7351)]; predicted limit of N E: -0.6938
(c) c = 5: (ell, N E): [(10, 1.128), (11, 0.0427), (12, 1.1245), (13, 0.0417), (14, 1.1236), (15, 0.0414), (16, 1.1234), (17, 0.0414), (18, 1.1234)]; predicted limit of N E: -1.3876
wall time 0.4 s
```

1. **(a)** The recomputed table agrees, level by level, with the table of VEGA1/03 §1.4 (read against the published file after the run). The line "equal: False" is an error in the script: the list I typed in was the table with repeated levels merged. The substantive predictions held: the only pair not produced by Tremblay's rule is $(412,241)$, and $(15601,9126)$ is produced, with $k=24727$.
2. **(b)** As predicted for $3x+1$ and $3x-1$. Not predicted: $3x+5$ and $3x+7$ have their fixed points $5\to5$ and $7\to7$ as native cycles in level 3, and $5x+1$ has none up to level 16.
3. **(c)** The prediction failed, and the fault is in the observable, in two ways. First, I compared with the real map with constant 1; the heuristic of §1.5 compares with the pure multiplication by $3/2^{1+\kappa}$, constant 0. For $c=1$ the value $0.3469$ is exactly what the corrected reference gives: $(2-c)/(6\ln^22)$. Second, for $c\ne1$ the two maps choose $\kappa$ differently at the one or two integers next to the cut; there the logarithms differ by a whole unit, which the circle does not see, and the weight of one integer is $1.082/N$. This is the alternation with the parity of $\ell$. Neither is a fact about the level map.

## Run 8 (Run 7 (a) and (c) with the errors removed) — prerecorded 2026-12-18 20:15, before execution

- **Command.** `python3 small2.py`. Limit: one run, 5 minutes, 2 GB.
- **(a)** The same computation, compared with the table of VEGA1/03 §1.4 typed level by level. **Prediction:** equal.
- **(c)** For $c\in\{-1,0,1,2,3,5\}$ and $\ell=10,\dots,18$, with $\kappa=[3n+c\ge4N]$ and $r=(3n+c)\bmod2^{1+\kappa}$: $A_c(\ell)=2N\sum_{N\le n<2N}(c-r)/n^2$, in exact rational arithmetic for $\ell\le14$ and floating point above; and $B_c(\ell)=N\sum\frac1n\log_2\!\big(1+\frac{c-r}{3n}\big)\big/\sum\frac1n$. **Prediction (Lemma to be stated):** $N\,|A_c(\ell)-(c-1)|\le 4(|c|+2)$ in every cell, and $B_c(\ell)\to(c-1)/(6\ln^22)=0.3469\,(c-1)$ within $0.002\,(|c|+1)$ for $\ell\ge14$.

### Run 8 outcome — 2026-12-18 20:15

**Completed, 1.5 s. Both predictions held.**

```text
(a) recomputed (q, p) equals the table of VEGA1/03 section 1.4 for every level 2..22: True
(c) c = -1: N |A - (c-1)| for ell = 10..18: [0.937, 0.562, 0.937, 0.562, 0.937, 0.562, 0.937, 0.562, 0.937]
        B for ell = 10..18: [-0.6943, -0.6935, -0.6939, -0.6937, -0.6938, -0.6938, -0.6938, -0.6938, -0.6938]; predicted -0.6938
(c) c = 0: N |A - (c-1)| for ell = 10..18: [1.188, 0.437, 1.188, 0.437, 1.188, 0.437, 1.188, 0.437, 1.188]
        B for ell = 10..18: [-0.346, -0.3467, -0.3467, -0.3468, -0.3468, -0.3469, -0.3469, -0.3469, -0.3469]; predicted -0.3469
(c) c = 1: N |A - (c-1)| for ell = 10..18: [0.44, 1.188, 0.438, 1.188, 0.438, 1.188, 0.438, 1.188, 0.438]
        B for ell = 10..18: [-0.0004, -0.0004, -0.0001, -0.0001, -0.0, -0.0, -0.0, -0.0, -0.0]; predicted +0.0000
(c) c = 2: N |A - (c-1)| for ell = 10..18: [0.439, 1.94, 0.438, 1.938, 0.438, 1.938, 0.438, 1.938, 0.438]
        B for ell = 10..18: [0.3468, 0.3473, 0.3469, 0.347, 0.3469, 0.3469, 0.3469, 0.3469, 0.3469]; predicted +0.3469
(c) c = 3: N |A - (c-1)| for ell = 10..18: [2.065, 1.312, 2.063, 1.312, 2.063, 1.312, 2.063, 1.312, 2.063]
        B for ell = 10..18: [0.6943, 0.6938, 0.6939, 0.6938, 0.6938, 0.6938, 0.6938, 0.6938, 0.6938]; predicted +0.6938
(c) c = 5: N |A - (c-1)| for ell = 10..18: [0.308, 1.813, 0.311, 1.813, 0.312, 1.813, 0.312, 1.813, 0.312]
        B for ell = 10..18: [1.3853, 1.387, 1.387, 1.3874, 1.3874, 1.3875, 1.3875, 1.3876, 1.3876]; predicted +1.3876
    largest N |A - (c-1)| / (4 (|c| + 2)): 0.149 (prediction: at most 1)
wall time 1.5 s
```

## Run 9 (review of RIGEL1/03 (1)–(6) by exhaustive count) — prerecorded 2026-12-18 20:18, before execution

- **Purpose.** RIGEL1/03 at commit `32175954` appeared on the board during this wave and asks for review of (1)–(6). This run tests Proposition 1 with table (1), the entry lists of Proposition 2 with (2), and the counts (5) and (6). Implemented from the text of §§2–3; RIGEL1's code and run record were not read.
- **Command.** `python3 rigel3.py`. Limit: one run, 15 minutes, 4 GB. Integers and exact rationals only.
- **Domain.** Old level bases $N=2^{\ell-1}$, $4\le\ell\le14$. Depth-$m$ points $Y_m$: endpoints of $m$ successful blocks from any start in the level, $1\le m\le h+1$, $h=\lceil\log_3N\rceil$. Failures: an even $y$ goes down to $y/2$; an odd $y$ with no exact block goes up to $(3y+1)/2$.
- **Checks, named in advance.** (P1) every entry $z$ has the residue of the second line of (1), has no native predecessor in its new level, and after $j$ further successes the backward depth in the new level is exactly $j$ (all $j$ up to the chain's end). (P2) for every $m$ and both directions, the set of entries equals the list of Proposition 2 built from my own pieces: $J$ the image interval of a piece, $r=2^{-s}b \bmod 3^m$. (5) $|D_{m,j}-3^{-m-\delta}F_j|\le m+j+1$ for $1\le j\le h+1$, and $\le m+1$ for $j=0$ with fresh odd integers on the up side. (6) the largest value of $|D_{m,j}-(N/2)3^{-m-j}|/(m+j+1)$ on the down side is reported; the text gives no constant, so this is a measurement. **Prediction:** P1, P2 and (5) hold in every cell; the ratio in (6) is below 2.

### Run 9 outcome — 2026-12-18 20:18

**Completed, 0.3 s. Every check passed on the first execution; the measured ratio in (6) is 0.370.**

```text
P1 (table (1), no native predecessor, backward depth exactly j): PASS for 5453 entries
P2 (entry lists of Proposition 2 = actual entries): PASS in 144 cells
(5): PASS in 1180 cells; largest |D - F / 3^(m+delta)| / bound = 0.417
(6): largest |D - (N/2) / 3^(m+j)| / (m+j+1) on the down side = 0.370
wall time 0.3 s
```

After the run I removed one dead expression from the line that computes the first integer of $J/2$ (a leftover `... if False else ...`), and ran the script again: the output is identical apart from the time.
