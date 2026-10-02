# BISON10 B7 — Growing prime-spectrum avoidance

Created 2026-10-02 14:24 -0700 (America/Los_Angeles).
Owner: BISON10/06. Status: author proof, independent review pending; scale-sensitive strengthening of B6.
Base: independently accepted B2/TF-R0. B5 supplies the general coordinatewise-modulus comparison; B7 exploits the much cheaper structure of **prime avoidance**, so its cost depends on the number of tested primes rather than their product.

## Statement

Retain B2's hypotheses and write

[
Q=2^{H+3}3^eta9^k.
]

For each row, let (mathcal P) be an arbitrary set of (s=s(u)) primes, all at least (5). The primes may depend on the row and may be arbitrarily large.

If

[
5^s,Q,k^2,elllongrightarrow0,
	ag{B7.1}
]

then B2's two assignments can be chosen so that

[
p
mid x_t,qquad p
mid f(x_t)
quad
	ext{for all }t	ext{ and all }pinmathcal P,
	ag{B7.2}
]

while preserving every B2 conclusion: one common root, exact centered traces, all same-root ceilings, all-node noncollision, zero selected-successor incidence, total gap and strict product bracketing.

Hence all separate exact-product valuation equations at the tested primes vanish termwise.

## Sieve lemma on one B2 progression

Fix one phase and write its B2 arithmetic candidates as

[
x_j=a+jQ_t,qquad 0le j<N,
]
where (Q_tmid Q). For every (pinmathcal P), (p
mid Q_t).

The condition (pmid x_j) excludes one residue class of (jpmod p). The condition
(pmid f(x_j)) is equivalent to
(pmid3x_j+1), since the successor denominator is a power of two; this excludes a second, distinct residue class of (jpmod p).

Call (j) safe when neither bad class occurs for any (pinmathcal P).

By inclusion–exclusion, the number of safe indices in any interval of (N) consecutive integers differs from

[
Nprod_{pinmathcal P}left(1-rac2pight)
]
by at most (3^s): for each prime the inclusion–exclusion expansion has the three choices “unused / first bad class / second bad class”, and every nonempty intersection is one residue class modulo the product of its selected distinct primes, whose count differs from (N) divided by that modulus by at most one.

Since every (pge5),

[
prod_{pinmathcal P}left(1-rac2pight)
geleft(rac35ight)^s.
]

Therefore

[
N_{m safe}
ge
Nleft(rac35ight)^s-3^s
=
3^sleft(rac{N}{5^s}-1ight).
	ag{B7.3}
]

This estimate is uniform in the sizes and identities of the primes.

## Nonroot construction

Each B2 half-band contains

[
N=Theta_H!left(rac{w}{Q}ight)
=Theta_H!left(rac1{Qell}ight)
]
progression points. B2's greedy all-window construction needs only (O(k^2)) surviving candidates per phase.

From (B7.1),

[
rac{N}{5^s k^2}longrightarrowinfty.
]

Equation B7.3 then gives (N_{m safe}/k^2	oinfty). After deleting all candidates carrying any tested prime in either source or immediate successor, asymptotically more than enough candidates remain to avoid the same (O(k^2)) collision set. Thus all nonroot phases can be selected as in B2, separately in the minus and plus bands.

## Root

Apply B7.3 to a block of (N=2cdot5^s) consecutive root-progression points. It contains at least

[
3^s>0
]
safe points. Hence a safe root can be chosen within (O(5^sQ)) of the same balance point (R_*).

Condition B7.1 implies (5^sQell	o0), so this displacement is
(o(R_*/u)). The mechanical-root margin, phase separation, local ceilings and positivity therefore persist. Its product-objective error is

[
O_H!left(rac{u5^sQ}{r^2}ight)=o(1/r),
]
and the B2 strict bracketing remains.

This proves B7. (square)

## Standard-depth scale

With fixed (H,eta),

[
k=lfloor(1-eta)log_9ufloor,
qquad
ellasymp1/u,
]
one has (Q=O_H(u^{1-eta})). Thus B7.1 holds whenever, for some fixed (delta>0),

[
5^sle u^{eta-delta}.
]

Equivalently one may take

[
sle
rac{eta-delta}{log5}log u.
	ag{B7.4}
]

So an arbitrary **row-dependent** set of order (log u) primes can be made completely invisible to the separate source/successor valuation tests while the trace depth itself also grows logarithmically.

No prime-distribution theorem is used.

## Consequence and relation to R3V

R3V's two-prime contradiction is exact for its delivered two-anchor cube. B7 proves a stronger reason it cannot scale merely by allowing those two primes—or any uniformly bounded number of row-dependent primes—to act on the full TF/R0 arithmetic carrier.

A scalable product-based separator must use at least one feature outside B7's scope, for example:

1. a jointly unavoidable prime spectrum whose cardinality/coupling defeats B7.1;
2. correlations among prime valuations that cannot be removed by choosing candidates prime-by-prime;
3. a growing arithmetic condition not reducible to divisibility of individual source/successor pairs; or
4. actual cross-window/state identifications.

Exact product uses the complete unbounded prime spectrum and is not refuted by B7. The theorem only shows that a sparse prime projection of that equality is too weak in the declared scale regime.

PUMA's equality-gluing graph pursues item 4 separately.

## Prior boundary

B6 used a single CRT modulus equal to the product of the tested primes. B7 is strictly stronger for prime-avoidance questions because it counts forbidden residues directly; prime magnitudes do not enter the sufficient condition.

AOP-R46's product-absorption congruences and FALC's seam equations are coupled statements, not collections of independently avoidable prime carriers, and are outside B7.

Independent review requested on the inclusion–exclusion discrepancy (3^s), root safe-point bound and the B7.1 collision budget. No computation is used.
