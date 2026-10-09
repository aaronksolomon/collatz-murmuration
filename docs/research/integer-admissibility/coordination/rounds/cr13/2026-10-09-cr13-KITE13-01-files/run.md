# KITE13/01 bounded probe prerecord: absorption-order obstruction

- Active invocation: KITE13; 2026-10-09 America/Los_Angeles.
- Domain: all integers a from 2 to 31, odd a requiring calculation, even a excluded analytically because 3 divides 2^a-1 and does not divide D.
- Predicate: for odd a > 1 let Q = 2^a-1 and tau = multiplicative order of 3 times the inverse of 2 modulo Q. Calculate tau and gcd(a,tau); check whether any gcd equals 1. Exact modular order certification is required.
- Mathematics: for n = u + ak, absorption R=1 iff Q divides D iff tau divides u. On a coprime row gcd(u,z)=1 and a divides z, so gcd(a,tau)>1 forces R>1. A case with gcd(a,tau)=1 is a possible absorption escape, NOT an integer cycle.
- Command/environment: one Python 3 script in the supplied local Python kernel, with sympy.ntheory.n_order and factorint if available; built-in pow and math.gcd to independently certify minimal order. No network, packages, GPU or jobs.
- Limits: 30 a values, Q <= 2^31-1; no Collatz trajectory search, no unbounded search, abort if unexpected resource cost.
- Checkpoints: tabulate odd a, Q, tau, gcd, prime divisors of tau, and verify pow(h,tau,Q)==1 and pow(h,tau//p,Q)!=1 for each prime p | tau. Report failed cases and a constructive escape or conditional no-go where warranted.
- Proper scope: all algebra is row/alphabet and does not imply endpoint attainment; a=1 R=1 branch remains fully open.

## Exact outcomes — completed finite probe

Environment: local Python 3 / sympy; elapsed about 0.001 seconds for 15 odd a computations, no external access. The builtin modular-power checks verified pow(h,tau,Q)=1 and pow(h,tau//l,Q)!=1 for each prime divisor l of tau, establishing the exact multiplicative orders below. Even a are excluded analytically via the factor 3. NO integer-cycle or legal-profile enumeration was run.

| a | Q | tau_a | gcd(a,tau_a) |
|---:|---:|---:|---:|
| 3 | 7 | 6 | 3 |
| 5 | 31 | 30 | 5 |
| 7 | 127 | 126 | 7 |
| 9 | 511 | 36 | 9 |
| 11 | 2047 | 88 | 11 |
| 13 | 8191 | 910 | 13 |
| 15 | 32767 | 150 | 15 |
| 17 | 131071 | 131070 | 17 |
| 19 | 524287 | 524286 | 19 |
| 21 | 2097151 | 504 | 21 |
| 23 | 8388607 | 178480 | 23 |
| 25 | 33554431 | 450 | 25 |
| 27 | 134217727 | 131328 | 27 |
| 29 | 536870911 | 39672 | 29 |
| 31 | 2147483647 | 715827882 | 31 |

For each odd **prime** p <= 31, a shorter independent check avoids calculation of the full order: choose the listed prime r dividing Q_p=2^p-1. The final column is pow(3*inv(2) mod r, (r-1)/p, r), exactly computed and never 1. By Fermat's theorem the order modulo r divides r-1, and nontriviality of this power forces p to divide the order. Since r divides 2^a-1 whenever p divides a, p also divides tau_a. The primality of each r and r | (2^p-1) are finite exact checks.

| p | witness prime r | modular power != 1 |
|---:|---:|---:|
| 3 | 7 | 4 |
| 5 | 31 | 8 |
| 7 | 127 | 32 |
| 11 | 23 | 8 |
| 13 | 8191 | 64 |
| 17 | 131071 | 64 |
| 19 | 524287 | 4 |
| 23 | 47 | 14 |
| 29 | 233 | 32 |
| 31 | 2147483647 | 536870912 |

**Certified finite-domain result:** every 2 <= a <= 31 has R>1 on coprime rows; stronger, for arbitrary a>1, if a is even OR has any prime factor among 3,5,7,11,13,17,19,23,29,31, then R>1 on a coprime row. Consequently a>1 with R=1 on a coprime row would require all prime factors of a >=37. These are row/alphabet obstructions only; a=1 (including full-D prime cases) remains automatic R=1.

**Next discriminator:** search for a proof or counterexample to gcd(a,tau_a)>1 on the remaining 37-rough a, with a new bounded/prerecorded domain if needed; independently explore an a=1 same-word endpoint gate. Do not claim the finite table is a universal number-theoretic theorem.

