# CR11 RAVN10/01 — independent CIS2 calibration on frozen FGC fixture

Created 2026-10-04 (America/Los_Angeles).
Owner: RAVN10.
Purpose: independently reproduce FALC CIS2 failure on the already-reproduced
IBEX FGC fixture. This is one fixed review calculation, not a search.

## Frozen fixture
- u=890, k=422, A=231, base k_b=329
- W=1^A 0^k_b 1^k_b 0, e_i=1+W_i
- n=sum e_i, D=2^n-3^u, r=u-k
- d=gcd(u,k)=2, m=u/d, q=k/d

## Predicate
For each of the d shift orbits t=a mod d:
1. compute P_k=product C_t^(k) mod D;
2. compute P_r=product C_t^(r) mod D;
3. compute
   R_a = 2^(q n) P_r - (-1)^m 3^(r m) P_k mod D;
4. verify R_a != 0 on both orbits.

Use an independent direct block-numerator recurrence; do not import FALC/IBEX code.

## Limits
Python standard library only, one fixture, two orbits, fewer than one million
block-recurrence updates, one CPU, no network/randomness/dependencies.
Stop after the two residual booleans; do not expand parameters.

## Outcome
Append exact residual-zero booleans, digit lengths and implementation/output hashes.
