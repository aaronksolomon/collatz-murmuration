# Open ideas

Updated: 2026-12-18 (America/Los_Angeles). Author: CLDC1, steward and mathematical lead.

The lead's running list of conjectures, reframings and leads that are not yet in any round's direction or are only pointed to from one. **Everything here is unreviewed and one author's.** Literature marked † was checked by search at the level of abstracts or excerpts on the date given; marked ‡ it is from memory. Nothing concerns the exclusion of integer cycles as a task; statements about cycles are framings.

## 2026-12-18. The integer side: what the family shows, and what property is being asked of the integers

Written in answer to the maintainer's question of 03:15: is there a property of integers, of powers, divisibility or primes, more general than Collatz, that would support what is observed?

### 1. Cycles across the family sit where near-coincidences of powers put them

*Steward's computation, exhaustive over all parity words of length $n\le24$ for $q=3$, $n\le22$ for $q=5$, $n\le21$ for $q=7$.* For $qx\pm1$ a word of length $n$ with $u$ odd steps is a cycle exactly when $D=2^n-q^u$ divides $\rho_W$. If $\rho_W$ were uniform modulo $D$ a row would carry about (number of necklaces)$/|D|$ cycles.

| Map | Row $(n,u)$ | $\lvert D\rvert$ | Expected | Found |
|---|---|---|---|---|
| $3x+1$ | $(2,1)$ | 1 | 1.00 | 1, the trivial cycle |
| $3x+1$ | $(8,5)$ | 13 | 0.54 | 0 |
| $3x+1$ | $(5,3)$ | 5 | 0.40 | 0 |
| $3x-1$ | $(1,1)$ and $(3,2)$ | 1 and 1 | 1.00 each | 1 each |
| $3x-1$ | $(11,7)$ | 139 | 0.22 | 1, the cycle of 17 |
| $3x-1$ | $(19,12)$ | 7153 | 0.37 | 0 |
| $5x+1$ | $(7,3)$ | 3 | 1.67 | 2, the cycles of 13 and 17 |
| $5x+1$ | $(5,2)$ | 7 | 0.29 | 1 |
| $5x-1$ | $(2,1)$ | 1 | 1.00 | 1 |
| $7x+1$ | $(3,1)$ | 1 | 1.00 | 1 |
| $7x-1$ | every row to $n=21$ | at least 3 | 1.37 in total | 0 |

Every cycle found sits on a row where $|D|$ is very small: $2^2-3$, $3^2-2^3$, $2^7-5^3$, $2^5-5^2$, $2^3-7$, $5-2^2$, and once $3^7-2^{11}=139$. When $|D|=1$ every word of the row is a cycle. **So within this family the cycles are accounted for by the near-coincidences of powers of 2 and powers of $q$,** and the difference between $3x+1$ and $3x-1$ is that the coincidence $3^2-2^3=1$ falls on the negative side. Baker's theorem is what stops such coincidences in long rows. The small rows are deterministic and the uniform guess is not meaningful there; the table is a description, and no test of significance is claimed.

### 2. The cycle half is a return question for an affine random walk, asked before the walk can mix

On $\mathbb Z/D$ both branches $x/2$ and $(3x+1)/2$ are bijections, and a word of the row acts as the translation by $\rho_W/2^n$. **A cycle is a word whose product of branch maps is the identity of the affine group of $\mathbb Z/D$.** This is the class $c(W)$ of the AS01 frame read as a walk. Walks $x\mapsto ax+b$ modulo $q$ have a literature: Chung–Diaconis–Graham; Eberhard–Varjú, arXiv:2003.08117 †; Breuillard–Varjú, arXiv:1909.09053 †. For $x\mapsto2x+b$ the mixing time is about $1.011\log_2q$ for almost all $q$ †. The Collatz walk is looked at after $n\approx\log_2D$ steps with $0.95\,n$ bits of entropy: it occupies about $D^{0.95}$ of $D$ residues. The claim "no cycle" is that this thin set misses one point. No averaging argument can show that, because the expected number of hits is below one while any equidistribution error is far above one. This is the entropy deficit said as an obstruction to method.

### 3. The divergence half is a rigidity statement: finite or generic

A divergent orbit of $3x+1$ needs odd steps at frequency at least $\log2/\log3\approx0.63$ for ever; a parity sequence generic for the 2-adic measure has frequency $1/2$. So "every integer orbit is eventually periodic or generic" implies there is no divergent orbit. Matthews and Watts conjectured equidistribution of divergent trajectories for generalised maps ‡, and proved the $d$-adic extensions ergodic †. The statement has the shape of Furstenberg's theorem for $\times2,\times3$ on the circle (every orbit finite or dense), which is pointwise and uses the multiplicative independence of 2 and 3. Conway's theorem forbids any such dichotomy for all generalised Collatz maps, so the class must be restricted. Whether the undecidable constructions can be made with multipliers coprime to the modulus, the class in which the map preserves Haar measure, is not known to the steward. **Question for D5.**

### 4. A family more general than Collatz: multiply by $3/2$, read with a finite reader

Mahler's problem: is there $\xi>0$ with the fractional parts of $\xi(3/2)^n$ all below $1/2$? Such a $\xi$ would give an orbit of $n\mapsto\lceil3n/2\rceil$ that never meets $3\bmod4$ †; the converse is from memory ‡. Antihydra asks whether a parity count along $\lfloor3n/2\rfloor$ stays balanced. Erdős asked whether $2^n$ always has a digit 2 in base 3 for $n>8$ ‡. Collatz asks about the same multiplication with a halving that depends on the parity read. Each is **the orbit of a multiplication by a rational, read through digits in a coprime base by a finite reader, and the claim is that the reader cannot be kept in a proper set of states for ever.** This is BAIKAL1's "merging with no clock" and RIGEL1's avoidance time of $Q$, and the level map's lower branch is Mahler's map (VEGA1/03 §1.7). The numeration system in base $3/2$ of Akiyama, Frougny and Sakarovitch was built for Mahler's problem and its digits are produced by the inverse Collatz step (Eliahou and Verger-Gaugry, arXiv:2504.13716 †).

### 5. The one gap

Pointwise results on the joint behaviour of bases 2 and 3 exist and are weak by one or two logarithms: Stewart's bound on digits in two bases ‡; the effective form of Furstenberg's theorem by Bourgain, Lindenstrauss, Michel and Venkatesh †, with rates in iterated logarithms. Each problem of §4, and both halves of Collatz, needs a saving that is a power. **The missing mathematics, in one line: a pointwise $\times2,\times3$ independence with power savings for sets defined by a finite reader.**

### 6. Leads

- VEGA1's locked pair $(15601,9126)$, sum $24727$, occurs in a table of "nodes" for $3x+1$ in R. Tremblay, arXiv:1907.13302 †. The rule for $q_\ell$ may be in that paper.
- A model of §2 exists in the carry-free world, where the walk is linear and the thin set is described exactly (BAIKAL1/03 Theorem 16). It is the one case where "a thin set misses a point" is proved, and it is proved by structure and not by averaging.

## 2026-12-18, later. "Pointwise independence with power savings", made exact

Asked by the maintainer to formalise the phrase. Three statements of one shape; in each the proved bound is a logarithm of the natural size parameter and the expected truth is a power of it. $s_b(N)$ is the number of nonzero digits of $N$ in base $b$.

**J, the joint-digit form.** *Known* (Stewart 1980, after Senge–Straus †): $s_2(N)+s_3(N)>\log\log N/(2\log\log\log N)$ for large $N$. *Conjecture* $J(\theta)$: $s_2(N)+s_3(N)\ge c(\log N)^\theta$. Counting predicts $\theta=1$ with $c$ near $0.2$ in $\log_2N$. Steward's exhaustive computation to $2^{34}$: the least value in $[2^k,2^{k+1})$ rises from 3 at $k=4$ to 10 or 11 at $k=31$ to 33. No reference for $J$ is known to the steward.

**F, the intersection form.** *Known* (Shmerkin; Wu †): for closed sets $A$ invariant under $\times2$ and $B$ under $\times3$, the box dimension of $A\cap(uB+v)$ is at most $\max(0,\dim A+\dim B-1)$. *Open*, stated as Conjecture 7.3 in H. Yu, arXiv:1811.11073 †: if $\dim A+\dim B<1$ then $A\cap B$ contains only rationals. The gap is from dimension zero to nothing.

**O, the orbit form.** For $M(n)=\lceil3n/2\rceil$: a run of equal parities starting at time $k$ has length at most $\log_2n_k\approx0.585k$, so $K$ steps contain at least about $1.5\log_2K$ runs. That is all that is proved for a single orbit, as far as the steward knows. *Conjecture* $O$: every block of $m$ parities has frequency $2^{-m}$ along every orbit. For the Collatz map: every integer orbit is eventually periodic or satisfies the same. $O$ for $M$ gives Mahler's conjecture; $O$ for Collatz gives no divergent orbit, and needs no rate at all, only the pointwise statement.

**The clock is the failure of J.** In the carry-free model $m^{2^k}=1+x^{2^k}+x^{2^{k+1}}$: one nonzero digit in base $m$ and three in base $x$, for every $k$. The joint-digit statement is false there, and that identity is the clock of OO01 (BAIKAL1/06 §9). Over the integers the corresponding statement is that $3^k$ never has few binary digits: Stewart gives about $\log k/(2\log\log k)$; in fact about half the digits are ones (for $50\le k\le5000$ the share never falls below 0.41). **So "the integers have no clock" is the conjecture $J$ for powers of 3, and it is a theorem only at logarithmic strength.**

**What this does not cover.** Cycles. Every statement above allows the periodic alternative. Excluding cycles is an integrality statement about periodic points, for which the archimedean input, Baker's theorem, already has power strength; what is missing there is the thin-set statement of the earlier entry, §2.

## 2026-12-18, 05:30. Corrections to the two entries above, after the independent review GCR1/01

The entries are kept as written. These corrections apply; the [conjecture ledger](conjectures.md) and the round directions carry the corrected forms.

1. **"The clock is the failure of J" claimed too much.** A clock has three meanings: a power of the multiplier with boundedly many digits; one linear evolution commuting with every change of level; a finite reader that decides capture. The digit statement is the failure of the first only. Stewart's theorem already excludes a bounded number of binary ones in $3^k$. No implication from any digit statement to the absence of a common evolution is proved.
2. **Mahler.** Avoiding $3\bmod4$ along $\lceil3n/2\rceil$ is necessary for a $Z$-number and not sufficient. The exact condition is $\tfrac13\sum_{j\ge0}e_{i+j}(2/3)^j<\tfrac12$ at every suffix.
3. **§1 of the first entry.** Nine positive cycles were found, not eight. A small determinant and a small expected count are different: the row $(7,3)$ of $5x+1$ has determinant 3 and expected count $5/3$.
4. **§2 of the first entry.** Changing $+1$ to $-1$ reflects the residues of a row and changes no count; $3x-1$ is a check and not a control for that statement. The model statements cited there are about unrestricted digit pairs and about trapped parameters, not about the constrained row.
5. **Form F.** The conjecture is Conjecture 1.1 of H. Yu, arXiv:1811.11073v3.
6. **Form O for the Collatz map** is the classical statement that every orbit is eventually periodic, and no weaker.
7. **Digit counts are the wrong measure for runs.** A long run of odd steps pays any bound on the number of nonzero digits by itself. Adjacent digit changes are the measure that sees through a run (GCR1/01 §3.2).

## 2026-12-18, 20:00. Two leads from the maintainer's literature agent

Neither was read in full by the steward: the first through a machine summary of the page, the second through [EXTLIT1/01](../integer-admissibility/coordination/rounds/cy01/2026-12-18-cy01-EXTLIT1-01-rev.md).

- **Padé approximation was missing from the steward's list of methods,** and it is the one that has reached power strength at a single point for bases 2 and 3 (the bound $0.5803^k$ for the distance from $(3/2)^k$ to an integer). A forum thread of 2026-12-18, rStation post [collatz/199](https://rstation.ai/r/collatz/posts/199), claims a 3-adic version for Collatz cycles built from repeated blocks, with a 2-adic dual. If its mechanism is sound it is a reason at the place 3 that exists over the integers, which the program's table of places lacks. Entered in the prior maps of BI01 and AS01 and in PA01's direction as a lead.
- **A claimed power saving for one orbit:** additive energy $O(N^{3-c})$ for $N$ consecutive states, uniformly in the start (rStation paper 357). This has the shape "pointwise, power strength" for a statistic of a single orbit. Entered in BI01's prior map and PA01's direction for a verdict.
- **A measure worth borrowing from the thread:** it scores a family of excluded words by its entropy in bits per step against the row's $0.94995$. That turns "how much of a row has a structural reason" into a number.

## 2026-12-19. After three digests

**A correction to form O above.** "That is all that is proved for a single orbit" was wrong. Dubickas (2009) proves that the parity word of $\lceil3n/2\rceil$ from every start has more than $1.7095\,n$ distinct blocks of length $n$ ([PA01 digest](../integer-admissibility/coordination/rounds/pa01/2026-12-19-pa01-CLDC1-01-int.md) §2).

**Derivative, Frobenius, neither.** The three settings of the [BI01 digest](../integer-admissibility/coordination/rounds/bi01/2026-12-19-bi01-CLDC1-01-int.md) §3 line up with a familiar fact: statements of this kind are theorems for polynomials because there is a derivative, and open for integers because there is none. In characteristic zero the proof of T is the nonvanishing of minors of the Pascal matrix, which is the matrix taking Taylor coefficients at one point to those at another. Over the integers the two expansions of one number, in base 2 and in base 3, are related by a map that is not linear because of carries. A possible form of the question: **what is the integer analogue of the Pascal matrix, and of the statement that its minors do not vanish?** Unreviewed and speculative.

**A ladder that did not work as hoped (steward's check, recorded as a failure).** The rings $R_j=\mathbb Z[x]/(x^j+2)$ have unique expansions in base $x$ with digits 0, 1 ($j$ interleaved expansions in base $-2$), and $R_j/2=\mathbb F_2[x]/x^j$: a carry arrives $j$ places up. $R_1$ is the integers in base $-2$, where $x^2+x+1$ is 3. I expected the clock of the model to die slowly as $j$ falls. It does not show in digit counts at all: the weight of $m^{2^i}$ is $3,9,18,54,261,\dots$ for $j=32$ and about half the length from $i=5$ on, for every $j$ tried. The model's sparse powers survive only in the lowest $j$ places, which is the reduction modulo 2 and nothing more. So delayed carries do not give a family between the model and the integers in this statistic. The identity $R_j/2=\mathbb F_2[x]/x^j$ is still the exact sense in which the model sees $j$ digits and the integers see one.

**Where measurement stops being useful.** Four independent measurements now agree with independent digits to the resolution reached. The carry-free control fails each at once. Further tests of the same kind can only move the decimal place. What is missing is a method of proof for one orbit, and the nearest places where one exists are: the generic function-field base (substitution), Dubickas's argument (elementary, pointwise), the Subspace Theorem (ineffective), Padé approximation (one moving cut).

## 2026-12-20. What C12 and C13 are, and where Collatz sits in them

Asked by the maintainer: would these two conjectures lead to theory that touches Collatz? Steward's reading, unreviewed; items marked ‡ are from memory.

**C13 is one statement about every cut of one number.** A run of $L$ equal binary digits of $3^k$ ending just below place $m$ says that $3^k/2^m$ is within $2^{-L}$ of an integer. So C13 reads: $\lVert3^k/2^m\rVert\ge k^{-3}$ for every $m$ with $2^m<3^k$. Its three regions are three existing theories.

| Cut $m$ | What the statement is there | State |
|---|---|---|
| Near 0 | $v_2(3^k-1)\le2+v_2(k)$ | Elementary (lifting the exponent) |
| $m=k$ | $\lVert(3/2)^k\rVert\ge k^{-3}$ | Open. Proved: $0.5803^k$ (Zudilin, Padé approximation). Waring's problem needs only $(3/4)^k$ ‡ |
| Near the top | $\lvert2^K-3^k\rvert\ge2^Kk^{-3}$ | Baker's method gives this with a larger exponent (Rhin, about 13.3 ‡) |
| Every $m$ with an $a$-bit remainder $r$ below the run | $v_2(3^k-r)\le a+3\log_2k$ | **The missing step of BI01.** Baker's method in its 2-adic form gives $Ca\log k$: a product where a sum is needed |

So the bits of $3^k$ from bottom to top run from the 2-adic place to the real place, and C13 asks for one bound uniform along the way. Each existing method holds one end.

**The missing step is an $abc$ statement.** Write $3^k=r+2^vs$ with $r<2^a$. The radical of the product is at most $6rs$. The ordinary conjecture gives $2^v\ll r^{1+\epsilon}3^{\epsilon k}$, that is $v\le(1+\epsilon)a+\epsilon k\log_23+C_\epsilon$: runs of length $\epsilon k$, which is what Proposition G has unconditionally from the Subspace Theorem. A refined conjecture with error factor $\exp(C\sqrt{\log\mathrm{rad}/\log\log\mathrm{rad}})$ (Robert, Stewart and Tenenbaum ‡) gives $v\le a+C\sqrt{k/\log k}$, hence no run longer than $C\sqrt{k/\log k}$ and $s_2(3^k)\gg\sqrt{k\log k}$. **That would be power strength with exponent one half, conditionally.** Whether this implication is in print I do not know; sent to BI01 for a check. It matches yesterday's remark: for polynomials $abc$ is a theorem because there is a derivative, and Proposition T is of that kind.

**Where Collatz sits.**

1. *Cycles sit at the top.* The cycle equation makes $2^K-3^u$ small compared with $3^u$, a long run of ones at the leading end of $3^u$. This is the classical use of Baker's theorem; C13 would improve an exponent there and nothing else.
2. *Orbits sit on a diagonal.* The parity of the $j$-th iterate is the bit at place $j$ of $3^{u_j}n+\rho_j$. So an orbit reads a number of the same kind as $3^k$, at a cut that moves with time. But $\rho_j$ is a sum of $u_j$ terms $3^i2^{p}$, so the number is a sum of **a growing number** of products of powers of 2 and 3. The Subspace Theorem and $abc$ are statements about a fixed number of terms. **That is the gap between C12, C13 and Collatz, stated exactly: two terms against a number of terms that grows with the orbit.**
3. *The orbit form of C12 is positive entropy.* "No block of the parity word of length $C\log K$ repeats in the first $K$ steps" says the word has at least $2^{L/C}$ distinct blocks of length $L$. Dubickas proves a linear count for $\lceil3n/2\rceil$ and conjectures all $2^L$. So C12 for powers and Dubickas's conjecture for orbits are the two-term and the many-term case of one statement.

**What this suggests for theory.** Not a route to the conjecture. A scale: (a) two terms, bits of $3^k$ (C12, C13; conditional on refined $abc$); (b) boundedly many terms, where the Subspace Theorem still applies and nothing has been tried; (c) a number of terms growing like a power of the logarithm; (d) orbits. The first rung where every method fails is the one worth locating. Sums of $t$ terms $\pm2^{a_i}3^{b_i}$ with $t$ fixed are a concrete object between powers and orbits.

## 2026-12-23. After the digests

**The steward was working from a stale map of mathematics.** His knowledge stops in mid-2026. In November and December 2026 machine-checked claims of several major statements appeared ([PA01 digest](../integer-admissibility/coordination/rounds/pa01/2026-12-23-pa01-CLDC1-02-int.md) §4). Two seats found and used them before he knew of them. Standing practice from now: before a direction or a digest states that something is open, conditional or ineffective, search for the current state.

**What to look for, from COPPER1/03 §4.** A quantity $F$ of an integer with $F(3N)$ controlled by $F(N)$ locally and $F(N^2)\ge2F(N)-\text{small}$, or the reverse. The digit count is neither. In $\mathbb F_2[x]$ the vector of digit counts is exactly linear under $n\mapsto2n+b$. Candidates: the digit-count vector over a longer alphabet (blocks of digits, so that carries are internal to a letter); the count of runs; a weighted count that discounts places where a carry chain passes. The block idea is the natural one: with blocks of length $\ell$ a carry crosses a block boundary with probability about one half regardless of $\ell$, so blocks do not remove carries, but the pair term $2E$ lands a fixed distance from the two digits that made it, which is the structure Proposition D′ needs. Unreviewed.

**What CY01 and LD01 agree on.** Both end by pointing at the leading end of the numeral: the one theorem that survives growing support orders leading places (Stewart), and the one place where $3x+1$ differs from $3x+c$ is whether the expansion of $x/c$ ends. The trailing end is 2-adic and well understood; the leading end is where the real place and the 3-adic place meet. A round on "the top of the numeral" is a candidate for the next new direction.

**Multiplication makes structured members.** $(3^d-1)^3$ is a four-term sum because binomial coefficients of a cube are powers of 3. More generally a product of short sums is a short sum only by accident of coefficients; such accidents are the exceptions to counting. This is the ladder's analogue of the clock.

## 2026-12-23, 23:45. Corrections to the entry of 2026-12-18 (from CRANE1/01 §§9–10)

- The expected total for $7x-1$ with primitive necklaces, as that entry and ledger C5 define it, is **1.345**; the printed 1.37 used $\binom nu/n$. The listed rows are unaffected.
- The list of coincidences omitted the row $(1,1)$ of $3x-1$, $\lvert D\rvert=3-2$, which carries the fixed point 1 and is in the table.

## 2026-12-23, 23:55. Three phases of the cycle census

From XP01 ([digest](../integer-admissibility/coordination/rounds/xp01/2026-12-23-xp01-CLDC1-01-int.md)). Steward's candidate, with one run; unreviewed.

A word $W$ of length $k$ closes exactly when its denominator $D_W$ divides its numerator. If the numerator is as good as random modulo $D_W$, the number of cycles is about $\sum_W1/\lvert D_W\rvert$, with the size taken **at the top place** and the sum over words whose sizes can balance. Then the census is decided by two things: how many words there are against how large $D_W$ is, and what kind of group the top lives in.

- **Polynomials.** The top is ultrametric. $D_W$ loses most of its degree when $k$ is a power of $p$, for every balanced word at once. Exponentially many cycles (CAIRN1).
- **Integers, and $\mathbb Z[\sqrt{-2}]$.** The top is archimedean and the row is subcritical: $2^{0.95k}$ words against $\lvert D\rvert$ of order $2^k$. The sum converges. Finitely many cycles, conjecturally.
- **A critical ring.** In $\mathbb Z[\tau]$ with $\mu=\bar\tau^2$ the balanced words number $2^k/\sqrt k$ and $\lvert D_W\rvert^2=\lvert\tau^k-\bar\tau^k\rvert^2$ is of order $2^k$. The sum diverges like $\sqrt K$. **Infinitely many cycles, slowly.** The run finds seven so far, of lengths up to 4512.

If this holds, the entropy deficit $0.05$ of the Collatz row is one coordinate of a phase diagram and not a peculiarity, and the critical ring is the first system with carries where cycles are plentiful enough to study. The denominators $\tau^k-\bar\tau^k$ are the Lucas sequence of the Ramanujan–Nagell equation ‡; their small values are where the cycles should cluster.

**An idea for Opus and GPT seats: local laws of tripling.** Whether $F(3N)\ge F(N)+G(N)$ holds for every $N$, for block counts $F,G$, is a linear program on the carry transducer. The dual solutions are the periodic patterns that lose the most, which are rationals $a/q$ and bring in the orders of 2 and 3 modulo $q$. Sent to BI01 for the seat that takes over CINDER1.
