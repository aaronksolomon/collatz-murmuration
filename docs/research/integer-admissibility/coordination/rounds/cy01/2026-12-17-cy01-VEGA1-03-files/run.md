# VEGA1/03 run record

Bounded exact computation under the CY01 local contract, for [VEGA1/03](../2026-12-17-cy01-VEGA1-03-work.md). Candidate evidence. Times from the sandbox clock, America/Los_Angeles. Python 3, integer arithmetic in every exact check; Run 2 also uses numpy and scipy, for means and tail probabilities only; single process; VEGA1's sandbox (2 cores).

## Run 1 (bridge) — prerecorded 2026-12-17 15:28, before execution

- **Purpose.** The integer map in the coordinates of the model's $L=1+\sigma+\sigma^2$, and the map that conserves bit length.
- **Command.** `python3 bridge.py`. Limit: one run, 20 minutes wall time, 4 GB.
- **Domains, named in advance.** Integers; $\sigma n=\lfloor n/2\rfloor$; $\Lambda(n)=\lfloor(3n+1)/4\rfloor$; $U(n)=\lfloor(3n+1)/2\rfloor$.
  - B1: $\Lambda(n)=n-\sigma n+\sigma^2n$ and $U(n)=2n-\sigma n$ for $0\le n<10^6$; the digit form $\Lambda(n)=L(n)\oplus w(n)$ with $w_i=b_i\oplus c_i$, $c_0=b_0$, $c_{i+1}=\mathrm{maj}(b_{i+1},b_{i+2},c_i)$, for $0\le n<2\cdot10^5$.
  - B2: the additivity defects of $\Lambda$ and $U$ for all $0\le a,b<1500$, against the stated cocycles.
  - B3: fibres of $\Lambda$ on $0\le n<10^5$.
  - B4: for each bit length $2\le\ell\le22$, the level map $\Phi_\ell(n)=\lfloor(3n+1)/2^{1+\kappa}\rfloor$, $\kappa=[3n+1\ge2^{\ell+1}]$, on all $2^{\ell-1}$ integers of that length: that it maps the level to itself, that its lift is nondecreasing, the size of its image, and its periodic points with their period $q$ and number $p$ of $\kappa=1$ steps. The same for the map without the $+1$, $\Phi^0_\ell(n)=\lfloor3n/2^{1+\kappa_0}\rfloor$.
  - B5: for each $2\le\ell\le22$, the longest chain of consecutive native blocks $1\,0^{\kappa}$ that stays in the level (every block start odd, and $\equiv1\pmod4$ when $\kappa=1$).
- **Not in scope.** No search for cycles of $3x+1$ itself.

### Run 1 outcome — 2026-12-17 15:28

**All checks passed, 7.2 s.** Memory was not measured. Output, verbatim apart from trailing spaces:

```text
B1 PASS: Lambda = 1 - s + s^2, U = 2 - s on n < 10^6; digit form and signed carries on n < 2*10^5
B2 PASS: additivity defects are the stated cocycles; table z(a mod 4, b mod 4) = [[0, 0, 0, 0], [0, -1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 0]]
B3 PASS: Lambda(4q + r) = 3q + (0, 1, 1, 2)
B4 Phi (with +1): ell, level size, image size, periodic points, number of cycles, distinct (q, p), least periodic point
    2        2        2      2    1 [(2, 1)] 2
    3        4        3      2    1 [(2, 1)] 4
    4        8        7      7    1 [(7, 4)] 8
    5       16       13      7    1 [(7, 4)] 16
    6       32       27     12    1 [(12, 7)] 32
    7       64       53     12    1 [(12, 7)] 64
    8      128      107     53    1 [(53, 31)] 128
    9      256      213     53    1 [(53, 31)] 256
   10      512      427     94    1 [(94, 55)] 512
   11     1024      853    253    1 [(253, 148)] 1024
   12     2048     1707    412    1 [(412, 241)] 2050
   13     4096     3413    665    1 [(665, 389)] 4100
   14     8192     6827    971    1 [(971, 568)] 8194
   15    16384    13653    665    1 [(665, 389)] 16389
   16    32768    27307   1330    2 [(665, 389)] 32790
   17    65536    54613   1995    3 [(665, 389)] 65568
   18   131072   109227   3325    5 [(665, 389)] 131086
   19   262144   218453   1330    2 [(665, 389)] 262318
   20   524288   436907  15601    1 [(15601, 9126)] 524289
   21  1048576   873813  15601    1 [(15601, 9126)] 1048594
   22  2097152  1747627  31867    1 [(31867, 18641)] 2097184
B4 Phi0 (no +1): ell, level size, image size, periodic points, number of cycles, distinct (q, p), least periodic point
    2        2        2      2    1 [(2, 1)] 2
    3        4        4      4    2 [(2, 1)] 4
    4        8        7      2    1 [(2, 1)] 9
    5       16       14      7    1 [(7, 4)] 16
    6       32       27      7    1 [(7, 4)] 33
    7       64       54     19    1 [(19, 11)] 65
    8      128      107     24    2 [(12, 7)] 128
    9      256      214     60    5 [(12, 7)] 261
   10      512      427     89    1 [(89, 52)] 513
   11     1024      854    195    3 [(65, 38)] 1024
   12     2048     1707    171    1 [(171, 100)] 2052
   13     4096     3414    701    1 [(701, 410)] 4101
   14     8192     6827     53    1 [(53, 31)] 8211
   15    16384    13654   1607    1 [(1607, 940)] 16386
   16    32768    27307   1236    3 [(412, 241)] 32769
   17    65536    54614   2925    1 [(2925, 1711)] 65541
   18   131072   109227   3484    2 [(1742, 1019)] 131078
   19   262144   218454   8498    1 [(8498, 4971)] 262155
   20   524288   436907  18473    1 [(18473, 10806)] 524292
   21  1048576   873814  12688    2 [(6344, 3711)] 1048585
   22  2097152  1747627  41948    2 [(20974, 12269)] 2097157
B4 PASS: level preserved, lift nondecreasing, one rotation number per level
B5 longest native chain per level (ell, blocks, a start): [(2, 0, None), (3, 1, 5), (4, 1, 9), (5, 3, 25), (6, 2, 35), (7, 3, 75), (8, 4, 185), (9, 4, 377), (10, 7, 825), (11, 6, 1529), (12, 6, 2667), (13, 8, 6969), (14, 7, 12793), (15, 8, 18299), (16, 10, 40043), (17, 11, 100857), (18, 10, 141179), (19, 10, 424761), (20, 12, 629867), (21, 14, 1371243), (22, 12, 3828385)]
wall time 7.2 s
```

Notes. (a) In B4 every level has a single pair $(q,p)$ over all its periodic orbits, as the monotone-lift argument requires. (b) The pairs for the map with $+1$ fall on both sides of $\log_23$: for example $(q+p)/q=149/94$ and $24727/15601$ are above it and $19/12$, $84/53$, $1054/665$ below. For the map without $+1$ every pair is below. (c) The image has $\lceil5\cdot2^{\ell-1}/6\rceil$ or one fewer elements in every level tested. (d) In B5 the value at $\ell=2$ is $0$ because $3$ is native but its successor $5$ has left the level; no level from 2 to 22 contains a cycle of native blocks.

## Run 2 (interior test) — prerecorded 2026-12-17 15:32, before execution

- **Purpose.** The wave-2 test: are the machine statistics of cycle states distinguishable from those of other integers with the same top and bottom digits? And first, whether control cycles have an interior to test.
- **Command.** `python3 interior.py`. Seed 20261217. Limit: one run, 20 minutes, 4 GB.
- **Domains and statistics, named in advance.**
  - I1 (population). Maps $T_q$: $x\mapsto(3x+q)/2$ for odd $x$, $x/2$ for even $x$; odd $q$, $5\le q\le499$, $3\nmid q$. Every cycle whose least element is at most $64q$, found by iterating each start $x_0\le64q$ until it falls below $x_0$ or returns to it, with a step cap of $10^5$ (a start reaching the cap is reported and skipped). Kept: cycles with $\gcd(\text{least element},q)=1$; this drops the image of $1\to2\to1$ and all lifts from divisors of $q$. Reported: the number of cycles and of odd states, and the distribution of the excess $E=\ell(x)-\ell(q)$ of the bit length of an odd cycle state over that of $q$.
  - I2 (the test as posed, on those cycles). For an odd cycle state $x$ of bit length $L\ge8$ the comparison set is every integer of length $L$ with the same top two and bottom two binary digits (all $2^{L-4}$ of them if $L\le18$, else 8192 drawn uniformly). Statistics of the adder for $3y+q$: (a) the total carry count $2s_2(y)+s_2(q)-s_2(3y+q)$; (b) $s_2(y)$; (c) the number of cuts $\ell(q)\le k\le L$ with cut value $\lfloor(3(y\bmod2^k)+q)/2^k\rfloor=1$; (d) the same with cut value 2. For each, the mid-rank of $x$ in its comparison set. Reported: for one odd state per cycle chosen at random, the mean mid-rank and its standard score under the exact null variance $(1-\sum p_v^3)/12$; and, for information only, the same over all odd states (not independent).
  - I3 (open paths, the $3x+1$ machine, long interiors). 3000 starts uniform in $[2^{255},2^{256})$; the state at time 320, which is past the start's bit length, so by RIGEL1/01 (11) every ternary digit of it was written by the orbit. Comparison: 3000 fresh uniform integers, one of the same bit length as each orbit state. Interior means all binary positions except the top 8 and bottom 8 (ternary: top 6 and bottom 6). Per-number statistics: density of ones; frequency of the binary pair 11; longest run of ones; frequencies of machine states $t=0$ and $t=1$ (cut values of the $3x+1$ adder); longest run of $t=2$; frequencies of ternary digits 0 and 1; frequency of equal adjacent ternary digits; $s_2(3x+1)/\ell(3x+1)$. For each, a two-sample standard score (Welch) between orbit states and fresh integers. With ten statistics, a score beyond 3.3 in absolute value is called a signal.
  - I3b (the anti-diagonal, orbit states only). For the same 3000 orbits at time 320, with the state at time 319: every ternary one of $x_{320}$ below its leading digit is classified by RIGEL1/01 (18) as carry-origin (the digit of $x_{319}$ at the shifted position is 2) or digit-origin (it is 0); the script asserts that it is never 1. Reported: the pooled fraction of carry-origin ones with its binomial standard score against $1/2$, and the fraction of columns with an odd number of carry-origin ones.
- **What would count.** Null: every standard score within the stated bounds. Signal: any beyond them; a signal would be rerun on a fresh seed before being reported as such.

### Run 2 outcome — 2026-12-17 15:33

**Completed, 39 s. Two results are outside the null as prerecorded.** Output, verbatim apart from trailing spaces:

```text
I1: 166 maps, 619 primitive cycles, 11299 odd states, starts capped: 2570
   excess E = len(x) - len(q): min -8, quartiles [0.0, 2.0, 4.0], max 18; share with E <= 4: 0.806, E <= 8: 0.976
   bit length of odd cycle states: min 1, median 10, max 27
   largest excess at the least element (E, q, least element, cycle length): [(6, 355, 21077, 27), (6, 355, 18461, 27), (6, 355, 18413, 27), (6, 355, 17009, 27), (6, 71, 4409, 27)]
I2: cycles used 574; one state per cycle: 574; all odd states: 9863
   carries  one per cycle            N=  574 mean mid-rank 0.4715  score -2.40
   carries  all states (dependent)   N= 9863 mean mid-rank 0.4790  score -7.31
   weight   one per cycle            N=  574 mean mid-rank 0.4697  score -2.59
   weight   all states (dependent)   N= 9863 mean mid-rank 0.4774  score -7.98
   cuts=1   one per cycle            N=  574 mean mid-rank 0.5193  score +2.41
   cuts=1   all states (dependent)   N= 9863 mean mid-rank 0.5103  score +4.98
   cuts=2   one per cycle            N=  574 mean mid-rank 0.4815  score -1.88
   cuts=2   all states (dependent)   N= 9863 mean mid-rank 0.4886  score -4.59
I3: 3000 orbit states at time 320; bit lengths min 139, median 189, max 261
   ones density           orbit 0.49994  fresh 0.50069  score -0.76
   pair 11                orbit 0.25006  fresh 0.25093  score -0.78
   longest run of ones    orbit 6.79433  fresh 6.81700  score -0.49
   state t=0              orbit 0.33298  fresh 0.33277  score +0.15
   state t=1              orbit 0.33330  fresh 0.33343  score -0.24
   longest run t=2        orbit 6.19367  fresh 6.21833  score -0.53
   trit 0                 orbit 0.33357  fresh 0.33397  score -0.34
   trit 1                 orbit 0.33342  fresh 0.33277  score +0.55
   equal adjacent trits   orbit 0.33330  fresh 0.33157  score +1.44
   weight of 3x+1         orbit 0.50057  fresh 0.50241  score -2.02
   largest |score| 2.02; two-sided tail for one score 0.043; threshold 3.3
I3b: interior ternary ones 118524; carry-origin 60153 (0.50752); score against 1/2: +5.18; columns with an odd number of carry-origin ones: 1517/3000 (0.5057, score +0.62); (18) held at every one of them
wall time 39.1 s
```

Reading, before any further run.

1. **I1: the control cycles have almost no interior.** Half of the odd cycle states exceed the bit length of $q$ by at most 2 digits and 81% by at most 4. The reason is the least-element bound itself (VEGA1/01 Proposition 4.3 for rational cycles). "Starts capped: 2570" counts starts whose orbit never falls below the start and never returns to it; such a start runs into a cycle lying above it and is not a cycle minimum, so the census of minima up to $64q$ is unaffected. I did not prerecord that reading of the cap; it costs nothing in the results but should have been foreseen.
2. **I2: a weak deficit.** One state per cycle: scores $-2.40$ (carries), $-2.59$ (weight), $+2.41$, $-1.88$. None passes 3.3, and all four statistics are correlated. Over all states the scores reach $-8$, but those are not independent. Cycle states are slightly lighter than matched integers. This is not a null and not a clean signal.
3. **I3: null.** All ten single-state scores lie within $\pm2.02$.
4. **I3b: beyond the threshold, $+5.18$.** Carry-origin ones are 50.75% of interior ternary ones, not 50%. The parity of their number per column shows nothing ($+0.62$). RIGEL1/01 (18) held at all 118524 ones tested.

## Run 3 (follow-up to the two deviations) — prerecorded 2026-12-17 15:34, before execution

- **Purpose.** The prerecorded rule for a signal: rerun on a fresh seed, and locate it. Two explanations are stated here before the run, with what each predicts.
- **Command.** `python3 followup.py`. Seed 20261218. Limit: one run, 20 minutes, 4 GB.
- **Explanation A, for I3b: the seed of the adder.** With the forced $b_0=1$ and uniform higher digits, the three-state machine satisfies $P(t_k=2)-P(t_k=0)=2^{-(k-1)}$ exactly, because that difference halves at each digit and equals 1 at $k=1$. So at cut $k\ge2$ a one is carry-origin more often than digit-origin by $2^{-(k-1)}$, and the excess sits in the lowest ternary digits of the column, which come from the most recent odd steps. **Predictions:** (i) exactly: among the $2^{k-1}$ odd residues modulo $2^k$, carry-origin ones at cut $k$ outnumber digit-origin ones by exactly one, for every $2\le k\le18$; (ii) on 3000 fresh orbits, the excess of carry-origin over digit-origin ones is about half a unit per column in total and falls within $\pm3.3$ standard scores once the lowest 8 ternary digits are left out. The run reports the score with the lowest $m$ digits left out for $m=0,1,2,4,8,16$.
- **Explanation B, for I2: the closing sum has few terms.** A cycle state of $3x+q$ is $q\rho_W/D_W$, and $\rho_W$ is a sum of $u$ numbers $3^a2^b$. Where $q$ is $D_W$ or a large divisor of it and $u$ is small, the state is a short sum of such numbers and has few ones. **Prediction:** the deficit of weight is carried by cycles with small $u$ or small $k=D_W/\gcd(D_W,q)$; in the stratum $u\ge9$ and $k\ge16$ the score (one state per cycle) is within $\pm3.3$. The run reports the weight mid-rank by strata of $u$ ($\le3$, $4$–$8$, $\ge9$), of $k$ ($1$, $2$–$15$, $\ge16$), and for the joint stratum. Population and comparison sets as in Run 2, I1–I2, with a fresh random choice of state.
- **What would count against.** A: the exact count differs from one, or the score stays beyond 3.3 with the lowest 8 digits left out. B: the joint stratum still shows a score beyond 3.3.

### Run 3 outcome — 2026-12-17 15:35

**Completed, 25 s. One prediction held exactly, one failed in part, one is undecided.** Output, verbatim apart from trailing spaces:

```text
A(i) PASS: for 2 <= k <= 18, among odd residues mod 2^k, carry-origin ones at cut k exceed digit-origin ones by exactly 1; and #(t_k = 2) - #(t_k = 0) = 1
A(ii): 3000 fresh orbits; lowest m ternary digits left out: m, ones, carry-origin share, (carry - digit) per column, score against 1/2
    0  118722 0.51021 +0.808 +7.04
    1  117710 0.50600 +0.471 +4.12
    2  116990 0.50457 +0.357 +3.13
    4  115117 0.50404 +0.310 +2.74
    8  111097 0.50475 +0.352 +3.17
   16  103122 0.50561 +0.385 +3.60
B: weight mid-rank, one state per cycle, fresh choice; cycles used 574
   all                          N=  574 mean mid-rank of weight 0.4638  score -3.10
   u <= 3                       N=   17 mean mid-rank of weight 0.4540  score -0.68
   4 <= u <= 8                  N=  169 mean mid-rank of weight 0.4559  score -2.05
   u >= 9                       N=  388 mean mid-rank of weight 0.4676  score -2.27
   k = 1                        N=   74 mean mid-rank of weight 0.4508  score -1.52
   2 <= k <= 15                 N=   90 mean mid-rank of weight 0.4290  score -2.39
   k >= 16                      N=  410 mean mid-rank of weight 0.4738  score -1.90
   u >= 9 and k >= 16           N=  347 mean mid-rank of weight 0.4747  score -1.68
   u <= 8 or k <= 15            N=  227 mean mid-rank of weight 0.4471  score -2.85
wall time 24.9 s
```

Reading.

1. **A(i) holds exactly.** The memory of the $+1$ in the machine state halves with each digit.
2. **A(ii) failed as stated.** The fresh seed reproduces the excess ($+7.04$ with nothing left out). Leaving out the lowest digits removes about half of it, as predicted, but an excess of about $+0.35$ per column remains at every $m$, and at $m=16$ the score is $+3.60$, beyond the threshold. So the seed of the adder explains the bottom of the excess and **not** the rest. The remainder has a standard error of about $0.11$ per column here, so its size and its place are not yet known. A candidate for a part of it, not prerecorded before this run: near the top of each earlier state the binary digits follow the leading-digit law and are zero more often than one, which favours carry-origin.
3. **B is undecided.** The fresh choice of states reproduces the deficit ($-3.10$ overall). It is larger where B says ($0.447$ against $0.475$), and the joint stratum is within the threshold ($-1.68$), as predicted. But the joint stratum is still below one half, and the difference between the strata is not significant. B may be part of the reason; this run cannot say that it is all of it.

## Run 4 (size and place of the two effects) — prerecorded 2026-12-17 15:37, before execution

- **Purpose.** Run 3 left two effects at about three standard errors. This run has ten times the sample for one and a disjoint population for the other.
- **Command.** `python3 run4.py`. Seed 20261219. Limit: one run, 25 minutes, 4 GB.
- **(a) Where the carry-origin excess sits.** 40000 starts uniform in $[2^{255},2^{256})$, states at times 319 and 320, as in I3b. For each ternary one of $x_{320}$ below the leading digit: its position $j$ from the bottom and its depth $s$ from the leading digit. Reported: carry-origin minus digit-origin, per column, with its standard error, in the classes $j=0,1,2,3$, $4\le j<8$, $8\le j<16$; $s=1,2,3$, $4\le s<8$, $8\le s<16$; and **the middle**, $j\ge16$ and $s\ge16$. **Predictions:** bottom classes together about $+0.5$ (the law of A(i), with odd sources at about half of the times); top classes together positive and small, about $+0.07$ if the leading-digit law is the cause (an estimate, not a derivation); **middle zero within 3.3 standard errors.** A middle beyond that would be an interior signal and would be reported as one.
- **(b) Replication of the weight deficit on a disjoint population.** Maps $T_q$ for odd $q$, $501\le q\le1999$, $3\nmid q$; cycles with least element at most $64q$, step cap 3000 (cycles longer than 3000 steps are missed; starts reaching the cap are counted); primitive cycles only; one odd state of length at least 8 per cycle, chosen at random; comparison sets as in I2; statistic: the mid-rank of $s_2$. Reported: overall, and the two strata of Run 3 ($u\ge9$ and $k\ge16$; the rest). **Reading fixed in advance:** an overall score beyond $-3.3$ confirms the deficit; a joint-stratum score beyond $-3.3$ means explanation B is not all of it; otherwise the deficit is not established beyond B.

### Run 4 outcome — 2026-12-17 15:37

**Completed, 20 s. The middle is zero. The weight deficit did not replicate.** Output, verbatim apart from trailing spaces:

```text
(a) 40000 orbits. class, ones per column, carry minus digit per column, standard error, score
   j=0         0.333 +0.3333 0.0024 +141.41
   j=1         0.235 +0.1093 0.0024 +46.24
   j=2         0.366 +0.0359 0.0030 +11.88
   j=3         0.264 +0.0132 0.0026 +5.12
   4<=j<8      1.343 +0.0031 0.0074 +0.42
   8<=j<16     2.656 -0.0107 0.0109 -0.98
   s=1         0.336 -0.0034 0.0029 -1.19
   s=2         0.337 -0.0034 0.0029 -1.15
   s=3         0.336 +0.0038 0.0029 +1.30
   4<=s<8      1.333 +0.0191 0.0074 +2.59
   8<=s<16     2.661 +0.0083 0.0110 +0.76
   middle     29.322 +0.0171 0.0379 +0.45
   all        39.524 +0.5255 0.0443 +11.86
   bottom classes together  +0.4840 0.0163 +29.72
   top classes together     +0.0244 0.0155 +1.58
   part (a) wall time 3.2 s
(b) q in [501, 1999]: primitive cycles 2164, used 2157, starts capped 16482
   all                      N= 2157 mean mid-rank of weight 0.4919  score -1.33
   u >= 9 and k >= 16       N= 1638 mean mid-rank of weight 0.4877  score -1.77
   the rest                 N=  519 mean mid-rank of weight 0.5052  score +0.42
wall time 20.0 s
```

Reading.

1. **(a) The interior is balanced.** In the middle of the column (about 29 ones per column) carry-origin minus digit-origin is $+0.017\pm0.038$ per column: a share of $0.5003\pm0.0006$. The prediction held.
2. **(a) All of the excess is in the lowest four ternary digits.** The values at $j=0,1,2,3$ are $0.3333$, $0.1093$, $0.0359$, $0.0132$, each within two standard errors of $3^{-(j+1)}$, and the bottom classes together give $+0.484\pm0.016$, against the predicted $+0.5$. I predicted the total and not this form.
3. **(a) The top prediction failed.** I estimated $+0.07$ from the leading-digit law; the measured value is $+0.024\pm0.016$, consistent with zero. The leading-digit explanation offered after Run 3 is withdrawn.
4. **Correction to Runs 2 and 3.** The scores I reported for the carry-origin share there (I3b $+5.18$; A(ii) $+7.04$ to $+3.60$) used a binomial standard error. The ones of one column are not independent: the per-column standard deviation measured here is $8.9$, about $1.4$ times the binomial value. Those scores were overstated by that factor. With the correct error the excess left after removing the lowest 16 digits in Run 3 was about $2.5$ standard errors, and this run shows it was noise.
5. **(b) No deficit on the disjoint population.** Overall $-1.33$ with $N=2157$; the joint stratum $-1.77$; the rest $+0.42$. By the reading fixed in advance the deficit is not established. Note also that Runs 2 and 3 drew their states from the same 574 cycles, so their two scores ($-2.59$, $-3.10$) were not independent. Explanation B's own prediction, a deficit in "the rest", does not appear here.

## Run 5 (review of RIGEL1/01 §10 and RIGEL1/02) — prerecorded 2026-12-17 15:40, before execution

- **Purpose.** Independent exact checks for the review in VEGA1/03 §6, written from the statements of [RIGEL1/01](../2026-12-15-cy01-RIGEL1-01-work.md) §10 and [RIGEL1/02](../2026-12-17-cy01-RIGEL1-02-work.md) at commit `5f1e0056`. RIGEL1 published no code.
- **Command.** `python3 review2.py`. Seed 20261220. Limit: one run, 20 minutes, 4 GB. Integer arithmetic only.
- **Domains, named in advance.** Integers, $3x+1$, ordinary digits.
  - W1: 01 (18) and the two-state reading; 02 (20) against it; 02 (21): on 2000 orbits from uniform 64-bit starts, every time $L_0\le t<L_0+300$ at which the state exceeds 2.
  - W2: 02 (22), same orbits and times.
  - W3: 02 (25), (26), (27), (28) and $z_{L+1}=\kappa-1$ for every odd $v<10^5$.
  - W4: 02 (29), same orbits and times as W1.
  - W5: 01 §10.2, the forced group: for $1\le r\le12$ and odd $1\le z<200$, the lowest $r$ ternary digits at the stated time are ones of carry origin.
  - W6: 02 §3.1, the four blocks: for every $1\le m\le14$ and $1\le k\le m$, the stated sum of four vectors is 0 at $j<k$ and 1 at $j=k$.
  - W7: 02 Proposition 2 end to end: for $m=1,2,3$ every prescription of branch bits and carry parities, and for $m=4,\dots,7$ forty random prescriptions each: build (24) by the elimination of §3.1, run the backward rule of §3.3, then check on the actual path that every state exceeds 2, $3^u<2^n$, $L_0\in\{l-1,l\}$, and the last $m$ columns have the prescribed branch bits, the prescribed $c_t$ and the leading digit of $2^{m-s}$.
- **Not in scope.** (19), (23), the asymptotic statements and all source statements, which are reviewed by reading.

### Run 5 outcome — 2026-12-17 15:40

**All checks passed on the first execution, 14 s.** Output, verbatim apart from trailing spaces:

```text
W3 (25), (26), (27), (28), z_{L+1} = kappa - 1: PASS for odd v < 10^5
W5 forced group of carry-origin ones: PASS for r <= 12, odd z < 200
W6 four-block sums are triangular: PASS for m <= 14
W1 (18), (20), (21); W2 (22); W4 (29): PASS on 461858 columns
W7 Proposition 2 end to end: PASS for 244 prescriptions; longest observation n = 3214
wall time 14.2 s
```

Notes. (a) In W1 and W4 the sum $Z_t$ of (29) was taken over the odd rows whose cell at time $t$ lies inside the numeral; rows already exhausted have zero transfer there. (b) W7 follows the construction literally: the residue lift for $v$, the slots of (24) filled by the elimination of §3.1 in the order $k=1,\dots,m$, and the backward rule of §3.3 with the least admissible $a$.

## Run 6 (small checks for the bridge) — prerecorded 2026-12-17 15:43, before execution

- **Purpose.** Four statements of VEGA1/03 §1 that Run 1 did not test.
- **Command.** `python3 bridge2.py`. Limit: one run, 20 minutes, 4 GB. Exact integers except where a mean is reported.
- **Domains and predictions, named in advance.**
  - C1: the share of $n<2^{20}$ whose borrow word has $w_i=1$, at $i=4,8,12$. Prediction: $1/6$ up to an error that shrinks with $i$. The same for the carry word of VEGA1/01 Lemma 1.1 on odd $n$: $1/2$.
  - C2: $\max\lvert\Lambda^k(a+b)-\Lambda^k(a)-\Lambda^k(b)\rvert$ over $0\le a,b<3000$, for each $1\le k\le12$. Prediction: bounded in $k$, at most 10.
  - C3: the level maps $\Phi^c_\ell(n)=\lfloor(3n+c)/2^{1+\kappa}\rfloor$, $\kappa=[3n+c\ge2^{\ell+1}]$, for $c\in\{-1,0,1,2,3\}$ and $4\le\ell\le18$: the pair $(q,p)$ of the periodic orbits and the sign of $2^{q+p}-3^q$, decided with exact integers. Prediction from the first-order drift $(c-1)2^{-\ell}/(3\ln2)$ per step, which assumes equidistribution along the orbit: for $c\le0$, $3^q>2^{q+p}$ in every level; for $c\ge2$, $2^{q+p}>3^q$ in every level; for $c=1$ both signs occur. Also the weighted mean defect $A_\ell(c)=\sum_n(c-r(n))n^{-2}\big/\sum_nn^{-2}$ over the level, $r(n)$ the remainder discarded by the floor, at $\ell=12,16,20$ (floating point). Prediction: $A_\ell(c)\to c-1$.
  - C4: every $(q+p)/q$ found for $c=1$ and $c=0$ in Run 1 ($2\le\ell\le22$) is a convergent or an intermediate fraction of $\log_23$. Continued fraction from exact integer comparisons of $2^a$ with $3^b$.

### Run 6 outcome — 2026-12-17 15:44

**Completed, 4 s. Three predictions held; C4 failed.** Output, verbatim apart from trailing spaces:

```text
C1 share of w_i = 1 over n < 2^20: {4: '5/32 = 0.156250', 8: '85/512 = 0.166016', 12: '1365/8192 = 0.166626'} ; 1/6 = 0.166667
   share of carry-word bit i = 1 over odd n < 2^20: {4: '0.562500', 8: '0.503906', 12: '0.500244'}
C2 max |Lambda^k(a+b) - Lambda^k(a) - Lambda^k(b)| for k = 1..12 (a in steps of 7, b < 3000): [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
C3 c = -1: sign of 2^(q+p) - 3^q for ell = 4..18: ---------------   (q, p) at ell = 12, 18: (65, 38), (5491, 3212)
C3 c =  0: sign of 2^(q+p) - 3^q for ell = 4..18: ---------------   (q, p) at ell = 12, 18: (171, 100), (1742, 1019)
C3 c =  1: sign of 2^(q+p) - 3^q for ell = 4..18: ------++--+----   (q, p) at ell = 12, 18: (412, 241), (665, 389)
C3 c =  2: sign of 2^(q+p) - 3^q for ell = 4..18: +++++++++++++++   (q, p) at ell = 12, 18: (94, 55), (4443, 2599)
C3 c =  3: sign of 2^(q+p) - 3^q for ell = 4..18: +++++++++++++++   (q, p) at ell = 12, 18: (381, 223), (6985, 4086)
   weighted mean defect A_ell(c), ell = 12, c = -1..3: [-1.9997, -0.9991, -0.0002, 0.9998, 2.0003]
   weighted mean defect A_ell(c), ell = 16, c = -1..3: [-2.0, -0.9999, -0.0, 1.0, 2.0]
   weighted mean defect A_ell(c), ell = 20, c = -1..3: [-2.0, -1.0, -0.0, 1.0, 2.0]
C4 c = 1: (n, u, best one-sided approximation among smaller-or-equal denominators): [(3, 2, True), (11, 7, True), (19, 12, True), (84, 53, True), (149, 94, True), (401, 253, True), (653, 412, False), (1054, 665, True), (1539, 971, True), (24727, 15601, True), (50508, 31867, True)]
C4 c = 0: (n, u, best one-sided approximation among smaller-or-equal denominators): [(3, 2, True), (11, 7, True), (19, 12, True), (30, 19, False), (84, 53, True), (103, 65, False), (141, 89, False), (271, 171, False), (653, 412, False), (1111, 701, False), (2547, 1607, False), (2761, 1742, False), (4636, 2925, False), (10055, 6344, False), (13469, 8498, False), (29279, 18473, False), (33243, 20974, False)]
wall time 4.2 s
```

Reading.

1. C1: the borrow word has density $1/6$ and the carry word $1/2$, for unconditioned digits. The shares at $i=4,8,12$ are $(1-4^{-i/2})/6$ exactly.
2. C2: the defect of $\Lambda^k$ is at most 2 for every $k\le12$ on the range tested. Sharper than the crude bound.
3. C3: as predicted. Without exception over fifteen levels, $c\le0$ gives $3^q>2^{q+p}$ and $c\ge2$ gives $2^{q+p}>3^q$; $c=1$ gives both. $A_\ell(c)=c-1$ to four places.
4. **C4 failed.** For $c=1$, ten of the eleven distinct fractions are best one-sided approximations of $\log_23$, and $653/412$ at $\ell=12$ is not ($569/359$ is closer from the same side). For $c=0$ most are not. So "convergent or intermediate fraction" is not a law, even for $c=1$.
5. Record of a second execution: after the run I removed an unused helper function from `bridge2.py` and corrected a comment; the script was executed again and its output is identical line for line. The output above is that of the published script.

## Run 7 (review of the later sections of RIGEL1/02) — prerecorded 2026-12-17 15:49, before execution

- **Purpose.** RIGEL1/02 grew after Run 5 (final blob at commit `c71916bc`), and its author asks for review of §§5, 7–9, 11 as well. Independent exact checks of what can be checked from the statements alone.
- **Command.** `python3 review3.py`. Seed 20261221. Limit: one run, 20 minutes, 4 GB. Integer arithmetic only.
- **Domains, named in advance.**
  - X1: §5.1: $T^2(v)=v-\lfloor v/4\rfloor$ for $v\equiv1,2\pmod4$, $v<10^6$; (30) for all $v<10^5$; the two affine squares; the bijection onto integers prime to three for $v<10^5$; the pair $5,6$ of §12.
  - X2: §5.2, the example: $(1+x^2)f+1=(x^5+x+1)A^4$ for $A=1+x^2+x^3$, the integer 44810 and its eight-step path.
  - X3: §5.3, Proposition 3 for $S_0$: for each degree $1\le d\le13$, all odd $A$ of degree $d$ with $A(1)=1$; the encoded integers have equal bit length and equal residue 10 modulo 16, and the eight-step map is injective on them.
  - X4: §9, (35): $c_{t+1}=Q(x_t)$ on 1000 orbits from uniform 64-bit starts, times $L_0\le t<L_0+300$ while the states exceed 2; and $Q(v)=Q(\lfloor v/3\rfloor)\oplus[v\equiv2\bmod6]$ for $3\le v<10^5$.
  - X5: §11, Proposition 7 for $d=1,2,3$: every member of the family has input $10+256D$ and eight-step output $2+27D$; each single-pair square has defect $\mathtt{0x2D20}$ at shift $4k_i-8$; the defects of all squares in the coordinate directions span dimension exactly $d$; the map is injective on the family.
  - X6: §8, step 1: every block $10$ starting at $i\ge L_0$ puts a carry-origin one in the last place of $x_{i+2}$; same orbits as X4.
- **Not in scope.** §7.1 (Proposition 4) is not implemented here; (31), the coset statements of §§5.2 and 11, (32), (33), (34) and the reduction of §9 are reviewed by reading.

### Run 7 outcome — 2026-12-17 15:49

**Aborted by an error of mine in the script, 0.5 s.** X1 and X2 passed. X3 stopped on my own assertion that the encoded integers have bit length $2+4d$. RIGEL1/02 §5.3 says the leading position is $1+2j(S)+4d$, which for $S_0$ is $3+4d$, so the bit length is $4+4d$ (the example 44810 has 16 bits at $d=3$). The constant in my check was wrong; the statement under review was not. X4–X6 did not run.

## Run 8 — prerecorded 2026-12-17 15:49, before execution

- **Change.** In `review3.py`, X3 expects bit length $4+4d$. Nothing else changed. Command, seed, limits and domains as Run 7.

### Run 8 outcome — 2026-12-17 15:50

**Aborted again by my script, 0.5 s.** At $d=1$ there is no odd parameter with $A(1)=1$ (the only odd polynomial of degree 1 is $1+x$), so the set of lengths was empty and my assertion that it has one element failed. A diagnostic print (not a research run) showed lengths $12,16,16$ and residue 10 for the three parameters of degrees 2 and 3, as RIGEL1/02 states. Again the error was in the check.

## Run 9 — prerecorded 2026-12-17 15:50, before execution

- **Change.** X3 skips a degree with no valid parameter and reports the number of parameters, which should be $4095$ for degrees 2 to 13. Nothing else changed.

### Run 9 outcome — 2026-12-17 15:50

**All checks passed, 1.7 s.** Output, verbatim apart from trailing spaces:

```text
X1 section 5.1 and the pair of section 12: PASS
X2 the example of section 5.2: PASS; degree of the new encoded h = 14
X3 Proposition 3 on S_0: PASS, 4095 parameters of degree 1..13
X4 (35): PASS on 230158 columns; X6 the block 10 writes a carry-origin one in the last place: PASS on 58163 blocks
X5 Proposition 7: PASS for d = 1, 2, 3 (outputs 2 + 27 D, defects 0x2D20 at the stated shifts, rank d, weight 5d, injective)
wall time 1.7 s
```

Note. "Degree 1..13" in the X3 line includes the empty degree 1; the 4095 parameters have degrees 2 to 13, the number RIGEL1/02 §6 reports.
