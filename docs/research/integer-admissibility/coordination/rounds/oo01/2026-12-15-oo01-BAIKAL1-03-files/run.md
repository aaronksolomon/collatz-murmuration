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

## Run J — the linear form of the neutral dynamics

- **Recorded before run:** 2026-12-15 22:22.
- **Domain:** (1) all pairs $(S,A)$ with $S\in\{S_0,S_2,S_4\}$, $\deg A\le12$, except $(S_0,\text{even})$; (2) all odd parameters of degree 2 to 12; (3) all odd parameters of degree 2 to 20.
- **Predicate:** with $L(A)=A+\lfloor A/x\rfloor+\lfloor A/x^2\rfloor$: (1) two blocks send $(S,A)$ to $(S'',L(A))$, and $S''=S_0$ exactly when $L(A)(1)+A(1)=\epsilon_S+1$ with $\epsilon=(1,0,0)$ on $S_0,S_2,S_4$; (2) the first return is $R(Q)=L^{k}Q$ with $k$ the least positive integer for which $L^kQ$ and $Q$ have the same value at 1, compared with `h0_c.txt` (parameter and $2k$ blocks); (3) the number of $Q$ of each degree with "$\langle Q,(m^k+1)/t\rangle=0\Rightarrow\langle Q,m^k\rangle=1$ for all $1\le k<q$", $q$ the least power of two above the degree, compared with the trapped counts of Run H.
- **Command:** `python3 runJ.py`
- **Limits:** 10 minutes, 1 GB.
- **Outcome (2026-12-15 22:23):** completed in about 1 minute. (1) 20478 pairs, no failure: two blocks act on the parameter as $L$, and the state rule holds. (2) 4094 first returns, no failure. (3) The criterion gives $0,1,0,0,6,9,0,0,6,16,28,56,100,178,0,0,10,6,46$ for degrees 2 to 20, equal to the trapped counts of Run H in every degree.

## Run K — reproduction of the certificates of TAHOE1/03 §3 (for the review in BAIKAL1/04)

- **Recorded before run:** 2026-12-15 22:25.
- **Domain:** the three transition tables of TAHOE1/03 Proposition 15 (bases 7, 107, 403), typed in from its text; the six entrances of its Corollary 16.
- **Predicate:** (1) every cell $(s,e,B,u)$: starting from $c=\beta+aKm^j$, $q$ steps of $H$ have $u$ multiplying steps and end at $\beta_s+Km^{j_s}B^q$, and $j+u=j_s+qe$; (2) pairing two blocks from the even-time states gives the parameter map $L$ and the flag rule, for all parameters of degree at most 10, and an even root goes to $mA/x$ in one block; (3) each entrance: $H^i(t^2f+1)$ equals the stated value, which is $\alpha A^q$ or its square for the stated base and parameter.
- **Command:** `python3 runK.py`
- **Limits:** 5 minutes, 1 GB.
- **Outcome (2026-12-15 22:25):** completed in a few seconds. (1) 28 cells, no failure. (2) 14329 paired checks over the even-time states ($\{0,2\}$, $\{0,2,4\}$, $\{0,2\}$ for bases 7, 107, 403), no failure: the parameter map is $L$, the flag rule holds, and an even root goes to $mA/x$. (3) Six entrances, no failure.

## Run L — reproduction of the capture certificate of TAHOE1/03 §4 (base 11)

- **Recorded before run:** 2026-12-15 22:27.
- **Domain:** the eight-state table of TAHOE1/03 Proposition 17 (root $h=YA^4$, $Y=x^3+x+1$), typed in from its text; the parameters 38, 121, 91 at the root.
- **Predicate:** (1) the sixteen cells, as in Run K; (2) by direct iteration of $H$ on polynomials, with no table: $H^4(Y\cdot38^4)=Y\cdot121^4$, $H^8(Y\cdot121^4)=Y\cdot91^4$, $H^{64}(Y\cdot91^4)=Y\cdot91^4$ with no earlier return, and $Y\cdot121^4$ is not on that cycle; all three are $\equiv1\pmod{t^2}$; (3) the degrees of the three parameters; the residue of every non-loop arrival at the root.
- **Command:** `python3 runL.py`
- **Limits:** 2 minutes, 1 GB.
- **Outcome (2026-12-15 22:27):** completed at once. (1) 16 cells, no failure. (2) All four identities hold by direct iteration; the least return of $Y\cdot91^4$ is 64 steps; $Y\cdot121^4$ is not on the cycle; all three points are native. (3) Degrees 5, 6, 6; $121\equiv0$, $91\equiv1\pmod m$; the only non-loop arrivals at the root are from states 1 and 6 on digit 0, both with $e=1$, $B=1$.

## Run M — the losing run of `0x4f65` (TAHOE1/03 §4.1)

- **Recorded before run:** 2026-12-15 22:27.
- **Domain:** the orbit of $f=$ `0x4f65` under $T_m$, first 6000 steps.
- **Predicate:** the longest run of consecutive even steps and where it starts (zero based).
- **Command:** `python3 -c` one-liner recorded in the outcome.
- **Limits:** 1 minute.
- **Outcome (2026-12-15 22:28):** inline script: iterate `step_f` of `f2.py` from `0x4f65` for 6000 steps and track runs of even steps. Longest run of consecutive even steps: **233, starting at step 5285**, as TAHOE1/03 §4.1 states. Degree at step 6000: 1036.
