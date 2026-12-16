# BAIKAL1/03 run record

Times are America/Los_Angeles, from the sandbox clock. Environment: seat's own cloud sandbox, 2 CPU cores, C (gcc -O3) and Python 3 standard library, exact arithmetic over $\mathbb F_2[x]$ with polynomials as bit masks. Every run is under the round's standing bound (30 minutes, 8 GB). Entries are recorded before the run and the outcome is appended. The transition table is the one of BAIKAL1/01 Proposition 2, typed in again here and checked against the Python table of BAIKAL1/01 in Run H0.

## Run H0 — the C first-return map against the Python transducer

- **Recorded before run:** 2026-12-15 22:05.
- **Domain:** odd parameters $A$ of degree 2 to 12 at $S_0$.
- **Predicate:** the first return $R(A)$ and its number of blocks computed by `rd.c` equal those computed with the table of `../2026-12-14-oo01-BAIKAL1-01-files/runB.py`.
- **Command:** `./rd check 12 > h0_c.txt; python3 h0.py 12 > h0_py.txt; cmp h0_c.txt h0_py.txt`
- **Limits:** 2 minutes, 1 GB.
- **Outcome (2026-12-15 22:05):** identical output, 4094 lines. (After this check one line of the exit-time bookkeeping was corrected; the check was repeated and is unchanged, since it does not print exit times.)

## Run H — the first-return maps $R_d$, $2\le d\le30$

- **Recorded before run:** 2026-12-15 22:05.
- **Domain:** for each degree $d$ from 2 to 30, all $2^{d-1}$ odd parameters of degree $d$ at $S_0$; multiplier $m=x^2+x+1$; an orbit is followed until it reaches an even parameter (it then takes the loop) or closes.
- **Predicate:** number of trapped parameters; all-odd cycles with their periods in returns and in blocks; trapped parameters by residue modulo $m$ and by value at $x=1$; number of odd multiples of $m$, how many are trapped (Conjecture E), and their longest exit time; longest tail.
- **Command:** `./rd levels 30`
- **Limits:** 25 minutes, 6 GB.
- **Outcome (2026-12-15 22:08):** completed in 34 s; full table in `h_levels.txt`. (1) **No odd multiple of $m$ is trapped at any degree $2\le d\le30$** ($2^{d-3}$ of them at each degree; 178956970 in all). (2) **The longest tail is 0 at every degree: every trapped parameter at $S_0$ lies on a cycle of $R_d$.** (3) Trapped parameters exist exactly at $d=3$, $6\le d\le7$, $10\le d\le15$, $18\le d\le30$; none at $d=2,4,5,8,9,16,17$. (4) Every all-odd cycle at degree $d$ has $8,16,32,64$ blocks for $d$ in those four bands: $2^{\lfloor\log_2d\rfloor+2}$ blocks. Periods in returns range from 1 to 26. (5) Trapped counts by degree: 1; 6, 9; 6, 16, 28, 56, 100, 178; 10, 6, 46, 112, 304, 528, 1346, 2052, 4788, 9234, 18784, 37566, 74662. The trapped parameters are spread over the residues $1,x,x+1$ modulo $m$ about evenly and none is $0$. (6) Longest exit time of any odd parameter: at most 23 returns.

## Run I — injectivity of the first return, and its image by residue

- **Recorded before run:** 2026-12-15 22:08.
- **Domain:** all odd parameters of degree $d$ at $S_0$, $2\le d\le28$.
- **Predicate:** $R$ is injective on them; its image contains no multiple of $m$; it contains every parameter $\equiv1\pmod m$ of degree $d$; count of image points in the classes $x$ and $x+1$.
- **Command:** `./rd inj 28`
- **Limits:** 10 minutes, 2 GB.
- **Outcome (2026-12-15 22:11):** completed in under 1 minute; table in `i_inj.txt`. **No collision at any degree $2\le d\le28$**: $R$ is injective there. The degree is preserved in every case. The image contains no multiple of $m$, contains all $2^{d-2}$ parameters $\equiv1\pmod m$, and about half of each of the classes $x$ and $x+1$. About half of the images are even.
