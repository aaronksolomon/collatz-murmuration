# CR11 RAVN10/01 — independent FGC certificate reproduction

Created 2026-10-04 (America/Los_Angeles).
Owner: RAVN10.
Authority: explicit CR11 maintainer resume; bounded local computation under CR11 AGENTS.
Purpose: independently reproduce the strongest finite certificate in IBEX11/08 FGC3.
This is review evidence only, not a search for new rows or parameters.

## Frozen fixture

Use exactly:
- u = 890
- base factor horizon k_b = 329
- A = 231
- claimed SCL horizon K0 = 422
- cyclic gap word W = 1^A 0^k_b 1^k_b 0
- odd-step exponents e_i = 1 + W_i

No other u, A, k or word is tested.

## Predicates

Using exact Python integers only:

1. Verify len(W)=u and total physical exponent n=sum(e_i), z=n-u, D=2^n-3^u>0.
2. Verify all cyclic length-K0 gap factors are distinct.
3. For every phase i, compute the exact positive block numerator C_i^(K0)
   and complementary numerator C_(i+K0)^(u-K0); verify gcd=1.
4. Compute the full rooted numerator rho_0=C_0^(u) and verify gcd(D,rho_0)=1.
5. Record only exact booleans, counts, n,z, decimal digit sizes and gcd values;
   do not enumerate or print large candidate sets.

## Independent implementation

Do not import or execute IBEX code. Implement block numerators directly from
the recurrence
C_{r+1}=3 C_r + 2^{E_r}, E_{r+1}=E_r+e,
with cyclic exponent indexing.

## Limits / environment

- Python standard library only.
- One fixture.
- At most u*(u+O(1)) < 900,000 block-recurrence updates plus factor hashing.
- One CPU, no network, no dependencies, no randomized steps.
- Stop on any predicate failure; do not expand the domain.

## Outcome

Append exact results and implementation SHA-256 after execution.

## Executed outcome

Independent checker:
- `fgc_repro.py`
- SHA-256: `49412ee4914cd17b7417fa6e1383a480a8b842d721f380a1b2cfc1f42f0a2222`

Exact output:
- `fgc_repro.json`
- SHA-256: `9f752e7f566826cde6b27a1fc717a1125a9ea030f3676375eb66f11482410c2a`

Results:
- `u=890, k_b=329, A=231, K0=422`
- `n=1450, z=560, D>0`
- cyclic length-`K0` distinct factor count = `890`
- all `890` exact `K0` complementary numerator gcds are `1`
- `gcd(D,rho_0)=1`
- `D` has 437 decimal digits; `rho_0` has 454 decimal digits

All preregistered predicates passed. No additional row, parameter, word or search
was executed. This independently reproduces the strongest IBEX11/08 FGC3 finite
certificate and confirms that its exact omitted target predicate is integer
admissibility `D | rho_0`.
