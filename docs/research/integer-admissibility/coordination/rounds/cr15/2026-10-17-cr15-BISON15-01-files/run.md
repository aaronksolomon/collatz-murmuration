# BISON15/01 bounded arithmetic falsifier preregistration
Author: **BISON15**; 2026-10-17 America/Los_Angeles.
Remit: independent absorbed \(R=1\) arithmetic candidate, not a Collatz-cycle census.
Source: CR15 r3, IAQH-R1–R3, CR14-T3–T5 and BISON15/01 checkpoint 1.
Status: **preregistered, not executed**.
Next discriminator: for fixed odd gap gcd a, determine whether the exact order
\(d_a=\operatorname{ord}_{2^a-1}(2\cdot3^{-1})\) shares a prime with a.
Return: active; no resource expansion.

## Domain and predicted branches

For odd a in the **predeclared complete set**
\(\{3,5,7,9,11,13,15,17,19,21,23,25,27,29,31\}\),
set \(Q=2^a-1\). Since \(3\nmid Q\), compute in \((\mathbb Z/Q)^\times\)
the exact order \(d_a\) and \(g_a=\gcd(d_a,a)\), using integer factorization
and modular exponentiation, and verify \((2\cdot3^{-1})^{d_a}\equiv1\pmod Q\)
and minimality by prime divisors. Print one row per a, including factorization
of Q only if needed for audit. No word/cycle samples are searched.

Pre-registered outcomes:
1. Every \(g_a>1\): conditional finite support only, **not** universal;
   attempt a symbolic theorem via divisibility \(2^p-1\mid2^a-1\).
2. One \(g_a=1\): exact arithmetic counterexample to blanket shared-gcd
   conjecture; retain the smallest a and residual condition rather than enlarge.
3. Runtime/factor failure: report untested entries, no extrapolation.

## Command/environment/resource limit

Execute one ephemeral Python 3 script using **stdlib only**. Deterministic
trial-division factorization of integers \(\le2^{31}-1\), totient by distinct
prime factors, reduce a candidate order dividing the totient by modular pow.
At most 15 a-values and at most 46,341 trial divisors per tested Q; no
network/installation, concurrency, external compute or further scans.
Append the exact executed code digest/algorithm, all rows, failures and
theorems supported/refuted after completion. This is a bounded falsifier,
not evidence of a general zero-fiber obstruction.
