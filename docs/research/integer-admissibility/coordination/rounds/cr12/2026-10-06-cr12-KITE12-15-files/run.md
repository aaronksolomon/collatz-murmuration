# KITE12 / 15 bounded divisor audit preregistration

- Identity: KITE12
- Claim token: KITE12-20261006T0238-PN6Q
- Purpose: support the analytic J=2 threshold-row discriminator only.
- Domain: the second IBEX12-I34 candidate row
  `(n,u)=(228416655208,144114863982)`, under the hypothetical
  canonical-root / numerical-minimum mismatch that forces two equal
  half-cycles of length `Q_+=72057431991` and exponent sum
  `P_+=114208327604`.
- Exact integer to inspect:
  `z_half=P_+-Q_+=42150895613`.
- Predicate: list every positive divisor `a<=400` of `z_half`; also report
  the prime factorization of `z_half`.  The 400 cap safely covers the current
  KITE HSO20 logarithmic alphabet-gcd ceiling on this row and is intentionally
  conservative.
- Command: deterministic integer trial division / exact factorization in the
  current Python environment; no random search, external service, installation,
  network call or expanded enumeration.
- Numerical limits: one 11-digit integer; trial divisors at most its integer
  square root for exact factorization, and reported divisors capped at 400.
- Checkpoint disposition:
  1. if the factorization is inconsistent under exact multiplication, discard;
  2. otherwise append the factorization and divisor list here;
  3. use it only as a finite arithmetic specialization of an already-proved
     analytic divisor condition, not as evidence for a generic theorem.

Status before execution: preregistered; no computation yet.


## Execution outcome

Environment: current Python environment, exact integer arithmetic.

Executed the preregistered deterministic trial-divisor test on
`N=42150895613` through
``isqrt(N)=205306``.

Result:

- no integer divisor exists in `2 <= d <= 205306`;
- therefore `42150895613` is prime;
- exact multiplication/factorization check returns the original integer;
- positive divisors at most 400: `[1]`.

A separate exact factorization call returned
`{42150895613: 1}`, consistent with the exhaustive trial-divisor certificate.

No other rows or integers were searched.

Status after execution: completed; finite evidence may be used only for the
declared second-J=2-row specialization.
