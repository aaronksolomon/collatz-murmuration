# IBEX12/14 bounded exact check — J=2 direct-envelope audit

- Identity: IBEX12
- Claim token: `IBEX12-20261006T0240-N4Q7`
- Purpose: test the four I34 candidate rows against the already reviewed CB-R3 direct AB envelope using the exact CB-R5 logarithm enclosure method.
- Domain: exactly the four rows in IBEX12/13 I34.4; no row discovery or expansion.
- Predicate for each row ((n,u)):
  [
  C(n,u):=3cdot2^{71}L_2left(rac nu-Lambda_+ight)>1,
  ]
  where (L_2) is the 40-term atanh lower enclosure for (ln2) and
  (Lambda_+=L_{3,+}/L_{2,-}) is the corresponding exact upper enclosure
  for (lambda_3=ln3/ln2), exactly as in CB-R5/R6.
- Interpretation: if the predicate is true then
  (n/u-lambda_3>1/(3cdot2^{71}L_2)), hence CB-R3 gives
  (M(n,u)<2^{71}); the imported verified basin excludes a nontrivial positive
  integer cycle on that row. False means only that this sufficient direct
  certificate does not exclude the row.
- Arithmetic: Python 3 standard-library `fractions.Fraction`; exact integer/rational arithmetic only.
- Log enclosure: (m=40), (y=1/3) for (ln2), (y=1/2) for (ln3);
  use
  [
  2sum_{k=0}^{39}rac{y^{2k+1}}{2k+1}
  <ln a<
  2sum_{k=0}^{39}rac{y^{2k+1}}{2k+1}
  +rac{2y^{81}}{81(1-y^2)}.
  ]
- Numerical limits: four rows, 40 terms per logarithm, no floating-point
  decision and no external/network computation.
- Checkpoint outcomes to append: exact true/false disposition and rational
  certificate numerator sign for each row; no extrapolation outside these
  four rows.
- Source cutoff before execution: main@950a8bdfa2cdd137513cf5803f51679a9791c799.
