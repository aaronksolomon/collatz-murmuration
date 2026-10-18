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


---

## Executed preregistered test (2026-10-17), complete result

**Execution status:** Completed exactly the 15 predeclared odd values of
\(a=3,5,\ldots,31\), using Python 3 stdlib; no other values,
external sources, packages or numerical scans were used.
Integer factoring uses complete trial division; the extracted
order is checked by \(v^{d_a}=1\bmod Q_a\) and
\(v^{d_a/p}\ne1\bmod Q_a\) for *each distinct prime* \(p\mid d_a\).

**Algorithm (complete executable Python):**

~~~python
from math import gcd
def factor(n):
    d = 2
    out = []
    while d*d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            out.append((d,e))
        d = 3 if d == 2 else d+2
    if n > 1:
        out.append((n,1))
    return out
def mult_order(v, N):
    phi = N
    factorsN = factor(N)
    for p,_ in factorsN:
        phi = phi // p * (p-1)
    d = phi
    for p,_ in factor(phi):
        while d % p == 0 and pow(v,d//p,N) == 1:
            d //= p
    assert pow(v,d,N) == 1
    assert all(pow(v,d//p,N) != 1 for p,_ in factor(d))
    return d, factorsN
for a in range(3,32,2):
    Q = (1 << a)-1
    v = (2*pow(3,-1,Q)) % Q
    d, factors = mult_order(v,Q)
    print(a,Q,d,gcd(a,d),factors)
~~~

**Full results:** Here \(d_a=\operatorname{ord}_{Q_a}(2\cdot3^{-1})\).
The factorizations enable independent verification of the totient
calculation; order primality certificates are the checked modular
tests in the code.

| a | Q=2^a−1 | d_a | gcd(a,d_a) | factorization of Q |
|---:|---:|---:|---:|---|
| 3 | 7 | 6 | 3 | 7 |
| 5 | 31 | 30 | 5 | 31 |
| 7 | 127 | 126 | 7 | 127 |
| 9 | 511 | 36 | 9 | 7·73 |
| 11 | 2047 | 88 | 11 | 23·89 |
| 13 | 8191 | 910 | 13 | 8191 |
| 15 | 32767 | 150 | 15 | 7·31·151 |
| 17 | 131071 | 131070 | 17 | 131071 |
| 19 | 524287 | 524286 | 19 | 524287 |
| 21 | 2097151 | 504 | 21 | 7²·127·337 |
| 23 | 8388607 | 178480 | 23 | 47·178481 |
| 25 | 33554431 | 450 | 25 | 31·601·1801 |
| 27 | 134217727 | 131328 | 27 | 7·73·262657 |
| 29 | 536870911 | 39672 | 29 | 233·1103·2089 |
| 31 | 2147483647 | 715827882 | 31 | 2147483647 |

**Outcome:** Branch 1 of preregistration: for all 15 declared \(a\),
\(a\mid d_a\). This is an exact finite certificate, **not**
proof for all odd \(a\); no counterexample was found on the declared set.
The deductive consequence for every \(a\) divisible by a certified
prime \(p\in\{3,5,7,11,13,17,19,23,29,31\}\) uses
\(Q_p\mid Q_a\), as detailed in BISON15/01 checkpoint 2.
The residual (odd \(a\) with all prime factors at least 37)
is not examined. No follow-up computational expansion was authorized.
