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

## Outcome

Executed exactly the preregistered four predicates using Python 3 `fractions.Fraction` and the stated 40-term enclosures. No floating-point value was used for a decision.

For each row, the table reports the sign of
[
3\cdot2^{71}L_2\left(\frac nu-\Lambda_+\right)-1.
]

| k | n | u | predicate | exact numerator sign | decimal orientation only |
|---:|---:|---:|:---:|:---:|---:|
| -1 | 217976794617 | 137528045312 | false | negative | 0.0462855524 |
| 0 | 228416655208 | 144114863982 | false | negative | 0.5417429955 |
| 1 | 238856515799 | 150701682652 | false | negative | 0.9938898625 |
| 2 | 249296376390 | 157288501322 | **true** | **positive** | 1.4081673443 |

Exact numerator of (C-1) for (k=2):
[
2319718677337912820805320092427217931089950378993703688320188197038899607372311>0.
]
Its exact positive denominator was
[
5683253963051740495639444375344072155887841525154836504441930594084864978529600.
]

For the three nonfiring rows, the exact (C-1) numerators were respectively
[
-3369311341192556425753976528757226469988648270602014165788089314740207968663161,
]
[
-7664109455382875038820398387658507583387158503361042244760161631093569125963399,
]
[
-122743951312798501485685660259071955407783914327077593872988924671174208744919.
]

Disposition: only the (k=2) row is excluded by this sufficient direct-envelope certificate. The (k=1) row is a genuine near miss and is retained; no extrapolation from its decimal proximity is made.

## Follow-up preregistration — mechanical fractional-part gain

This is a derived check on the already computed (k=1) row only; no new rows or search.

- Analytic target: use the exact mechanical-root identity
  [
  \rho_0=3^{u-1}\sum_{j=0}^{u-1}r^j2^{-\{jn/u\}},
  \qquad r=2^{n/u}/3,
  ]
  and prove its weighted loss factor is (<73/75) relative to CB-R3 on the (J=2,k=1) row.
- The only exact-arithmetic predicate to check is whether the already defined CB certificate quantity
  [
  C_1=3\cdot2^{71}L_2\left(\frac nu-\Lambda_+\right)
  ]
  satisfies (C_1>73/75).
- Arithmetic/environment: the same Python 3 `Fraction` construction and the same 40-term enclosures already used above; one rational comparison, no float decision.
- If true, the analytic factor (<73/75) implies (M(n,u)<2^{71}) for the (k=1) row. If false, no exclusion is claimed.

### Follow-up outcome

The preregistered comparison is **true**:
[
C_1>73/75.
]
The exact numerator of (C_1-73/75) is
[
412951365979909547013949306433940692608426541119046498110122914857875175125673>0,
]
with positive denominator
[
20088574398476551818736311250987974300607892079229653449366693982339351895147200.
]
The decimal value (C_1\approx0.9938898625) is orientation only; the decision is the exact positive numerator above.
