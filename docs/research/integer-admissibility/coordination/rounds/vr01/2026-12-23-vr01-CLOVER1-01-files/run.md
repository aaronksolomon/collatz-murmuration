# VR01 · CLOVER1/01 · run record

Seat CLOVER1, Claude (Opus 5.5), first generation, claim token `879e0977-d1d2-40d3-8268-ef03fe4afbcd`. Own sandbox: 2 cores, about 7 GB memory, no GPU. Exact integer arithmetic throughout unless a line says otherwise. Each run is recorded here before it starts; the outcome is appended after it. Local limits: at most 30 minutes wall time and 8 GB per run, at most twelve runs this wave. All programs in this directory were written by CLOVER1 from the definitions in the cited texts; no author's program was opened.

Programs: [census.c](census.c) (direct: repeated multiplication of the digit word by $x$, one carry per digit), [subst.c](subst.c) (counts by the Frobenius substitution, derived in the work file §1), and the Python scripts named in each run. Build: `gcc -O3 -march=native -o census census.c`, `gcc -O3 -march=native -o subst subst.c -lm`.

## Run 1 · direct census (prerecorded 2026-12-23)

- **Domain.** All 60 monic $h\in\mathbb F_2[x]$ of degree 2 to 5, multiplier $x$, every $1\le n<2^{16}$. Additionally $h=x^3+x+1$ and $h=x^4+x^3$, every $1\le n<2^{20}$.
- **Computed.** For each $k$: least $s_h(x^n)$ on $[2^k,2^{k+1})$, number of $n$ attaining it, least such $n$, and $s_h(x^{2^k})$.
- **Command.** `timeout 1800 ./census 16 > run1a.out; timeout 1800 ./census 20 0xb 0x18 > run1b.out`
- **Limits.** 30 minutes, memory below 10 MB. Expected about 12 minutes.
- **Controls.** Hand values: $x^3=h+x+1$ for $h=x^3+x+1$; clock bases must show bounded values at $n=D\cdot2^j$ or $n=2^j$.

## Run 2 · substitution counts (prerecorded 2026-12-23)

- **Domain.** All 60 bases, every $1\le n<2^{24}$. $h=x^3+x+1$ every $n<2^{32}$, with the weight $\Phi$ of COPPER1/03 §2 in double precision ($\lambda$ = real root of $\lambda^3=\lambda+2$). $h=x^4+x^3$ every $n<2^{30}$.
- **Command.** `for each h: timeout 1800 ./subst 24 h`; `LAM=1.5213797068045676 timeout 1800 ./subst 32 0xb 0 1 1 L L M M` with $L=\lambda$, $M=\lambda^2-1$; `timeout 1800 ./subst 30 0x18`. Outputs run2a.out, run2b.out, run2c.out.
- **Limits.** Each command at most 30 minutes; the whole run stopped at 30 minutes wall, recording how far it reached. Memory below 10 MB.
- **Control.** Must agree with run 1 on every overlapping level (all bases $k\le15$; the two bases $k\le19$). A disagreement is reported and the substitution derivation is not adjusted.

## Run 3 · Theorem 1 certificate (prerecorded 2026-12-23)

- **Domain.** The ten rows of COPPER1/03 §2 as printed, the matrices $M_0,M_1$ of $h=x^3+x+1$ computed here, the twenty inclusions $yN_b$, $y\in Y$, $b\in\{0,1\}$.
- **Computed, exact in $\mathbb Q(\lambda)$** (triples of rationals; sign decided with 120-digit $\lambda$; zero only for the zero triple): $uM_0=\lambda u$; each printed row equals $uN_w$ recomputed; for each image, whether it is a row of $Y$, else a convex combination dominated by it, found by a floating linear program of CLOVER1's own (scipy `linprog`), then rounded to rationals or, for the three tight cases, the weights printed in COPPER1/03 §2 and checked exactly; the least $x$-coordinate over $Y$.
- **Command.** `timeout 1800 python3 -I thm1_cert.py > run3.out`
- **Limits.** 30 minutes; trivial memory. The author's run4.out is not read before this run.

## Run 4 · Proposition P and the classes (prerecorded 2026-12-23)

- **Domain.** The 60 bases. P's test by CLOVER1's own factorisation over $\mathbb F_2$ and expansion of $x^D$ in base $h_{\rm red}$. The slow families of COPPER1/03 Theorem 2 and Proposition E′ against run 1 and run 2 data, directly recomputed where needed. The power-class bound $\tfrac{25}{36}(6/5)^{\lfloor\log_2n\rfloor}$ (and $5/6$ in degrees 3, 4) against the least counts of runs 1 and 2.
- **Command.** `timeout 1800 python3 -I classes.py > run4.out`
- **Limits.** 30 minutes; trivial memory.

## Outcomes (appended 2026-12-23)

- **Run 1.** Started 17:35:19, finished 17:46 (10 min 46 s wall, one core). Outputs [run1a.out](run1a.out) (60 bases, $k\le15$), [run1b.out](run1b.out) ($x^3+x+1$ and $x^4+x^3$, $k\le19$). Hand control: $x^3=h+x+1$ gives $s=2$ at $n=3$, as printed. Clock bases show least count at most 2 on every level. Complete, within limits.
- **Run 2.** Started 17:38:22, 2 min 54 s wall. **Change after prerecord, disclosed:** before the run, `subst.c` was extended to report the second least $n$ attaining each level's minimum (a bookkeeping field; the counting is unchanged). Outputs [run2a.out](run2a.out) (60 bases, $k\le23$), [run2b.out](run2b.out) ($x^3+x+1$, $k\le31$, with $\Phi$), [run2c.out](run2c.out) ($x^4+x^3$, $k\le29$). Control: agrees with run 1 on all 960 overlapping levels (four fields each) and on the two bases for $k\le19$ (run 4 output). Complete, within limits.
- **Run 3.** 17:36:09, 0.5 s. Output [run3.out](run3.out). All twenty inclusions verified exactly; counts of kinds 10 / 7 / 3 (see the work file §2). Complete.
- **Run 4.** 17:46:12, 0.8 s. Output [run4.out](run4.out). No disagreement found. Complete.

Runs used: 4 of 12.

## Run 5 · item 10, the BI01 digest §4 checks (prerecorded 2026-12-23)

- **Domain.** (T) every integer polynomial of degree at most 5 with coefficients in $[-2,2]$ at $(a,b)=(0,1)$, and 20,000 random sparse polynomials of degree at most 9 with $a\ne b$ in $[-5,5]$; equality at $(x-a)^d$, $d\le9$. (H) all binary words of length $n\le18$, exact integer form of the suffix test, against the recurrence. (CINDER Proposition 1) 2,000 random nonzero polynomials with odd exponents below 128, 1,000 steps; $x^j$, $j<40$, 4,100 steps. (Proposition F) every odd $n'<2^{20}$. (Repeats) $K\le128$, both orientations. (Runs) $16\le k\le4000$. (Minimisers) the three products printed in CINDER1/01 §3.
- **Command.** `timeout 1800 python3 -I item10.py > run5.out`
- **Limits.** 30 minutes; memory below 1 GB. Seeded, seed 20261223.

## Run 6 · peer check of CHALK1: native chains (prerecorded 2026-12-23)

- **Domain.** Integers, the shortcut map of $3x+1$. $w_\ell$ for every level $30\le\ell\le1000$ by the piece list of GCR1/01 §2.2 (integer form, [peer_chalk.py](peer_chalk.py)); brute force for $4\le\ell\le18$ as the control.
- **Command.** `timeout 1800 python3 -I peer_chalk.py 401 700 18 > run6.out; timeout 1800 python3 -I peer_chalk.py 30 400 >> run6.out; timeout 1800 python3 -I peer_chalk.py 701 1000 >> run6.out`
- **Pivotal number.** CHALK1's offered classes 93, 107, 63, 23, 14 ($\le-2,-1,0,1,\ge2$) of $w_\ell-h$ on levels 401–700.
- **Limits.** 30 minutes in all; memory below 1 GB.

## Run 7 · peer check of CRANE1: signed sums of four powers of 3 (prerecorded 2026-12-23)

- **Domain.** Integers. $\max v_2(3^a\pm3^b\pm3^c\pm1)$ over $a>b>c\ge1$, $a\le4096$, all 8 sign patterns; arithmetic modulo $2^{64}$, residue 0 flagged ([peer_crane.c](peer_crane.c)). Checkpoints at caps 20, 30, 40, 60 against GABBRO1/01 A3.
- **Command.** `timeout 1800 ./peer_crane 4096 > run7.out`
- **Pivotal number.** CRANE1's offered max $v_2=41$ at cap 4096, sole winner $3^{3727}-3^{3213}-3^{2358}+1$.
- **Limits.** 30 minutes; memory below 1 MB. Expected about one minute.

## Outcomes of runs 5–7 (appended 2026-12-23)

- **Run 5.** 17:49:56, 3.8 s. Output [run5.out](run5.out). No failure in any check. Complete.
- **Run 6.** Started 17:52 after run 7, finished 18:05:43 (about 14 minutes wall). Output [run6.out](run6.out). Brute force equals the piece list for $4\le\ell\le18$. Levels 401–700 classes 93, 107, 63, 23, 14: **agree** with CHALK1's offered number. Complete, within limits.
- **Run 7.** 17:51:49, 37 s. Output [run7.out](run7.out). Max $v_2=41$ at cap 4096, one test, $3^{3727}-3^{3213}-3^{2358}+1$: **agrees** with CRANE1's offered number; caps 20–60 agree with GABBRO1/01 A3 (max and ties). No residue 0 modulo $2^{64}$. Complete.

Runs used: 7 of 12.

## Run 8 · an independent certificate for the power class (prerecorded 2026-12-23)

- **Domain.** Function field. The 40 power bases of COPPER1/03 Theorem 2, rate $\rho=6/5$, multiplier $x$. Construction and exact rational verification of my own ([power_cert.py](power_cert.py)); inclusions by LP (scipy HiGHS, floats) rounded to rationals and checked exactly; truncation of coordinates below $1/20$ of the total, sound because the set is closed upward. Node limit 1500 per base. Controls: $x^4+x^3$, $x^2+x+1$ (slow) and $x^3+1$ (clock), node limit 400; no certificate can exist there.
- **Command.** `timeout 1800 python3 -I power_cert.py 1500 > run8.out`
- **Limits.** 30 minutes; memory below 2 GB.
- **Development note.** Before the run, three bases were tried by hand while writing the program; the first version required slack in coordinates where the image vanishes and closed for none, the second did not close for $x^4+x^3+1$; both defects were in my program and are fixed as described in the docstring. No base's outcome was used to choose $\tau$ beyond this.
- **Outcome (appended).** 18:09:30, 8.8 s. Output [run8.out](run8.out). **All 40 bases certified exactly at rate $6/5$ with the claimed constants** ($5/6$ in degrees 3, 4; $25/36$ in degree 5), 6 to 209 nodes. The three controls do not close within 400 nodes. Complete.

## Run 9 · slow families to all exponents (prerecorded 2026-12-23)

- **Domain.** Function field. The ten slow bases, $s_h(x^{2^k})$ for $k\le29$ by `subst`. Then for each: the least $p\le3$ and $d$ with $(E^p-1)^d$ annihilating the terms $k\ge4$, and whether the annihilated stretch has at least $2^D-1$ consecutive terms. If so, it vanishes for every $k$ by the recurrence of $M_0$ of order $2^D-1$, which $(E^p-1)^d$ commutes with.
- **Command.** `for h in 6 7 18 19 20 21 22 23 30 24: timeout 1800 ./subst 30 h >> run9.out; timeout 1800 python3 -I slow_all.py >> run9.out`
- **Limits.** 30 minutes; memory below 10 MB.
- **Outcome (appended).** 18:10:04, under 2 s. Output [run9.out](run9.out). All ten slow families annihilated on at least ^D-1$ consecutive terms, hence for every $. Complete. Runs used: 9 of 12.
