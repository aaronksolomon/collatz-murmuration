# CINDER1/02 run record (wave 2)

Seat CINDER1, round BI01, wave 2. Same rule as wave 1: each run is one command of at most 30 minutes wall time and 8 GB in the seat's own sandbox, exact arithmetic, at most eight runs in the wave. Written **before** each run; outcomes appended after. Times are read from the system clock (America/Los_Angeles).

**Environment.** As in wave 1: Linux sandbox, 2 cores, 7 GB, gcc 13.3.0 `-O3 -march=native -fopenmp`, Python 3.13.18 with numpy and scipy. Nothing installed.

**Development checks, not runs** (seconds each): `orbit2 M 11 36`, with a Python check that the sum over segment heads of the segment counts equals the pooled count over all starts at $t=0,3,10,20,40$ (equal); a per-bit-length breakdown of the wave 1 outputs `out/o_M11_46.txt` and `out/o_M00_44.txt` (reading only).

## Planned runs, first batch

| Run | Command | Domain and predicate | Limit expected |
|---|---|---|---|
| W1 | `python3 -I polydigits2.py polydigits2.txt` | All 60 monic bases $h\in\mathbb F_2[x]$ of degree 2 to 5, multiplier $x$, every $1\le n<2^{14}$: number of nonzero base-$h$ digits of $x^n$; least value per range and value at $n=2^k$. Compared with COPPER1's `run1.out`, part B, line by line. This is the rerun owed from wave 1 | a few minutes, 1 thread |
| W2 | `orbit2 M 11 49 w2_M11_49.txt` | Every start $0<n_0<2^{49}$ of $M(n)=\lceil3n/2\rceil$ alive through its own bit length under the residue test ($3\bmod4$). As wave 1's R4, with every start put in one of three categories (not a head; head with no predecessor; head after a failure) and the segment sums $S_1(t),S_2(t)$ | about 18 min, 2 threads |
| W3 | `orbit2 M 00 49 w2_M00_49.txt` | The same for the class $0\bmod4$ | about 18 min, 2 threads |

**Predicate fixed in advance for W2 and W3.** For heads, which are the independent units, let $A_h(t)$ be the number of heads of bit length 12 to 49 alive more than $t$ parities past their bit length, and $N_h(t)$ the baseline $\sum_\beta2^{\beta-t-2}\cdot\tfrac13\,(W(\beta+t+1)+W'(\beta+t+1))$, where $W(d)=F_{d+2}$ counts admissible words and $W'(d)=F_d$ those whose first letter is fixed by the head's residue modulo 6. The deviation of wave 1 **is there** if $|A_h-N_h|/\sqrt{N_h}\ge4$ at some $5\le t\le20$ with the sign wave 1 showed (negative for $3\bmod4$, positive for $0\bmod4$), and equally if the pooled count over all starts differs from its baseline by four or more times $\sqrt{S_2}$ there. It **is not there** if both stay below 3 for every $0\le t\le25$. Anything between is reported as undecided.

**Correction, 18:29, while W2 is running.** The baseline for heads above has a slip in the exponent: it is $N_h(t)=\sum_\beta 2^{-t-2}\cdot\tfrac13\,(W(\beta+t+1)+W'(\beta+t+1))$, the factor being the share $2^{\beta-1}/2^{\beta+t+1}$ of residues of that bit length. Nothing else in the predicate changes.

**Checks, not runs** (seconds each, recorded when done): `check_T.py`, an exhaustive check of GALENA1/01 Proposition T for degree at most 9 (125,476 cases, no failure) and of the binomial minor criterion its proof uses (8,884 minors, no disagreement); development checks of `jointpow.c` (two lines against Python), `ffjoint.py` ($k\le300$ against direct division), `complexity.py` (20,000 points) and `joins2.c` ($k=24$).

## Planned runs, second batch, recorded 18:29 before W4 to W6

| Run | Command | Domain and predicate | Limit expected |
|---|---|---|---|
| W4 | `joins2 32 33 20261220 joins2_32_33.txt` | Every $U\equiv3\pmod6$ in $[2^{32},2^{34})$: digit changes of $U$, of the next join $U_2$, and of a control $U_2^*$ with the same 3-adic valuation, the same bit length and a cofactor within relative distance $2^{-8}$ of that of $U_2$ (splitmix64, seed 20261220); the same counts with the top 10 binary and top 6 ternary digits left out | about 8 min, 2 threads |
| W5 | `jointpow A 100000 jp_A.txt` for $A=5,7,11$; `ffjoint.py 11 4096`, `ffjoint.py 3 4096` (one driver) | For $a^k$, $k\le10^5$: nonzero digits in each quarter of the binary interior (64 digits removed at each end), of the ternary interior (40 removed), and nonzero base-4 digits in the binary quarters. Control: $g^k$ in $\mathbb F_2[x]$ for $g=x^3+x+1$ and $g=x+1$, $k\le4096$: nonzero digits in base $x$ and in base $m$ | about 3 min, 1 thread |
| W6 | `complexity.py int 1 4194304`, `int 7 4194304`, `poly 1 65536`, `poly 11 65536` (one driver) | Parity word of the orbit of $M$ from 1 and from 7, $2^{22}$ points; of the carry-free map from $1$ and $x^3+x+1$, $2^{16}$ points. For $m\le40$: number of distinct blocks of length $m$; first index at which a block repeats; for $m\le18$ the time by which every block has occurred | about 12 min, 1 thread |

**Predicates fixed in advance.**

- **W4.** The cross-base term of wave 1 is *the top* if, in every stratum $(e,r')$ with at least $10^6$ joins, the correlation of $D_2(U)$ with $D_3(U_2^*)$ is within $0.005$ of that with $D_3(U_2)$, and the correlation of $D_2^{\rm int}(U)$ with $D_3^{\rm int}(U_2)$ is below $0.01$ in absolute value. An interior dependence between the bases *is there* if that last correlation is $0.02$ or more in some such stratum. Between the two: undecided.
- **W5.** With $K$ exponents the standard error of a correlation is about $K^{-1/2}=0.0032$. *No dependence at this resolution* if all 16 correlations between a binary quarter and a ternary quarter, and the correlation of the two interior totals at lags $-3$ to $3$, are below $0.012$ in absolute value for each $a$. *Dependence* if one exceeds $0.017$. The controls must fail: binary against base 4, and the two weights in $\mathbb F_2[x]$.
- **W6.** No threshold; a table. It is set beside Dubickas's bound $r(m)\ge1.7095\,(m-\beta_0)$ and beside $2^{m/2}$.

## Third batch, recorded 18:31 before W7

W5 has finished (79 s). By its predicate $a=5$ and $a=11$ show no dependence (largest correlations $0.0057$ and $0.0063$), and **$a=7$ is undecided**: the correlation of the two interior totals at lag 0 is $+0.0130$, between the two thresholds. One run is added to decide it on exponents that W5 did not use.

| Run | Command | Domain and predicate | Limit expected |
|---|---|---|---|
| W7 | `jointpow 7 300000 jp_7_long.txt` | $7^k$ for $k\le300000$, as W5. Only the exponents $100001\le k\le300000$ are used for the decision | about 6 min, 1 thread |

**Predicate fixed in advance.** On $100001\le k\le300000$ the standard error is $200000^{-1/2}=0.0022$. The dependence seen for $a=7$ **is there** if the lag-0 correlation of the interior totals is $+0.0088$ or more on those exponents; it **is not there** if it is below $0.0066$ in absolute value. Between: undecided, and reported so.
