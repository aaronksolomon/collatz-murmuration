# Constrained Word–$\rho$ Families — Current Directions

Date: 2026-07-14  
Status: canonical current directions

This program begins where the generalized $\rho$ local-ladder exploration
branches.  RLL supplied exact rooted recurrences, plateau geometry,
zero-return language, monodromy normal forms, and falsification of overly
broad convexity principles.  The full local-ladder conjecture is not required
for the present arithmetic target.

The governing results and notation are in
[`constrained-rho-families-results.md`](./constrained-rho-families-results.md);
new work belongs in
[`constrained-rho-families-work.md`](./constrained-rho-families-work.md).

## 1. Primary Objective

Classify canonically AB-rooted legal gap words by the attainable values of

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(g)
=M_{u,z}-F_{r_{\mathrm{AB}}}(g),
```

and determine whether those values can meet

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(g)
\equiv
M_{u,z}-D
\pmod{2D}.
```

One canonical root per necklace is sufficient for this arithmetic question.
The target is therefore constrained canonical word families and their
$\rho$-loss spectra, not ascent of $R(g)$ across the full row.

## 2. Proved Foundation — Legal Maximum-Rooted Bridge Language

The exact rooted inverse is now proved:

```math
g_t=a_t+L_t-L_{t+1},
\qquad
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor.
```

Legal maximum-rooted bridges are exactly the arrays satisfying

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t.
```

Primitivity remains a refinement for general bridge families, although R12
closes it for every singleton.  The chosen canonical maximum-plateau tie-break
also remains a refinement.  Neither is required for the lossless one-root
divisibility criterion.

## 3. Priority B — Attainable Rooted-Loss Bands

For a stated structural or certificate question, compute exact values of

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\sum_t\omega_t(1-2^{-L_t})
```

for legal canonical bridges, retaining:

- exact loss and residue modulo $2D$;
- support phases, weighted support, area, maximum height, and excursions;
- first and last AB contact;
- primitive/imprimitive status and canonical-root tie type;
- distance to the required residue class.

The canonical loss is injective on canonical rooted words (Results R5), so
equal-loss collisions do not provide compression.  The aim is not an
undifferentiated word census: group residue behavior and exact loss formulas
by bridge family, local factor language, return skeleton, and sparse defect
template.

`mechanical_interval_weight_sum` now evaluates every R11 interval syndrome
from a compressed Christoffel increment program, either exactly or modulo a
requested modulus.  Future interval computation should use this primitive and
must still be tied to a stated family-exhaustion or obstruction question.

## 4. Priority C — Low-Loss Constrained Families

The exact marginal law makes broad new support expensive and concentrated
defect comparatively cheap.  Classify low-loss words by increasingly precise
constraints:

1. defect support size and weighted duration;
2. excursion count and height;
3. sparse interval templates;
4. AB/Sturmian local factor type;
5. repeated lattice contacts and return skeleton;
6. primitive cyclic closure.

The desired output is a finite or recursively generated family language for
the residue-near spectrum, with exact loss formulas for each family.

The unrestricted rooted minimum is now proved to be a single unit spike:

```math
\min_{L\ne0}\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\min_{a_{p-1}=1}\frac{\omega_p}{2}.
```

R12 proves that every legal singleton bridge is primitive.  R13 proves that
all of its maximum-walk rerootings remain singleton bridges and identifies the
unique root selected by the canonical minimum-$F$ rule.  The $n\le18$ panel
proves more only in its finite domain: the minimum positive canonically rooted
loss among primitive words is a singleton.  That stronger canonical rank-one
optimality remains open; primitivity and singleton rerooting do not.

## 5. Priority D — Arithmetic Nonattainment Mechanisms

For each constrained family, test structural mechanisms capable of excluding
the required residue:

- exact congruences of the weighted defect sum;
- valuations and gcd structure of loss increments;
- interval or semigroup gaps in attainable losses;
- recursion under Christoffel/Sturmian or return-skeleton decomposition;
- separation between the smallest family losses and the first congruent
  target value;
- primitive-root descent when a bridge family repeats.

Smith normal form shows that there is only one lattice obstruction; it does
not show that the required residue is unattainable.  The work here must
describe the image of legal constrained words under that obstruction map.

## 6. Secondary Structural Coordinates

Root competition

```math
F_{r_{\mathrm{AB}}}(g)-R(g)
```

and the paired ceiling bridge $U$ remain useful for classifying difficult
families and connecting back to RLL.  They are secondary for the arithmetic
criterion because divisibility at the canonical root already propagates to
every rotation.

Canonical-root exchange tests from the convexity round may be used to discover
family recursions or chamber boundaries.  They should not displace the direct
bridge-spectrum computation unless they produce an exact constraint on legal
loss values.

## 7. Interface With IA

The program supplies IA with a lossless canonical representation:

```math
\text{potential integer-cycle necklace}
\longrightarrow
\text{canonical AB-rooted bridge }L
\longrightarrow
\text{constrained loss family}
\longrightarrow
\text{residue nonattainment or residual class}.
```

RLL results may rigidify a residual family after this import.  No ladder path
is required to preserve integer admissibility, and no full RLL theorem is
assumed.

## 8. Guardrails

- Cite Lagarias for the rational-cycle and classical integer-cycle framework;
  do not present one-root divisibility as a new theorem.
- Cite the repository Smith normal form theorem as a rederivation of the
  complete lattice obstruction, not as the historical source of the cycle
  criterion.
- Positive canonical rooted AB loss alone is not exclusion.
- Formal bridge convexity is not convexity of the legal bridge set.
- Use one canonical root for arithmetic, but retain cyclic data when studying
  primitivity, root competition, or structural RLL interfaces.
- Separate legal gap words from abstract height arrays and formal bridges.
- Keep proved identities, finite computations, and conjectural family
  reductions visibly labeled.

## 9. Immediate Order Of Work

1. Complete propagation of the canonical AB-isolation symbols through current
   theorem-facing documents; retain historical notation in ledgers and the
   immutable synthesis snapshot.
2. Determine whether canonical rank-one optimality is needed for the
   obstruction theorem; pursue it only if the family-exhaustion argument uses
   that stronger claim.
3. Formulate a uniform obstruction onset $N_0$ and quantify the
   basin interface $X_{\mathrm{IA}}$ required by that obstruction, using the
   imported ceiling $X_{\mathrm{known}}$ only as available support.
4. Attack singleton, one-interval, and two-token residue nonattainment only in
   bands where the support theorem makes those families exhaustive.
5. Specify a finite base-case certificate below $N_0$ only after the
   obstruction statement and checker are fixed.
6. Search for structural amplification of the unrestricted wall toward the
   complete surviving Archimedean width; do not privilege the present IA
   architecture if a stronger global route emerges.
