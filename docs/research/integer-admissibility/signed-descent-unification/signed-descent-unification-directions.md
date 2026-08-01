# Signed Descent Unification Directions

Date: 2026-07-31

Status: current direction for this contained workspace; not yet a
repository-wide IA strategy reconciliation

## 1. Accepted Architecture

The shared closure object is the descent boundary of the lifted-height
character. On coprime signed rows, SDU-R3 proves that its evaluations appear
as unit multiples in every one of the following forms:

```math
\mathscr H_i,
\qquad
\mathcal P_L(\gamma),
\qquad
\operatorname{Char}_{a,0}(\mathbf v(L)),
\qquad
Q_L^{\mathrm K}(\gamma).
```

Changing among these coordinates cannot create a second modulus. Each form
retains different structure:

- descent compression retains only the positive-gap boundary and its odd
  quotient potential;
- `\mathcal P_L` retains the complete lifted-height graph;
- the Knight boundary retains the dyadic profile boundary;
- CTF retains every proper cap truncation, coarea slack, and positive-cone
  first-return geometry.

The negative atoms $-1,-5,-17$ are calibration cases. In particular, the
$-17$ bridge is a cap-primitive rank-two descent atom, so a sign-uniform
theorem must classify low-rank atoms rather than assert unconditional cap
descent or nonvanishing.

## 2. Lead Conjectural Target

**Signed atomic classification.** Let a primitive positive-height legal
profile on a coprime signed row have vanishing full lifted-height character,
no vanishing proper dyadic cap, and a positive odd periodic quotient circuit.
Prove that its positive-gap rank is at most two.

This target is conjectural. If proved, the existing low-descent
classification would leave no residual positive atom and only the known
negative $-17$ positive-height atom.

## 3. Work Order

1. Treat positive-gap rank three as the first unresolved sparse case.
2. Use `\operatorname{Poly}_{\mathrm{desc}}(L;X)` from SDU-R7 for
   prime-power common-norm analysis, keeping the same distinguished Knight
   root in both norm projections.
3. Couple any arithmetic decomposition back to the cap filtration; an
   unlabelled vanishing subset is not yet a legal component deletion.
4. Use CTF-R18--CTF-R19 as a positive complexity amplifier from coarea slack
   to descent rank and sparse ascent tokens.
5. Transport the exact Laurent factorization, rather than the scalar Knight
   generator, into the noncoprime sheet ring.

## 4. Closed Or Demoted Routes

- Brox, Knight, bridge-character, and complement congruences are not
  independent moduli.
- A sign-neutral extension of CTF-C1 is false by NDC-R6b.
- Cap class alone cannot distinguish the positive and negative cone lifts;
  SDU-R1 shows that the missing datum is the integral Green-cone
  representative.
- Further unconditioned necklace census work is not authorized by this
  direction. A new probe requires a stated lift, resultant, or legal
  decomposition falsification target.
