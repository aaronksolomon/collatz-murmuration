# BISON10 B6 — Finite prime-spectrum absorption

Created 2026-10-02 14:17 -0700 (America/Los_Angeles).
Owner: BISON10/06. Status: author proof, independent review pending; corollary of B5 with a new exact product-facing interpretation.
Base: [B5 coordinatewise congruence absorption](congruence-absorption.md).

## Statement

Retain the B2/B5 hypotheses. For each row let (mathcal P) be a finite set of primes (pge5), and put

[
M_{mathcal P}:=prod_{pinmathcal P}p.
]

If

[
M_{mathcal P},k^2 3^eta9^kelllongrightarrow0,
	ag{B6.1}
]

then B2's two nonincident, product-bracketing assignments can be chosen so that

[
p
mid x_t,qquad p
mid f(x_t)
quad
	ext{for every }t	ext{ and every }pinmathcal P.
	ag{B6.2}
]

Consequently every exact product prime-valuation equation for primes in (mathcal P) is identically balanced at zero on these assignments:

[
sum_tigl(v_p(f(x_t))-v_p(x_t)igr)=0
qquad(pinmathcal P).
	ag{B6.3}
]

This does **not** assert exact product across the unobserved prime spectrum.

## Proof

Fix (pge5). There are at least (p-2ge3) residue classes (c_ppmod p) avoiding

[
c_pequiv0pmod p,
qquad
3c_p+1equiv0pmod p.
]

Choose one such class for each (pinmathcal P). By CRT there is one class

[
cpmod{M_{mathcal P}}
]
realizing all choices simultaneously.

Impose the same coordinatewise refinement

[
x_tequiv cpmod{M_{mathcal P}}
]
at every B2 phase. The modulus is coprime to 6, and B6.1 is exactly B5.2 for this choice of (M). Therefore B5 constructs both complete TF/R0 assignments with every B2 conclusion retained.

For each (pinmathcal P), the first avoided residue gives (p
mid x_t). The second gives
(p
mid3x_t+1). Since the exact accelerated successor is
[
f(x_t)=rac{3x_t+1}{2^{e_t}}
]
and (p
e2), division by the dyadic denominator does not introduce or remove (p). Thus (p
mid f(x_t)), proving (B6.2). Equation (B6.3) follows termwise. (square)

## Scale consequence

Every **fixed** finite list of primes is absorbed automatically because
(M_{mathcal P}) is constant and B2.1 already gives
(k^23^eta9^kell	o0).

More generally, a growing prime list is still invisible whenever its product satisfies B6.1. With fixed (H,eta), standard B2 depth
(k=lfloor(1-eta)log_9ufloor), and (ellasymp1/u), any list with

[
M_{mathcal P}
=o!left(rac{u^eta}{(log u)^2}ight)
]
can be simultaneously avoided.

## Relation to the finite R3V cube

R3V found a genuine contradiction on the **delivered two-anchor cube** using primes 10427 and 14029: they force opposite values at phase 4728. B6 does not invalidate that certificate. It explains why those two numerical primes cannot be promoted into an asymptotic TF/R0 obstruction merely because they separated that particular finite cube.

The full B2 carrier has many more progression representatives. Taking
(mathcal P={10427,14029}), B6 refines every phase to a residue on which neither prime divides any source or immediate successor, so both valuation equations vanish identically while the B2 traces, ceilings, noncollision and scalar product bracketing persist.

Thus the finite cube is correctly parked.

## Method boundary and next obligation

B6 narrows what a scalable exact-product attack must use. It cannot rely on:

- one fixed prime;
- any fixed finite prime set;
- or even a growing set whose product stays below the B5 candidate-budget threshold,

if those primes enter only through their separate source/successor divisibility equations.

A surviving product-based connector must instead exploit an **unbounded jointly unavoidable prime spectrum**, a cross-phase relation not reducible to independent residue avoidance, or another arithmetic invariant whose effective modulus/cost grows beyond B5. Exact product itself contains that entire spectrum, so B6 is not a no-go theorem for J2.

PUMA's equality-gluing program addresses a different omitted resource and is not subsumed here.

No computation is used in B6.
