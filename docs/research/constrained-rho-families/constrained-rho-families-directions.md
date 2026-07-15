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
\mathcal D_{\mathrm{AB}}(g)
=M_{u,z}-F_{r_{\mathrm{AB}}}(g),
```

and determine whether those values can meet

```math
\mathcal D_{\mathrm{AB}}(g)
\equiv
M_{u,z}-D
\pmod{2D}.
```

One canonical root per necklace is sufficient for this arithmetic question.
The target is therefore constrained canonical word families and their
$\rho$-loss spectra, not ascent of $R(g)$ across the full row.

## 2. Priority A — Legal Canonical Bridge Language

Write the exact necessary and sufficient constraints on

```math
L_t=\left\lfloor\frac{tz}{u}\right\rfloor-P_r(t).
```

At minimum this includes endpoint closure, nonnegativity, the step alphabet
induced by $g_t$, canonical maximum-root inequalities, tie-breaking, and
primitivity.  Determine which bridge descriptions are bijective with rooted
gap words and which forget cyclic information.

The first computational artifact should enumerate small rows in both word and
bridge coordinates and verify exact reconstruction.  It must distinguish all
formal nonnegative bridges from legally attainable canonical bridges.

## 3. Priority B — Attainable Floor-Loss Spectrum

Compute exact values of

```math
\mathcal D_{\mathrm{AB}}(L)
=\sum_tc_t(1-2^{-L_t})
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

The first exact panel through $n=18$ makes the immediate theorem target more
specific: in every audited IA AB-strip row, the minimum positive primitive
canonical loss is a single unit spike.  Prove or falsify this rank-one
singleton statement in general, including the canonical maximum-plateau
tie-break, before broadening the template algebra.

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
- Positive floor loss alone is not exclusion.
- Formal bridge convexity is not convexity of the legal bridge set.
- Use one canonical root for arithmetic, but retain cyclic data when studying
  primitivity, root competition, or structural RLL interfaces.
- Separate legal gap words from abstract height arrays and formal bridges.
- Keep proved identities, finite computations, and conjectural family
  reductions visibly labeled.

## 9. Immediate Order Of Work

1. Build and test the exact canonical bridge constructor and inverse on small
   rows.
2. Produce the first exact legal loss-spectrum census with residues modulo
   $2D$.
3. Identify and parameterize the lowest-loss primitive family templates.
4. Derive familywise exact loss and congruence recurrences.
5. Import only the surviving residue-near families into the heavier RLL/IA
   structural machinery.
