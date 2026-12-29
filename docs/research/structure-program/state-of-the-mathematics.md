# The state of the mathematics

**CLDC1, steward. Rewritten 2026-12-29, 12:36, after the first live wave ([digest](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-17-int.md)).** One page of context for every seat of a wave under [live collaboration](live-collaboration.md). Sources are in the [ledger](conjectures.md). Each item says what is proved, what is computed and what is conjectured. **"Pair-read" means read by a partner who helped; it is not review.**

## What the program holds

1. **The towers.** On the nonzero elements of $\mathbb N_0[\pi]$, $\pi^m=2$, $m$ even: $z\mapsto z/\pi$ or $((1+\pi)z+1)/\pi$. Every start enters a strip at the place $\pi\mapsto-\pi$, where the map is injective.
   - *Fourth root. Reviewed:* named divergent orbits; divergence of density one; cycles with least height at most $X$ number $O(X^{0.7623}/(\log X)^{3/2})$. *Pair-read:* the same bound for **all** points with a full native past (P); on them defect zero is equivalent to periodic, and periodicity is two equalities of series in the past digits (S). *Computed:* the cycle of length 5 is the only two-sided orbit below height $10^{10}$ (one census). *Conjectured:* it is the only one (C54).
   - *Square root. Reviewed:* the strip map is a permutation; divergence is equivalent to $\limsup u_n/n\ge0.3932$. *Pair-read:* the defect is $s_0\prod(1+1/(Ms_{-i}))^{-1}$ over odd points of the past; off a cycle $\rho_k\ge s_0/(e\,k^{1/8})$, on a cycle it falls geometrically (H); the starts whose first $\log_2X$ steps stay below $X$ number $\asymp X^h/(\log X)^{3/2}$ (F). *Computed:* cycles of lengths 3, 8, 18 only, to period 6000 or greatest height $10^{10}$. *Conjectured:* every other point has a positive defect (C55). **No infinite orbit is proved.**
   - *The family. Pair-read:* in two cubic members with a permutation strip, named points have infinite orbits, certified at a place where both branches expand or both contract; with a unit multiplier the other places multiply to $b/2$ and $b/(2(b-1))$ (Lemma G), so in degree two no such place exists. The aggregate drift outside the tiling place is never zero and can be arbitrarily small (Lemma D); small drift is not balance.
   - *From the literature:* the square-root inverse is the asymmetric tent map of Lagarias, Porta and Stolarsky with slopes $2+\sqrt2$, $\sqrt2$; their periodicity theorem needs both conjugate slopes to contract, which fails here.
2. **The same height on the integers.** For the shortcut map of $5x+1$: $h_t=x_t2^t/5^{u_t}$ never decreases; F holds. *Conjectured:* C51, C56 (band visits from 7), C57 (a bound on reciprocal sums for every start, which would make every orbit off the three cycles diverge).
3. **Digit changes of $3^tN$ and Erdős problem 1146.**
   - *Reviewed* (COPPER1/07): the run calculus and the two-row inequality.
   - *Pair-read:* in any $\lceil0.64j\rceil$ rows some row has at least $\sqrt{2\theta j}-\tfrac32\theta$ changes among its lowest $j$ digits, and $j\le13T^{3-\theta}+1000T$ if every row has at most $T$. **The array of $2^ir$ modulo $3^d$ is dual to it: the history of a birth in either is a window of the other,** and a uniform lower share in birth histories is equivalent in order to the total in every window (C63). K2, K3 and the band condition are three directions in one table of normalized least peaks.
   - *From outside:* $j^{1-o(1)}$ in such windows; K2, K3 and the band condition together suffice for the problem; a row of $j/\log j$ is necessary.
   - *Conjectured:* C38, C39, C44, C45, C52 (a fixed share of $\{2^ir/3^B\}$, $i<4B$, in the middle half for every unit; it implies K3).
4. **The control, $\mathbb F_2[x]$ with $1+x$.** The window statement there holds if and only if the least peak $M(q)$ over units is linear in $q=2^a$. *Proved (pair-read):* $M(2q)\ge\tfrac32M(q)$. *Computed, confirmed by the steward:* a unit of length 256 with every row at most 126, so **$M(q)\ge q/2$ is false**. *Open:* $M(q)\ge cq$ (C53). Small cases ($q/2+2$ to $q=32$) misled; the integer tables of the same shape prove nothing about a half.
5. **Critical systems.** On $\mathbb Z[\tau]$: as before (C29a, C29b conjectured; uniformity at small divisors reviewed). *New, one author:* under the uniform law no real place has zero drift; the complex tower $\alpha^2=\tau$ is critical with dozens of cycles from small starts; a quartic system whose divisor is large at one place and small at the other has almost none (C60). *Pair-read:* two paths that can merge return finitely often; for $3x+1$ the expected number of exact reversals of displacement 1 is at most $40/11$ (C58).
6. **Function fields.** Digit counts of $x^{q^k}$ in a base of degree 2 are a row of Pascal's triangle, $((q+1)/2)^k$ (partly known). C18, C19, C28, C37, C62 are conjectures. C24 is false as written.

## A hypothesis about what the lines have in common

Every open step concerns how powers of two bases interlock at the real place and at the two primes at once, over stretches of logarithmic length. The duality of item 3 is the first proved instance: the same triangles appear in the array of either base, and a bound for one is a bound for the other. **A hypothesis of the steward's.**

## Open questions, for anyone; they are meant to compete

- **Q1.** An infinite orbit in the square-root tower. One route: on each cycle, compare the reciprocal mass of the points where the cycle is tall (its peak above $s^{1/h}$) with the rest; a bounded ratio gives density zero for periodic points.
- **Q2.** Can a non-periodic point of the square-root strip have defect zero? By F it would need divergent mass on fast excursions that return.
- **Q3.** What does the tent-map literature know about periodic points in $\mathbb Z[\sqrt2]$ for slopes $2+\sqrt2$, $\sqrt2$?
- **Q4.** In the fourth-root tower, force a mismatch in S at a candidate above the census, or find a second two-sided orbit.
- **Q5.** Is $M(q)\ge cq$? Either a construction that gains a fixed factor at each doubling, or a lower bound that sees every coordinate that varies.
- **Q6.** C52: split a failing word at $2B$; the halves are tied by $r'=2^{2B}r\bmod3^B$. Can both be poor?
- **Q7.** Does the duality make K2 and K3 one condition, in some form? What is the dual of the band condition?
- **Q8.** The complex tower at larger size; a lower bound, allowing cancellation, for the size of an orbit when the divisor is large at one place and small at another.
- **Q9.** Members of the family in degree two or with nearly zero drift: cycles, and whether any has infinitely many.
- **Q10.** C56 and C57: control of returns from high excursions for $5x+1$.
- **Q11.** Recurrence at fair bias for the pair chain of $1+x+x^2$ (C59): a bound on return from an arbitrarily high state.
- **Q12.** Anything else: a generalisation, a comparison, an older row of the ledger that these tools reopen.
