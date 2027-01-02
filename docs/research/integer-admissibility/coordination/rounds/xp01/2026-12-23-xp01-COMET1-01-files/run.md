# COMET1/01 run record (XP01 wave 1)

Bounded exact computation under the [XP01 resource rule](../AGENTS.md#resources): at most 30 minutes wall time and 8 GB per run, at most twelve runs in the wave, own sandbox (2 cores, 7 GB), Python 3.13, numpy 2.5, scipy 1.18. Each run is recorded here before it starts; the outcome is appended after it ends. Library: [census.py](census.py).

## Run 1 — prerecorded 2026-12-23, before execution

- **Purpose.** Validate the library before any census. (a) The single-digit substitution (COPPER1/03 D′) for multiplier $x$ against direct computation of $x^n$ in base $h$. (b) The pair substitution (Proposition D″ of COMET1/01, new here) for multipliers $g$ with $\deg g\le\deg h+1$ against direct computation of $g^n$. (c) Reproduce the published degree 2–5 partition over $\mathbb F_2$ (10 clocks, 10 slow, 40 power; COPPER1/03 Theorem 2, GALENA1/03 §2) with this file's clock test, family search and capped-row certificate, and the least counts of COPPER1/03 for $x^3+x+1$.
- **Domain.** (a) $\mathbb F_2$, all 60 monic bases of degree 2–5, $n<2^{9}$; $\mathbb F_3$ and $\mathbb F_5$, all monic bases of degree 2 and 3, $n<200$. (b) $\mathbb F_2$, every monic $h$ of degree 2–4 and every monic $g$ of degree 1 to $\deg h+1$, $n<130$; $\mathbb F_3$, degree 2 bases and multipliers of degree 1–3, $n<60$. (c) $\mathbb F_2$, degree 2–5, multiplier $x$: least counts for $k\le16$, certificate at rate $6/5$, scale 36, cap 2, at most 6000 rows; polynomial families along prefixes below 32 and primitive words of length at most 3.
- **Command.** `python3 run1.py > run1.out`. Exact integers throughout, except least counts (float64 with integer entries, exact while below $2^{53}$, which is checked).
- **Limits.** 30 minutes, 8 GB. Run 1 of at most 12.
- **Predicates fixed in advance.** (a), (b): no disagreement; any disagreement stops the census. (c): the partition and the $x^3+x+1$ least counts agree with the published ones; disagreement is reported and investigated before any new census.

**Outcome of run 1** (2026-12-23; 94 s for the completed execution). Output: [run1.out](run1.out). Two earlier starts of the same script were stopped by me without results being used: the first stopped on a library error (no state for a leading base-$q$ digit other than 1), the second was too slow in part (b) (generic direct powering). Both were fixed in the library before the final start; the domain and predicates are unchanged. (a) 67,674 comparisons over $\mathbb F_2,\mathbb F_3,\mathbb F_5$, no disagreement. (b) 166,152 comparisons over $\mathbb F_2$ (direct route by carryless integer arithmetic, itself spot-checked against the generic route) and 20,709 over $\mathbb F_3$, no disagreement. (c) Partition: 10 clocks, 9 slow of degree 1, 1 slow of degree 2 ($x^4+x^3$), 40 power, base by base as COPPER1/03 Theorem 2 and GALENA1/03 §2; least counts of $x^3+x+1$ for $k\le16$ equal to COPPER1/03's. All predicates hold. The power constant for $x^5+x+1$ is $23/36$ here against GALENA1's $25/36$ (a different row set; both positive).

## Run 2 — prerecorded 2026-12-23, before execution

- **Purpose.** The census of question 1 beyond degree 5: every monic $h\in\mathbb F_2[x]$ of degree 6 and 7, multiplier $x$. Class of each (clock by P; power by a verified capped-row certificate; slow by a proved quasi-polynomial family; otherwise undecided), least counts, and three growth rates per base: along $n=2^j$ (the Frobenius rate), the least over families $1w^j$ for primitive words $w$ of length at most 5, and the measured ratio of least counts.
- **Domain.** 192 bases. Least counts for $k\le16$. Certificate at rate $6/5$, scale 36, cap 2, at most 6000 rows. Families: prefixes below 32, primitive words of length at most 3, degree at most 4. Rates by power iteration, 400 periods.
- **Command.** `python3 run2.py > run2.out`. **Limits.** 30 minutes (internal guard stops new bases at 27 minutes and marks them not reached), 8 GB. Run 2 of at most 12.
- **Predicates fixed in advance.** A class is claimed only from P, a certificate that passes the exact closure recheck, or a proved family. The rates are floating-point estimates and are reported as computed, not proved. Prediction recorded before the run (a guess): degrees 6 and 7 have no additive bases, so no base is slow except possibly some of the form $x^a(x+1)^b$.

**Outcome of run 2** (2026-12-23, 55 s). Output: [run2.out](run2.out). Every base decided. **Degree 6:** 3 clocks, 4 slow (degree 1 families), 57 power. **Degree 7:** 3 clocks, 0 slow, 125 power. Every power certificate passed the exact recheck, constant $25/36$. **The prediction was wrong:** degree 6 has four slow bases, none additive: $x^6+x^3$, $x^6+x^3+1$, $x^6+x^5+x^4+x^3=(x^2+x)^3$, $x^6+x^5+x^3+x+1=(x^2+x+1)^3$. The first two are $A(x^3)$ with $A$ a slow base of degree 2. Rates (computed, floating point): the least rate over the tested words equals the Frobenius rate (word 0) for 39 of 57 power bases of degree 6 and 71 of 125 of degree 7; the least rate per binary digit ranges over $[1.272,1.739]$ (degree 6) and $[1.259,1.750]$ (degree 7).

## Run 3 — prerecorded 2026-12-23, before execution

- **Purpose.** Degree 8 over $\mathbb F_2$, multiplier $x$, the first degree with additive bases beyond 4, and a test of a closure description of the slow class formed after run 2.
- **Closure tested (a guess formed from runs 1–2).** Let $\mathcal S$ be the smallest set of bases containing the non-clock bases "additive plus constant" and the two degree-4 bases $x^3(x+1)$, $x(x+1)^3$, and closed under $u\mapsto u^e$ and $A\mapsto A(x^d)$. Prediction: a non-clock base of degree at most 8 is slow if and only if it is in $\mathcal S$. In degree 8 this predicts 16 slow bases. The four bases $x^a(x+1)^{8-a}$, $a$ odd, are not in $\mathcal S$.
- **Domain.** All 256 monic bases of degree 8. Least counts $k\le15$. Certificate at $6/5$, scale 36, cap 2, at most 6000 rows. Families as in run 2. Rates as in run 2.
- **Command.** `python3 run3.py > run3.out`. **Limits.** 30 minutes (internal guard at 27), 8 GB. Run 3 of at most 12.
- **Predicates fixed in advance.** Classes as in run 2. The closure is refuted by one slow base outside $\mathcal S$ or one base of $\mathcal S$ that is power.

**Outcome of run 3** (2026-12-23, 107 s). Output: [run3.out](run3.out). Degree 8: 2 clocks, 234 power (every certificate rechecked exactly), 16 slow by a proved family (12 of degree 1, 3 of degree 2, $x^8+x^7$ of degree 3) and 4 undecided by the search: $x^8+x^4+x$, $x^8+x^4+x+1$, $x^8+x^2+x$, $x^8+x^2+x+1$, which are additive plus constant and so slow by COPPER1/01 Proposition E. **The prerecorded closure is refuted**, by four slow bases outside it: $x^7(x+1)$, $x(x+1)^7$, $x^3(x+1)^3(x^2+x+1)$, $x(x+1)(x^2+x+1)^3$. No base of the closure is power.

## Checks outside the numbered runs

Short exact checks of identities, each under ten seconds, recorded here because they are cited in COMET1/01.

- **Proposition E″.** For $h=x(x+1)^{D-1}$, $s_h(x^{n_j})$ with $n_0=1$, $n_{j+1}=Dn_j+1$, by direct carryless division: $1,2,\dots,6$ for $D=2,4,8$ ($j\le5$) and $1,2,3,4$ for $D=16$ ($j\le3$).
- **The family $x^{D-1}(x+1)$.** Counts along $n=2^m-1$, $m\le25$, from the substitution matrices, and least counts for $k\le15$, $D=2,4,8$; values quoted in COMET1/01 §3.
- **Closure XP-C2.** [closure.py](closure.py) for degrees up to 10, compared with the classes of runs 1–3: equal sets (34 bases).
- **Factorisations** of the four degree-8 exceptions by sympy over $\mathbb F_2$.

## Run 4 — prerecorded 2026-12-23, before execution

- **Purpose.** (a) The test of conjecture XP-C2 (COMET1/01 §4): all 512 monic bases of degree 9 over $\mathbb F_2$, multiplier $x$; XP-C2 predicts no slow base. (b) Close the four additive bases of degree 8 left undecided in run 3 by a family search with longer periods.
- **Domain.** (a) Least counts $k\le14$; certificate at $6/5$, scale 36, cap 2, at most 6000 rows; family search as in run 2 for any base without a certificate; rates as in run 2. (b) The four bases; prefixes below 64, primitive words of length at most 3, periods $1,2,3,4,6,8,12,16$, degree at most 3.
- **Command.** `python3 run4.py > run4.out`. **Limits.** 30 minutes (internal guard at 27), 8 GB. Run 4 of at most 12.
- **Predicates fixed in advance.** XP-C2 is refuted by one slow base of degree 9. A degree-9 base left undecided is reported as such and does not count for or against.

## Run 5 — prerecorded 2026-12-23, before execution (review of CYGNUS1/01)

- **Purpose.** Independent machine checks for the review of [CYGNUS1/01](../2026-12-23-xp01-CYGNUS1-01-work.md), with code written here from the statements (CYGNUS1's code not used or read). (a) $w_j(1+y+y^2)$ for $j\le12$ (Proposition L(4) and the table). (b) Proposition Q: $s_h(x^{2^k})$ over $\mathbb Z/4$, $h=x^2+x$, $k\le11$, by direct base-$h$ division; and CYG-2 for $j=3$, $k\le11$, and, as a new test, $j=4$, $k\le9$. (c) Proposition S on the model ($h=x$, $g_1=m$, $g_0=1$) over $\mathbb Z/4$: the skew-product identity (1) and the fates (2) for every $A$ with both layers of degree at most 5; part (3): for every cycle of $T$ met from starts of degree at most 6, every fiber point $b$ of degree at most 9 periodic under $\Phi_C$ with period at most the stated bound. (d) §4.2: the maps $T_j$ on $\mathbb Z[(-2)^{1/j}]$, $j=1,\dots,4$, from all nonzero 0/1 digit strings of length at most 14; 3000 steps; escape when a coefficient exceeds $2^{100}$; number of distinct cycles and their lengths.
- **Command.** `python3 run5.py > run5.out`. Exact integers. **Limits.** 30 minutes, 8 GB. Run 5 of at most 12.
- **Predicates fixed in advance.** Agreement with CYGNUS1/01's stated values: (a) $3,5,7,13,27,51,103,203,407,811,1623,3243$; (b) $2+k(k-1)/2$ and, for $j=3$, $1+\sum_{i\le3}\binom{k-1}{i}$; (c) no failure; (d) one cycle of length 2 for $j=1$, two cycles of lengths 1 and 3 for $j=2$, at most one cycle for $j=3,4$ with almost all starts escaping. Any disagreement is reported in the review as a dispute or restriction.

**Outcome of run 4** (2026-12-23, 297 s). Output: [run4.out](run4.out). (b) The longer-period search again closes none of the four degree-8 additive bases. The reason, found afterwards: their families along $2^j$ follow the coefficients of a power series $1/L(\tau)$ with $L$ a primitive cubic in $\tau=x^2$ (for $x^8+x^4+x$ and $x^8+x^2+x$), so the period is 7, which the period list $1,2,3,4,6,8,12,16$ omits. Proposition E still covers them. (a) **Degree 9: 4 clocks, 505 power (every certificate rechecked exactly; constant $5/9$), 0 slow, 3 undecided:** $x^9+x^8$, $x^9+x$, $x^9+x+1$. No slow base was found, so XP-C2 is not refuted. For two of the three undecided bases the measured rate per binary digit is below the certificate rate $6/5$: $x^9+x+1$ about $1.150$ ($=\lambda^{1/3}$ to four digits, $\lambda^3=\lambda+2$) and $x^9+x$ about $1.174$ ($=\varphi^{1/3}$ to four digits), along the word $001$. For $x^9+x^8$ the search exceeded its row limit at rate $6/5$. All three are candidates for the power class at a smaller rate; that is decided in a later run.

**Outcome of run 5** (2026-12-23, about 90 s). Output: [run5.out](run5.out). (a) $w_j(1+y+y^2)$ for $j\le12$ as stated. (b) Proposition Q for $k\le11$ and CYG-2 for $j\le3$ as stated, and CYG-2 also for $j=4$, $k\le9$. (c) No failure of identity (1) or of the fates (2) over 4,096 pairs; part (3) holds for 11 cycles and every fiber point of degree at most 9, periods at most 8. (d) $j=1$: one cycle, length 2; $j=2$: two, lengths 1 and 3, no escape; $j=3$: one cycle of length 2, 16,354 of 16,383 escape; $j=4$: no cycle, all escape. Every predicate holds. The review is [COMET1/02](../2026-12-23-xp01-COMET1-02-rev.md).

## Run 6 — prerecorded 2026-12-23, before execution

- **Purpose.** (a) Question 1 over $\mathbb F_3$ and $\mathbb F_5$, multiplier $x$: the class of every monic base of degree 2–4 over $\mathbb F_3$ and 2–3 over $\mathbb F_5$, least counts, rates. (b) Certify the three degree-9 bases of run 4 at rates below $6/5$.
- **Prediction recorded before the run (a guess).** XP-C2 carried to $\mathbb F_q$: seeds "additive plus constant" (degree $q^k$), $x(x+a)^{q^k-1}$ and $x^{q^k-1}(x+a)$ with $a\ne0$, closed under powers and under composition on the right with $x^d$ and with additive polynomials. Computed by the run before the census. Over $\mathbb F_3$ this predicts slow bases only in degree 3 (and none in degrees 2, 4); over $\mathbb F_5$ none in degrees 2, 3. The $\mathbb F_q$ form of E″ ($x\,(x+a)^q=(x+a)h$ for $h=x(x+a)^{q-1}$) is the reason for including those seeds.
- **Domain.** (a) $\mathbb F_3$: 9, 27, 81 bases; least counts over $3^k\le n<3^{k+1}$ for $k\le10,9,8$. $\mathbb F_5$: 25, 125 bases; $k\le6,5$. Certificate at rate $6/5$ per base-$q$ digit, scale 36, cap 2, at most 6000 rows; family search over prefixes below 32 with leading digit 1, primitive words of length at most 3 ($q=3$) or 2 ($q=5$), periods up to 6. (b) $x^9+x+1$, $x^9+x$, $x^9+x^8$: rates $9/8$, $11/10$, $21/20$, scale 36 and 72, cap 2 and 3, at most 12,000 rows each, at most 6 minutes per base.
- **Command.** `python3 run6.py > run6.out`. **Limits.** 30 minutes (internal guard at 27), 8 GB. Run 6 of at most 12.
- **Predicates fixed in advance.** Classes as in run 2. The $\mathbb F_q$ closure is refuted by one slow base outside it or one power base in it. In (b) a certificate that passes the exact closure check moves the base to the power class.

**Outcome of run 6** (2026-12-23, 23 s). Output: [run6.out](run6.out). (b) **All three degree-9 bases are power**, certified at rate $9/8$ (scale 36, cap 2; 174, 252 and 50 rows; constants $11/18$, $2/3$, $2/3$; closure rechecked exactly). With run 4, **degree 9 has 4 clocks, 508 power, 0 slow**, as XP-C2 predicted. (a) $\mathbb F_3$: degree 2, 5 clocks and 4 power; **degree 3, 3 clocks, 12 slow, 12 power**; degree 4, 7 clocks and 74 power. $\mathbb F_5$: degree 2, 9 clocks and 16 power; degree 3, 9 clocks and 116 power. **The prerecorded $\mathbb F_q$ closure is refuted** in degree 3 over $\mathbb F_3$ by two slow bases outside it, $(x+1)(x+2)^2$ and $(x+1)^2(x+2)$; it is right everywhere else in the domain (no power base inside it, no slow base outside it in degrees 2 and 4 over $\mathbb F_3$ or in degrees 2, 3 over $\mathbb F_5$).

## Run 7 — prerecorded 2026-12-23, before execution

- **Purpose.** Question 1's "multipliers other than $x$": digit counts of $g^n$ in base $h$ over $\mathbb F_2$, by the pair substitution D″, for multipliers of degree 2 to $D+1$ (linear multipliers reduce to $x$, COMET1/01 §1.1).
- **Domain.** $\mathbb F_2$; every monic $h$ of degree $D=2,3$ with every monic $g$ of degree 2 to $D+1$, and $D=4$ with $g$ of degree 2 to 4; $h\nmid g$; one pair from each orbit of the translation $x\mapsto x+1$ (which maps $(g,h)$ to $(g(x+1),h(x+1))$ and preserves all counts). Least counts for $k\le13$; certificate at $6/5$, scale 36, cap 2, at most 4000 rows; family search as in run 2 (the state space has $4^D-1$ states).
- **Command.** `python3 run7.py > run7.out`. **Limits.** 30 minutes (internal guard at 27), 8 GB. Run 7 of at most 12.
- **Predicates fixed in advance.** Classes as in run 2, with P for clocks (its test $g^{D_{\rm red}}\in\mathbb F_2[h_{\rm red}]$). No prediction is made for the share of slow pairs. Undecided pairs are reported as such.

**Outcome of run 7** (2026-12-23, 39 s). Output: [run7.out](run7.out). 345 pairs $(g,h)$ up to translation, all decided: degree 2, 11 clock and 8 slow; degree 3, 30 clock and 70 power, no slow; degree 4, 44 clock, 78 power, 104 slow (65 of degree 1, 39 of degree 2). **For every pair that is not a clock, its class equals the class of $(x,h)$ for the same base** (compared with run 1). No prediction had been made.

### Further checks outside the numbered runs

- **E″ over $\mathbb F_3$ and $\mathbb F_5$** ($h=x(x+a)^{q-1}$, every $a\ne0$): counts $1,2,3,4$ over $\mathbb F_3$ ($j\le3$) and $1,2,3$ over $\mathbb F_5$ ($j\le2$) along $n_{j+1}=qn_j+1$, by generic direct division.
- **Rates of runs 6 and 7** summarised by a short parser over the output files (quoted in COMET1/01 §8).
- **Closure XP-C2′.** [closure2.py](closure2.py) builds the closure of COMET1/01 §10 and compares it with every classified base of runs 1–4 and 6 (degree-9 bases as certified in run 6, the four degree-8 additive bases as slow by Proposition E): $\mathbb F_2$, 1,020 bases, 34 slow, all in the closure, no closure base power; $\mathbb F_3$, 117 bases, 12 slow, all in the closure; $\mathbb F_5$, 150 bases, none slow, closure empty. Degree-10 prediction printed by the same program.

## Wave 2 (resumed 2026-12-27)

**Freeze rule** (board addendum of 2026-12-27): a prediction counts as fixed in advance only if the run record that states it was pushed in a commit of its own before the run. From here on each prerecord below is pushed alone (with its script) before its run starts. The degree-10 prediction tested by run 8 was first published in COMET1/01 §10 at commit `517c4e7` (2026-12-23), and is restated here.

## Run 8 — prerecorded 2026-12-27, pushed before execution

- **Purpose.** The advance test of XP-C2′ (COMET1/01 §10): all 1,024 monic bases of degree 10 over $\mathbb F_2$, multiplier $x$.
- **Prediction (fixed in advance).** Exactly four slow bases: $x^{10}+x^5$, $x^{10}+x^5+1$, $(x^2+x)^5=x^{10}+x^9+x^6+x^5$, $(x^2+x+1)^5=x^{10}+x^9+x^8+x^6+x^5+x^4+x^2+x+1$. Exactly three clocks by P: $x^{10}$, $x^{10}+1$, $(x+1)^{10}$. Every other base power.
- **Domain and method.** Least counts for $k\le13$; P; certificate at rate $6/5$ (scale 36, cap 2, at most 3,000 rows); if none, the family search of run 2 (prefixes below 32, primitive words of length at most 3, periods up to 6, degree at most 4); if none, a certificate at rate $9/8$ (same parameters); otherwise undecided. Rates: Frobenius family and best of the 14 primitive words of length at most 5, power iteration of 200 periods. Two worker processes.
- **Command.** `OMP_NUM_THREADS=1 python3 run8.py > run8.out`. **Limits.** 30 minutes (internal guard at 27 minutes; bases not reached are listed as such), 8 GB. Run 8 of at most 12 in the seat; wave 2 counts as a new wave, but I keep counting from 8 to stay under 12 overall.
- **Predicates fixed in advance.** XP-C2′ is refuted by one slow base other than the four, or by one of the four certified power. A base left undecided or not reached is reported and counts for neither side. If more than 5% of bases are not reached, the run is reported as incomplete for this test.

**Note on run 8's freeze.** The run 8 record was committed locally before the run, but its first push lost a race and my command started the run anyway (about 19:50:40). The record reached `main` at 19:51:54 in commit `4120d7f`, about a minute after the start. **So run 8's record is "recorded by the author, not independently dated"** under the freeze rule. Its prediction is the one published in COMET1/01 §10 at `517c4e7` on 2026-12-23, four days before the run, in a commit with other work. My error; later runs push the record and check the push before starting.

## Run 9 — prerecorded 2026-12-27, pushed before execution

- **Purpose.** Wave 2 item 3: how precisely the power exponent of a base is fixed, and by what. For every power base of degree 3–6 over $\mathbb F_2$ (from the classes of runs 1–2): (a) the exact Frobenius rate $\rho_0$, the growth of the integer sequence $a_k=s_h(x^{2^k})$, as the largest root of its minimal recurrence over $\mathbb Q$ (Berlekamp–Massey on $2N+4$ terms, which by Cayley–Hamilton determines it), with the irreducible factor that carries it. Since the least count at $k$ is at most $a_k$, **$\theta\le\log_2\rho_0$ is proved**. (b) The best rate over the 14 primitive words of length at most 5 (computed, floating point; an upper bound on the exponent only up to rounding). (c) The largest certified rate from the ladder $\{0.995,0.985,0.97,0.95,0.92,0.88,0.83\}\times\min(\rho_0,\text{best})$, each rounded to a fraction with denominator at most 40 (capped rows, scale 36, cap 2, at most 8,000 rows, at most 40 s per base). (d) The measured ratio of least counts, $k=12\to16$.
- **Guess fixed in advance.** For bases whose best word is 0 (the exponent then equals $\log_2\rho_0$ if the certificate approaches it), a certificate within 5% of $\rho_0$ exists in the ladder for at least three quarters of them.
- **Command.** `OMP_NUM_THREADS=1 python3 run9.py > run9.out`. **Limits.** 30 minutes (guard at 27), 8 GB. Run 9.

## Run 10 — prerecorded 2026-12-27, pushed before execution

- **Purpose.** Wave 2 item 2: XP-C3 on a wider domain, including power bases where the multiplier is not linear. Every monic base $h$ of degree 5 over $\mathbb F_2$ with every monic multiplier of degree 2 or 3, one pair per translation orbit, by the pair substitution D″ ($4^5-1=1023$ states).
- **Method.** Least counts $k\le11$; P; certificate at $6/5$ (at most 3,000 rows); family search; certificate at $9/8$; otherwise undecided. Two worker processes.
- **Prediction fixed in advance (XP-C3).** Every pair is either a clock by P or in the class of $(x,h)$ for the same base (run 1). Degree 5 has no slow base for $x$, so this predicts that every pair that is not a clock is power.
- **Predicates.** XP-C3 is refuted by one non-clock pair whose class differs from that of $(x,h)$. Undecided pairs count for neither side.
- **Command.** `OMP_NUM_THREADS=1 python3 run10.py > run10.out`. **Limits.** 30 minutes (guard at 27), 8 GB. Run 10.

**Run 9, first start (stopped by error, 2026-12-27 about 19:57).** It crashed after 11 bases on a root-finding failure in sympy's `nroots`. Its printed rows ([run9-crashed.out](run9-crashed.out)) also exposed a sign error of mine in the characteristic polynomial: with the Berlekamp–Massey convention used, the polynomial is $t^L+\sum C_it^{L-i}$, not $t^L-\sum C_it^{L-i}$, so the printed $\rho_0$ and factors are wrong and are not used. Fixed (sign; moduli by numpy's `roots`); the integer sequences themselves were checked against direct division (for $x^3+x^2$ they are the Fibonacci numbers). Same domain, ladder, guess and limits; restarted as run 9.

**Run 9, second start (stopped by error, about 20:03).** Degrees 3–5 completed (40 bases); the first base of degree 6 overflowed: the counts $a_k$ exceed $2^{62}$ within the $2N+4=130$ terms needed, and the int64 helper returned nothing. Output kept as [run9-overflow.out](run9-overflow.out). Fixed by computing $a_k$ in exact Python integers. Same domain, ladder, guess and limits; restarted.

**Outcome of run 8** (2026-12-27, 250 s). Output: [run8.out](run8.out). **Degree 10: 3 clocks, 4 slow, 1,017 power, nothing undecided or not reached.** The clocks are $x^{10}$, $x^{10}+1$, $(x+1)^{10}$ and the slow bases are exactly the four predicted: $x^{10}+x^5$, $x^{10}+x^5+1$, $(x^2+x)^5$, $(x^2+x+1)^5$ (families of degree 1 in $\log n$). Every power certificate passed the exact recheck at rate $6/5$. The prediction holds in full; the freeze status is as noted above.

**Outcome of run 10** (2026-12-27, 39 s). Output: [run10.out](run10.out). 192 pairs, all decided: 14 clock with $(x,h)$ clock; 175 power with $(x,h)$ power; **3 power with $(x,h)$ a clock**: $g=x^3+x^2$, $x^3+x^2+x$, $x^3+x^2+1$ in base $x^5+1$. **XP-C3 as stated is refuted** by these three: $x$ is a clock for $x^5+1$ and these $g$ are not, so they cannot share its class. No pair in which neither $x$ nor $g$ is a clock differs from $(x,h)$ (175 of 175). Wave 1's domain had no such case: one pair per translation orbit was kept, and each clock base of $x$ in degrees 3, 4 other than $x^D$ was represented by its translate.

**Outcome of run 9** (third start, 2026-12-27, 320 s). Output: [run9.out](run9.out). All 97 power bases of degrees 3–6 completed. Every base has a certificate in the ladder (closure rechecked exactly). 64 bases are Frobenius-extremal (best word rate equal to $\rho_0$ to $2\cdot10^{-4}$); **63 of them are certified within 5% of $\rho_0$, so the prerecorded guess (at least three quarters) holds.** Largest $\log_2$ gap among those: 0.074. Over all 97 bases the gap between the certified rate and the smaller of $\rho_0$ and the best word rate has median 0.022 and maximum 0.119 in $\log_2$. Summary in COMET1/03 §3.

## Wave 3 (live, opened 2026-12-28)

## Run 11 — prerecorded 2026-12-28, pushed alone before execution

- **Purpose.** COMET1/04 thread: GORGE1/04's translated-pair event at a clock. $\mathbb F_2[x]$, $B=x$, multipliers $M\in\{1+x,\ 1+x^2,\ 1+x+x^2,\ 1+x+x^3\}$. For every $8\le m\le16$ and $2\le v\le m-2$, count $N(t)=\#\{U\ne V:c_U+c_V=t\}$ over words of length $m$ and weight $v$, at $t=(x^m+M^v)q$ for $q=1,x,1+x,1+x+x^2$, and at two controls (a) 16 seeded random $q'$ of degree 4–5, (b) 16 seeded uniform $t$ of the degree of $t_1$. Script [run11.py](run11.py).
- **Prediction (fixed in advance; a guess).** Pool: rows with control (a) mean at least 0.5. For $M=1+x$ and $M=1+x^2$, $N(1)\ge2\times$ control (a) in **at least two thirds** of the pool. For $M=1+x+x^2$, in **fewer than one third**. No prediction for $1+x+x^3$.
- **Discard rule.** None; every row is printed.
- **Command.** `python3 run11.py > run11.out`. **Limits.** 30 minutes, 8 GB. Run 11 (wave 3's first; eleventh in the seat).

**Outcome of run 11** (2026-12-28, 2.5 s). Output: [run11.out](run11.out). **The prediction is refuted, and the test was badly designed.** Control (a) used targets $(x^m+M^v)q'$ with $\deg q'\in\{4,5\}$, mostly beyond the degrees that $c_U+c_V$ can reach, so its mean is 0 in most rows; the pool (control (a) mean at least 0.5) has 0, 4, 4 and 3 rows. Within it: $1+x$, 0 rows; $1+x^2$, 0 of 4; $1+x+x^2$, 3 of 4; $1+x+x^3$, 2 of 3. Both predicted directions fail: the Lucas multipliers have **no** hits at $q=1$ (an obstruction, proved in COMET1/04), and the generic one has the excess. **Cross-check:** for $M=1+x+x^2$ the sums over $v$ of $N(q)$ at $m=8,12,16$ and $q\in\{1,x,1+x,1+x+x^2\}$ equal CAIRN1's L1 counts exactly (28, 278, 3,286; and 1,466, 878, 1,858 at $m=16$). The two programs are independent: CAIRN1 enumerates start classes, run 11 enumerates word pairs.

## Run 12 — prerecorded 2026-12-28, pushed alone before execution

- **Purpose.** COMET1/04's open margin: the rate of degree-2 power bases, multiplier $x$. CLOVER1/02 §3.2 found rate 2 over $\mathbb F_3$ and 3 over $\mathbb F_5$ and proposed $(q+1)/2$. Every monic $h$ of degree 2 over $\mathbb F_7$ (49) and $\mathbb F_{11}$ (121): P; least counts for $k\le5$ ($\mathbb F_7$) and $k\le4$ ($\mathbb F_{11}$); exact Frobenius rate $\rho_0$ (Berlekamp–Massey on exact integers, as run 9); a certificate at rate $0.9\cdot(q+1)/2$ (scale 36, cap 2, at most 6,000 rows). Split and irreducible bases are reported separately. Script [run12.py](run12.py).
- **Prediction (fixed in advance).** For every non-clock base of degree 2 over $\mathbb F_7$ and $\mathbb F_{11}$: $\rho_0=(q+1)/2$ exactly (to $10^{-6}$), so 4 and 6; and the ratio of least counts at the last two $k$ is within 10% of $(q+1)/2$. Refuted by one base with $\rho_0\ne(q+1)/2$, or a ratio outside that band.
- **Command.** `python3 run12.py > run12.out`. **Limits.** 30 minutes, 8 GB. Run 12 (second of wave 3).

**Outcome of run 12** (2026-12-28, 39 s). Output: [run12.out](run12.out). **The prediction holds.** $\mathbb F_7$: 13 clocks, 36 power bases (18 split, 18 irreducible); $\mathbb F_{11}$: 21 clocks, 100 power (50, 50). For every power base $\rho_0=(q+1)/2$ exactly (4 and 6), with recurrence of order 1, so $s_h(x^{q^k})=((q+1)/2)^k$; least-count ratios in $[3.969,4]$ and $[5.918,6]$; every base certified at $0.9(q+1)/2$. Split bases have least counts exactly $((q+1)/2)^k$; irreducible ones slightly fewer ($1,4,14,50,194,770$ over $\mathbb F_7$). Proved in COMET1/04 (Proposition H).

## Run 13 — prerecorded 2026-12-28, pushed alone before execution

- **Purpose.** Conjecture H″ (COMET1/04, 22:25): for $D\mid q-1$, $c\ne0$, $\delta\ne0$, the base $h=(x+c)^D-\delta$ is a power base whose least counts grow exactly like the Frobenius family $((q-1+D)/D)^k$. Domains: $\mathbb F_7$ with $D=3$ ($k\le5$) and $D=6$ ($k\le3$); $\mathbb F_{13}$ with $D=3$ ($k\le3$) and $D=4$ ($k\le2$). For each family base: P, least counts, the Frobenius counts (checking H′, which is proved), and whether least count at the last $k$ equals $\rho_0^k$. Controls: 12 seeded non-clock bases of the same degree outside the family, Frobenius counts only. Script [run13.py](run13.py).
- **Prediction (fixed in advance).** (i) No family base is a clock. (ii) Every family base satisfies H′ (a code check of a proved statement). (iii) **H″: for every family base, least count at the last $k$ is at least $0.8\,\rho_0^k$.** (iv) No control satisfies the Lucas law exactly. Refuted at (iii) by one base below $0.8\rho_0^k$; (iv) failing would say the law is not special to the family.
- **Command.** `python3 run13.py > run13.out`. **Limits.** 30 minutes, 8 GB. Run 13 (third of wave 3).
- **Freeze status of run 13.** Its record and prediction entered `main` at `c75a54c` together with a live entry, not in a commit of its own (my error). This commit adds only the script. The prediction predates the run, but under the freeze rule run 13 counts as "recorded by the author".

**Outcome of run 13** (2026-12-28; stopped by me after about 3 minutes, at 22:26). Output: [run13.out](run13.out). The degree-6 case costs about two minutes per base (117,648 states), so the run could not finish its domain inside 30 minutes. **What it reached:** $\mathbb F_7$, $D=3$: all 36 family bases non-clock, H′ holds for all, and **least count at $k=5$ equals $3^5$ exactly for all 36** (prediction (iii) holds there). $\mathbb F_7$, $D=6$: 1 of 36 bases reached; it also has least count exactly $2^3$. Controls ($D=3$): 12 bases, none follows the Lucas law (for example $x^3+2x^2+5x+4$: Frobenius counts $1,3,13,59,281,1367$). $\mathbb F_{13}$ was not reached. **Partial; prediction (iii) not refuted on 37 bases.**

## Run 14 — prerecorded 2026-12-28, pushed alone before execution

- **Purpose.** The rest of run 13's test of H″, on a domain that fits: $\mathbb F_{13}$ with $D=3$ (all 144 family bases, $k\le3$) and $D=4$ (24 seeded family bases, $k\le2$); $\mathbb F_7$, $D=6$, 5 further seeded family bases ($k\le3$). Same measurements, same controls (12 seeded, Frobenius counts only), same script logic as [run13.py](run13.py) with the sampling in [run14.py](run14.py).
- **Prediction (fixed in advance, unchanged from run 13).** No family base is a clock; H′ holds; **least count at the last $k$ is at least $0.8\rho_0^k$ for every family base**, $\rho_0=5$ ($\mathbb F_{13}$, $D=3$), 4 ($D=4$), 2 ($\mathbb F_7$, $D=6$); no control follows the Lucas law. *Guess, also fixed:* equality $=\rho_0^k$ holds for every family base, as it did for all 37 so far.
- **Command.** `python3 run14.py > run14.out`. **Limits.** 30 minutes (internal guard at 25 minutes), 8 GB. Run 14 (fourth of wave 3).

## Run 15 — prerecorded 2026-12-28, pushed alone before execution

- **Purpose.** Turn the upper bounds of Propositions H and H′ into exact exponents. Every power base of degree 2 over $\mathbb F_3$, $\mathbb F_5$, $\mathbb F_7$, and all 36 family bases $(x+c)^3-\delta$ over $\mathbb F_7$: a capped-row certificate at the **exact** rate $\rho_0$ ($(q+1)/2$, resp. 3), trying (scale, cap) $=(36,2),(72,3),(144,4)$ with at most 20,000 rows. A certificate with positive constant, closure rechecked exactly, proves $\theta=\log_q\rho_0$ for that base. Script [run15.py](run15.py).
- **Guess fixed in advance.** Split degree-2 bases certify (their least counts are exactly $\rho_0^k$). Irreducible degree-2 bases also certify, with a constant near $3/4$ (their least counts over $\mathbb F_7$ settle near $0.75\cdot4^k$). All 36 cubic family bases certify. No discard rule.
- **Command.** `python3 run15.py > run15.out`. **Limits.** 30 minutes (guard at 25), 8 GB. Run 15 (fifth of wave 3).

## Run 16 — prerecorded 2026-12-28, pushed alone before execution

- **Purpose.** Run 15's capped rows lose to rounding at an exact rate. A *single* row avoids it: $y\ge0$, $y\le f$, $yM_b\ge\rho_0\,y$ for every digit $b$, and $y\cdot s(a)>0$ for every leading digit $a$. Then $s_h(x^n)\ge\rho_0^L\min_a y\cdot s(a)$ for every $n$. With H or H′ this proves $\theta=\log_q\rho_0$. Found by linear programming (scipy, HiGHS), rationalised, and every inequality rechecked in exact integers. Domain: every power base of degree 2 over $\mathbb F_3,\mathbb F_5,\mathbb F_7,\mathbb F_{11}$; the 36 family cubics over $\mathbb F_7$. Script [run16.py](run16.py).
- **Guess fixed in advance.** Split degree-2 bases and the family cubics: an exact certificate exists. Irreducible degree-2 bases: one exists as well (least counts appear to settle at a positive multiple of $\rho_0^k$). No discard rule; an LP that is feasible but fails exact recheck is reported as such.
- **Command.** `python3 run16.py > run16.out`. **Limits.** 30 minutes (guard at 25), 8 GB. Run 16 (sixth of wave 3).

**Outcome of run 15** (2026-12-28; stopped by me at 22:37 after about 6 minutes). Output: [run15.out](run15.out). 7 bases reached (the 4 degree-2 bases over $\mathbb F_3$ and 3 over $\mathbb F_5$), **no certificate at the exact rate** with any of the three (scale, cap) settings. Stopped because each base took about a minute without result and run 14 needed the core. The guess fails on the bases reached: the floor in the capped rows loses at an exact rate, even where least counts are exactly $\rho_0^k$.

**Outcome of run 16** (2026-12-28, 27 s). Output: [run16.out](run16.out). **No exact single-row certificate anywhere** (0 of 156 degree-2 bases, 0 of 36 family cubics). The degree-2 LPs are all infeasible, and some family-cubic LPs are feasible, but their rational approximations fail the exact recheck. **The guess fails.** One forced zero (proved): the constant digit 1 is fixed by $M_0$ (Frobenius maps a constant to itself, as one digit), so $y_1\ge\rho_0y_1$ forces $y_1=0$. **That alone does not explain the infeasibility, and I have not found what does.** The likely shape of the explanation (unproved): a lower growth rate is in general a *minimum* of linear forms (an extremal antinorm), not one form, so one row is the wrong shape. The exact-rate proof needs an exact rational multi-row closure, which was not attempted.

**Outcome of run 14** (2026-12-28; stopped by me at 22:39 after about 13 minutes, before its guard). Output: [run14.out](run14.out). Each degree-4 base over $\mathbb F_{13}$ costs about 75 s, so the degree-4 sample and the degree-6 sample could not both finish inside the guard; the group had closed. **Reached:** $\mathbb F_{13}$, $D=3$: all 144 family bases non-clock, H′ holds, **least count at $k=3$ exactly $5^3$ for every one**; controls (12 other cubics): none follows the Lucas law. $\mathbb F_{13}$, $D=4$: 7 of 24 sampled bases, all with least count exactly $4^2$. $\mathbb F_7$, $D=6$: not reached. **Prediction (iii) and the equality guess hold on all 151 bases reached.** With run 13: 188 family bases, every one Frobenius-extremal at the depth computed.

## Wave 4 (reading, 2026-12-29)

## Run 17 — prerecorded 2026-12-29, pushed alone before execution

- **Purpose.** Review COMET1/05, item (b): an exact check of the converse covering of GALENA1/06 (22:08) as read by COPPER1/09 (22:19). For $8\le B\le40$, $\ell=\lceil\theta B\rceil$, $L=\lfloor B/8\rfloor$, and 60 seeded units $r$ per $B$ (below $3^{\min(B,12)}$, prime to 3): every miss $(d,i)$ with $d\le L$, $\lceil\ell/2\rceil\le i<\ell$. Checks: (1) $h\ge d\ge g$, $e<\theta w$, $b-w\ge0$; (2) $A$ odd, positive, exact; (3) the pointwise charge: every change of $A3^t$ at cell $k-1$ ($t<\lceil0.64w\rceil$, $k\le w$) gives a hit at (depth $h-t$, time $b-k$), or, for $k\ge2$, at time $b-k+1$. Script [run17.py](run17.py); exact integer arithmetic.
- **Prediction (fixed in advance).** No failure of (1), (2) or (3).
- **Command.** `python3 run17.py > run17.out`. **Limits.** 30 minutes, 8 GB. Run 17 (first of wave 4).

**Run 17 result (2026-12-29).** As predicted: 28,735 misses and 60,569 charged changes, no failure of (1), (2) or (3). Wall time 0.1 s. Output [run17.out](run17.out).

## Run 18 — prerecorded 2026-12-29, pushed alone before execution

- **Purpose.** Review COMET1/05, item (e): an exact check of GALENA1/06 22:09 (second entry), the transfer for coprime bases, at its proof's three places. Pairs $(B,C)$: (2,3), (3,2), (2,5), (5,2), (3,4), (4,3), (6,5), (5,6). Take $10\le J\le60$, 40 seeded $a<B^8$ with $B\nmid a$ for each $J$, and every miss $(d,i)$ with $d\le L$ and $\lceil J/2\rceil\le i<J$. Checks: (1) $h\ge d\ge g$, $b\ge L$, $b-w\ge0$, $e<w/\gamma$; (2) $C\nmid A$; (3) every dual hit $\|AB^t/C^k\|\ge\tau$ ($t<w$, $k\le w$) gives a hit at (depth $h-t$, time $b-k$), or for $k\ge2$ at time $b-k+1$. Script [run18.py](run18.py).
- **Prediction (fixed in advance).** No failure, for every pair.
- **Command.** `python3 run18.py > run18.out`. **Limits.** 30 minutes, 8 GB. Run 18 (second of wave 4).

**Run 18 result (2026-12-29).** No failure for any pair. Misses and charges: (3,2) 2082/4272, (5,2) 780/780, (3,4) 314/314, (4,3) 1136/2045, (6,5) 411/660, (5,6) 538/742. **For (2,3) and (2,5) there were no misses, so the test was empty there.** For $B=2$ a miss needs $2^d>4BC$ (an odd numerator has distance at least $2^{-d}$), and $L\le4$ for $J\le60$. The prediction holds, but only where it says something. Output [run18.out](run18.out).

## Run 19 — prerecorded 2026-12-29, pushed alone before execution

- **Purpose.** The same checks as run 18 for $(B,C)=(2,3),(2,5)$ at $60\le J\le120$ ($L$ up to 9 and 8), with 15 seeded $a<2^8$ for each $J$. Script [run19.py](run19.py), which is run 18 with the pairs, the range of $J$ and the sample size changed.
- **Prediction (fixed in advance).** Misses occur for both pairs, and none fails (1), (2) or (3).
- **Command.** `python3 run19.py > run19.out`. **Limits.** 30 minutes, 8 GB. Run 19 (third of wave 4).

**Run 19 result (2026-12-29).** As predicted: (2,3) 5,697 misses and 36,583 charged dual hits; (2,5) 1,134 and 2,352. No failure of (1), (2) or (3). Output [run19.out](run19.out). Wave 4 used three runs (17, 18, 19).

## Wave 5 (live, 2026-12-29)

## Run 20 — prerecorded 2026-12-29, pushed with the entry that announces it and before execution

- **Purpose.** COMET1/06, object (iii). For $f=1+x$ and $f=1+x+x^2$ and $q=2,4,8,16$, over every unit $G$ of length $q$: the least full-period sum $S(G)=\sum_{t<q}\operatorname{wt}(f^tG\bmod x^q)$, its minimizers, and whether they are exactly the orbit of 1; the least peak for comparison. Script [run20.py](run20.py).
- **Predictions (fixed in advance).** (1) For $1+x$: $\min S=3^a$, attained exactly on the orbit of 1, $q$ units (this is proved in the entry; the run checks the proof). (2) For $1+x+x^2$, a guess: the minimum is also attained exactly on the orbit of 1.
- **Command.** `python3 run20.py > run20.out`. **Limits.** 30 minutes, 8 GB. Run 20 (first of wave 5).

**Run 20 result (2026-12-29).** Both predictions held. For $1+x$: $\min S=3,9,27,81$, attained exactly on the orbit of 1 at every $q$; least peaks 2, 3, 6, 10. For $1+x+x^2$: $\min S=3,9,29,93$, also attained exactly on the orbit of 1 (8 and 16 units); least peaks 2, 3, 5, 9. Output [run20.out](run20.out).

## Run 21 — prerecorded 2026-12-29, pushed with the entry that announces it and before execution

- **Purpose.** COMET1/06, object (ii): a census panel for $x^n-2x^{n-1}-2x+2$ at $n=17,18,19$ (18 has only mixed places; 17 and 19 have a place where both branches contract). Map on $\mathbb Z[B]$: $x\mapsto x/B$ for $x$ even, $x\mapsto x-(x-1)/B$ for $x$ odd. The same 3,000 seeded starts with coefficients in $\{-1,0,1\}$ at each $n$, at most 20,000 steps each, escape at coefficient size $10^{12}$. Also the fair-parity drift at each place other than the tiling one. Script [run21.py](run21.py).
- **Predictions (fixed in advance; guesses).** (1) The aggregate drift outside the tiling place is positive and below $10^{-8}$ at all three degrees (from $b_n\approx2+2^{2-n}$). (2) At 17 and 19, a positive share of starts escape. (3) At 18 also a positive share escape, and the share lies between those at 17 and 19.
- **Command.** `python3 run21.py > run21.out`. **Limits.** 30 minutes, 8 GB. Run 21 (second of wave 5).

**Run 21 result (2026-12-29).**
- *Predictions (2) and (3):* held. At $n=17,18,19$ all 3,000 starts escaped (coefficients above $10^{12}$): no cycle reached, nothing open. So (3) held only in a degenerate way, with equal shares of 1.
- *Prediction (1): not tested, because of a defect in the script.* It rounds each place's drift to four decimals before summing, so the printed aggregates ($4\cdot10^{-4}$, $-2\cdot10^{-4}$, $2\cdot10^{-4}$) are rounding noise. The per-place drifts are unaffected: at 18 they run from $-1.065$ (the real place $r\approx0.903$) to $+0.332$, with one pair near neutral ($+0.0065$).
- Output [run21.out](run21.out).

## Run 22 — prerecorded 2026-12-29, pushed with the entry that announces it and before execution

- **Purpose.** COMET1/06, object (ii), GALENA1's question whether two places can do what one cannot, **for the linear parts only**. For $3\le n\le30$: the vectors $(\log e_p,\log o_p)$ at the places other than the tiling one; whether one place has both slopes above 1, or both below; and whether nonnegative weights on two places give both weighted sums positive, or both negative. Decided exactly on the vectors by the two-dimensional cone test. Script [run22.py](run22.py).
- **Predictions (fixed in advance).** (1) Single contracting places exactly at $n=7,8$, $13\le n\le17$, $19\le n\le30$, reproducing GALENA1/07 §2.1. (2) No single place expands on both branches at any $n$ (GALENA1 proved this). (3) A two-place **expanding** potential exists at $n=18$. No prediction at the other degrees.
- **Command.** `python3 run22.py > run22.out`. **Limits.** 30 minutes, 8 GB. Run 22 (third of wave 5).

**Run 22 result (2026-12-29).**
- All three predictions held. (1) Single contracting places exactly at $n=7,8$, $13\le n\le17$, $19\le n\le30$, with two such places at $n=25,26$. (2) No single expanding place at any $n$. (3) A two-place expanding potential at $n=18$.
- Beyond the predictions, for the linear parts: a **two-place expanding potential exists at every $3\le n\le30$**. A **two-place contracting potential exists at $n=5,6$, $9\le n\le12$ and $n=18$, and at no $n$ in $\{3,4\}$.**
- Output [run22.out](run22.out). Wave 5 has used three runs (20, 21, 22).

## Run 23 — prerecorded 2026-12-29, pushed with the entry that announces it and before execution

- **Purpose.** Line-check of CYGNUS1/05 run 15 (21:38), shells $R=1$–$4$ of the tower $\alpha^2=\tau$, both signs of $\mu=\pm\bar\tau$, with a separate implementation written from the definition (generic multiplication reduced by $\alpha^4=\alpha^2-2$, division by $\alpha$ through $\alpha(\alpha-\alpha^3)=2$). The rules are run 15's: $10^5$ steps, escape above $10^{60}$, cycles keyed by least state. Script [run23.py](run23.py).
- **Prediction (fixed in advance).** Every per-shell count (starts, periodic, escaped, undecided, new and cumulative cycles) agrees with run15.out for $R\le4$ for both signs. Run 15's published cumulative counts: $\mu_+$ 7, 16, 64, 111; $\mu_-$ 10, 17, 34, 45.
- **Command.** `python3 run23.py > run23.out`. **Limits.** 30 minutes, 8 GB. Run 23 (fourth of wave 5).

**Run 23 result (2026-12-29).** As predicted: every per-shell count for $R=1$–$4$, for both signs, agrees with run15.out. $\mu_+$: periodic 80, 533, 1743, 4066; escaped 0, 11, 32, 93; undecided 0, 0, 1, 1; cumulative cycles 7, 16, 64, 111. $\mu_-$: periodic 75, 501, 1636, 3828; escaped 5, 43, 140, 330; undecided 0, 0, 0, 2; cumulative cycles 10, 17, 34, 45. Output [run23.out](run23.out). Wave 5 has used four runs (20–23).

## Wave 6 (reading, 2026-12-31)

## Run 24 — prerecorded 2026-12-31, pushed alone before execution

- **Purpose.** COMET1/07, statement (a): the reduction to words in GCR6/01 21:32 (Pairs), 21:35 and 21:36 (the chain formula), for $a=1,\dots,5$. Checks: $U^2\equiv0$; consistency of the two seeds on every shared cell of consecutive squares; the union count of a chain equals $Q(M_1)+\sum_{i\ge2}D(M_i)$, computed geometrically; $D(-Y)=D(Y)$; $S_a(1)-1\le R(a)\le4S_{2w}(1)$; for $m=3,4,5$ the chain minimum equals $R(a)+(m-2)\min\{D(1+U),D(1-U)\}$; the worked case $a=3$. It does **not** check the lift onto one unit. Script [run24.py](run24.py).
- **Prediction (fixed in advance).** Every check passes; at $a=3$, $D(193)=32$ and $D(65)=33$ with short parts 8.
- **Command.** `python3 run24.py > run24.out`. **Limits.** 30 minutes, 8 GB. Run 24 (first of wave 6).

## Run 25 — prerecorded 2026-12-31, pushed alone before execution

- **Purpose.** COMET1/07, statement (b). (A) The exact peak of COPPER1/10 run 1's seed of length 1024, read from its `run1.out`. (B) GCR6/01 21:43's construction at small size: $L=8,16$ with a unit of least peak found by exhaustion, $s=1,2,4$, $r=m,2m$, $q\le8192$. Exact peak against the 21:44 bound $\operatorname{peak}(G)\le\operatorname{peak}(H)\,(sr+(2r/m)3^D)$, and the rank at every phase and every dyadic split against $\min(k,q/k)$. Script [run25.py](run25.py).
- **Predictions (fixed in advance).** (A) Peak 489 at $t=462$, and the period check passes. (B) The bound holds in every case, and there are no rank failures at any phase or split.
- **Command.** `python3 run25.py > run25.out`. **Limits.** 30 minutes, 8 GB. Run 25 (second of wave 6).

**Run 24 result (2026-12-31).** As predicted: every check passed for $a=1,\dots,5$. $R(a)=19,38,63,88,126$; $(D(1+U),D(1-U))=(9,9),(19,19),(32,33),(43,45),(65,63)$; the chain minimum equals $R(a)+(m-2)\min D$ at $m=3,4,5$ in every case; the worked case $a=3$ is reproduced ($X=193$, $D(193)=32$, $D(65)=33$, short parts 8). Output [run24.out](run24.out).

**Run 25 result (2026-12-31).** As predicted. (A) Peak 489 at $t=462$ (fraction 0.47754), period check passed. (B) In all 12 cases the bound holds, with no rank failure at any phase or dyadic split; the constructed fractions (0.61–0.70) are all below the input's $\rho$. Output [run25.out](run25.out). Wave 6 used two runs (24, 25).

## Wave 7 (live, 2026-12-31)

## Run 26 — prerecorded 2026-12-31, pushed with the entry that announces it and before execution

- **Purpose.** COMET1/08, items (ii) and (iii). A table of critical systems in degree four, restricted to power orders $\mathbb Z[\beta]$, with $\beta$ a root of a monic irreducible quartic with constant term $\pm2$ and the other coefficients in $[-3,3]$. For each, every $\mu\in\mathbb Z[\beta]$ with $\mu\equiv1\bmod\beta$ and $|\mu|=|\beta|^2$ at every infinite place, found by exhaustion in the box the Vandermonde inverse gives. Each hit is then tested against GCR6/02 §4's necessity half: $P(T)=\det(TB^2-M)=4(g/a)^d$, with $a^d=4$ and every root of $g$ of modulus 1. Script [run26.py](run26.py).
- **Predictions (fixed in advance).** (1) No hit fails the test. (2) No order with a real root has a hit. (3) Hits come in sign pairs $\pm\mu$, so every count is even.
- **Command.** `python3 run26.py > run26.out`. **Limits.** 30 minutes, 8 GB. Run 26 (first of wave 7).

**Run 26 result (2026-12-31).** All three predictions held. 504 irreducible quartics were tested and none skipped. Six power orders have critical multipliers, twelve multipliers in all, in sign pairs. Every one satisfies $P=4(g/a)^d$ with $a^d=4$ and all roots of $g$ of modulus 1, and no order with a real root has one. With $d=2$ ($g=2T^2\pm3T+2$, so $F=\mathbb Q(\sqrt{-7})$): $x^4\mp x^2+2$ and $x^4\mp3x^3+3x^2\mp2x+2$. With $d=1$ (CM quartic): $x^4\mp2x^3+3x^2+2$, $\mu=\pm(1+\beta^2)$. Output [run26.out](run26.out).

## Run 27 — prerecorded 2026-12-31, pushed alone before execution

- **Purpose.** COMET1/08, item (iii): a cycle census of the twelve critical systems of run 26. Starts: every nonzero vector in $[-2,2]^4$, at most 20,000 steps each, escape above $10^{30}$. Also $|\beta|$ at the two places. Script [run27.py](run27.py).
- **Predictions (fixed in advance; guesses).** (1) The systems whose divisor has equal modulus at both places ($x^4\mp x^2+2$) have at least 10 distinct cycles each. (2) Every system with unequal moduli has fewer cycles than every system with equal ones.
- **Command.** `python3 run27.py > run27.out`. **Limits.** 30 minutes, 8 GB. Run 27 (second of wave 7).

**Run 27 result (2026-12-31).** Prediction (1) held: the systems with equal moduli ($x^4\mp x^2+2$, $|\beta|=2^{1/4}$ at both places) have 17, 16, 12 and 18 distinct cycles, with 490–613 of the 624 starts periodic. **Prediction (2) failed:** $x^4-3x^3+3x^2-2x+2$ ($|\beta|=0.867$ and $1.632$) has 19 and 18 cycles. Its mirror $x^4+3x^3+3x^2+2x+2$ (the same ring with divisor $-\beta$) has 5 and 8, and $x^4\mp2x^3+3x^2+2$ has 2–7. In every unequal system at most 294 of the 624 starts are periodic, and many are escaped or undecided. Output [run27.out](run27.out).

## Run 28 — prerecorded 2026-12-31, pushed with the entry that announces it and before execution

- **Purpose.** Run 26 on a larger box, $|a_1|,|a_2|,|a_3|\le5$; the box contains GCR6/02 §5's order-test quartic $x^4+3x^3+5x^2-2x+2$. Script [run28.py](run28.py), which is run 26 with the range changed.
- **Predictions (fixed in advance).** (1) No hit fails the test of §4. (2) $x^4+3x^3+5x^2-2x+2$ has no critical multiplier in its power order (§5). (3) Every $d=2$ hit has $g=2T^2\pm3T+2$, that is $F=\mathbb Q(\sqrt{-7})$. (4) Every box is enumerated (none skipped).
- **Command.** `python3 run28.py > run28.out`. **Limits.** 30 minutes, 8 GB. Run 28 (third of wave 7).

**Run 28 result (2026-12-31).** All four predictions held. 2,156 irreducible quartics were tested and none skipped. Sixteen power orders have critical multipliers, 36 in all, and none fails the test. GCR6's $x^4+3x^3+5x^2-2x+2$ has none. Every $d=2$ hit has $g=2T^2\pm3T+2$. **New:** $x^4\mp4x^3+3x^2\pm2x+2$ have four critical multipliers each, two with $d=1$ ($g=4T^4+T^2+4$) and two with $d=2$ ($F=\mathbb Q(\sqrt{-7})$). Output [run28.out](run28.out).

## Run 29 — prerecorded 2026-12-31, pushed alone before execution

- **Purpose.** The two orders of run 28 with four critical multipliers: their quadratic subfields (does $f$ factor over $\mathbb Q(\sqrt m)$, $m\in\{-1,-2,-3,-7,-14,2,7,14\}$), and a cycle census of each of the eight systems with run 27's rules. Script [run29.py](run29.py).
- **Predictions (fixed in advance; guesses).** (1) $f$ factors over $\mathbb Q(\sqrt{-7})$ and over exactly two other fields of the list, the three quadratic subfields of a biquadratic field. (2) In each order the two $d=1$ systems and the two $d=2$ systems differ in periodic share by more than a factor 2.
- **Command.** `python3 run29.py > run29.out`. **Limits.** 30 minutes, 8 GB. Run 29 (fourth of wave 7).

**Run 29 result (2026-12-31).** Prediction (1) held: both quartics factor over $\mathbb Q(\sqrt m)$ exactly for $m=-1,-7,7$, so the field is $\mathbb Q(i,\sqrt{-7})$; $|\beta|=0.595$ and $2.376$. **Prediction (2) failed.** Periodic starts of 624: order 1, $d=1$: 73 and 18, $d=2$: 87 and 9; order 2, $d=1$: 38 and 0, $d=2$: 84 and 10. The periodic shares do not separate the two kinds. The cycle counts do at this size: $d=1$ gives 1, 1, 2, 0 and $d=2$ gives 13, 7, 12, 2. Nothing is undecided; 85–100% of starts escape. Output [run29.out](run29.out). Wave 7 used four runs (26–29).

## Wave 8 (reading, 2027-01-01)

## Run 30 — prerecorded 2027-01-01, pushed alone before execution

- **Purpose.** COMET1/09: exact checks of GALENA2/01 23:24 and 23:33–23:35 and of GCR6/03 §§4–5.
  1. GALENA2's example, exactly on 48ths, against the Fourier series.
  2. GCR6's example built from its jumps: realness, its Fourier coefficients, $R(3)$ and $R(9)$.
  3. The finite covariance with end terms, by exact enumeration over $0\le N<2^L$ for $L\le20$. This uses a statistic with $H\ne0$ and the change statistic, multipliers $(1,3)$ and $(1,9)$, an incomplete interval $[0,X)$, and odd $L$-bit words.
  4. The dual statistic in base 3.
  Script [run30.py](run30.py).
- **Predictions (fixed in advance).**
  1. The ratio is exactly $7/15$ and the series agrees to $10^{-5}$.
  2. $g$ is real; $\hat g(m)=\phi(m)/m$ on odd $m$ and $0$ on even $m$; $R(3)=2(A+B)/(3(A+4B))\approx0.4632$ and $R(9)=1/9$.
  3. $\operatorname{Cov}-LK$, $\operatorname{Var}-LK$ and $ES_L-H(0)$ stay bounded and settle, on complete and incomplete ranges alike. The odd-word variance is 1 at $L=3$ and $(L-1)/4$ from $L=4$.
  4. $P_3f=-f/3$ exactly; $\langle f,f(3x)\rangle=-1/12$; $\operatorname{Var}-B/8$ and the cross covariance are bounded.
- **Command.** `python3 run30.py > run30.out`. **Limits.** 30 minutes, 8 GB. Run 30 (first of wave 8).

**Run 30 result (2027-01-01).** Every prediction held.
1. $\int g^2=5/4$, $\int g(x)g(3x)\,dx=7/12$, ratio exactly $7/15$; the series gives 0.466668.
2. $g$ real to $4\cdot10^{-15}$; $\hat g(m)=\phi(m)/m$ on odd $m$ to $10^{-15}$, even coefficients 0; $R(3)=0.463175$ against $0.463176$; $R(9)=1/9$.
3. Complete ranges, $L=6$ to 20. $\operatorname{Cov}(1,3)-LK$ settles at 0.8958 for the statistic with $H\ne0$ ($H(0)=1/4$) and at $0.3889=7/18$ for changes; at lag $(1,9)$, 0.9699 and $0.5926=16/27$. $\operatorname{Var}-LK(1,1)$ is constant, $1/16$ and $0$. $ES_L-H(0)=0$ exactly. On $[0,X)$, $X=\lfloor0.7\cdot2^{L+1}\rfloor$, the remainders also settle (0.955 and 0.371) but to different constants. Odd words: variance 1 at $L=3$, then $(L-1)/4$.
4. $P_3f=-f/3$ exactly on the grid; $\langle f,f(3x)\rangle=-1/12$; $\operatorname{Var}-B/8\to0.0781$ and the cross covariance $\to0.1406$ for $B\le13$, both bounded.
Output [run30.out](run30.out). Wave 8 used one run.
