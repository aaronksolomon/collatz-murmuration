# KITE13/01 bounded probe prerecord: absorption-order obstruction

- Active invocation: KITE13; 2026-10-09 America/Los_Angeles.
- Domain: all integers a from 2 to 31, odd a requiring calculation, even a excluded analytically because 3 divides 2^a-1 and does not divide D.
- Predicate: for odd a > 1 let Q = 2^a-1 and tau = multiplicative order of 3 times the inverse of 2 modulo Q. Calculate tau and gcd(a,tau); check whether any gcd equals 1. Exact modular order certification is required.
- Mathematics: for n = u + ak, absorption R=1 iff Q divides D iff tau divides u. On a coprime row gcd(u,z)=1 and a divides z, so gcd(a,tau)>1 forces R>1. A case with gcd(a,tau)=1 is a possible absorption escape, NOT an integer cycle.
- Command/environment: one Python 3 script in the supplied local Python kernel, with sympy.ntheory.n_order and factorint if available; built-in pow and math.gcd to independently certify minimal order. No network, packages, GPU or jobs.
- Limits: 30 a values, Q <= 2^31-1; no Collatz trajectory search, no unbounded search, abort if unexpected resource cost.
- Checkpoints: tabulate odd a, Q, tau, gcd, prime divisors of tau, and verify pow(h,tau,Q)==1 and pow(h,tau//p,Q)!=1 for each prime p | tau. Report failed cases and a constructive escape or conditional no-go where warranted.
- Proper scope: all algebra is row/alphabet and does not imply endpoint attainment; a=1 R=1 branch remains fully open.

## Results

Pending bounded execution.
