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
