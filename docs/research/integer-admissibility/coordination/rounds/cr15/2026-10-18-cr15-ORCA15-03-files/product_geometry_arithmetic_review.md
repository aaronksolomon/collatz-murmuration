# Independent semantic review — arithmetic product/moment precision §§1–8

Reviewer: internal support `product_geometry`, supporting ORCA15; not an author of the reviewed higher-order slope, mutable-fiber, block or root-precision arguments.
Date: 2026-10-18 (America/Los_Angeles).
Disposition: **ACCEPT within the stated domains and the precision clarification below.** No mathematical correction to the displayed statements S1–S26 is required.

## Exact reviewed object

File: `/workspace/scratch/ab29802e6911/support03/arithmetic_routes_slope_precision.md`.
Full revision: 23,511 UTF-8 bytes; SHA-256 `0d3a6a656c506cb09ce55dddf219870c237c40d6f0f5908dc289c0dfb9762462`.
Reviewed prefix: bytes `[0,19861)`, ending immediately before `## 9. A uniformly bounded free slope order after freezing a small set`.
Reviewed-prefix SHA-256: `a7f27b4f249e123dbe497cec32028de717174a62a4b27111b1d59b07fb04def6`.

This receipt covers §§1–8, including their orientation and comparisons. Section 9 has a separate review by `actual_continuation` and is not claimed here by implication. This reviewer independently developed an elementary first-digit specialization while working on the separate BFS1 construction. That first-digit mechanism is already ORCA PD1/BISON prior and is not the claimed new part of this review. The reviewer did not construct or co-develop S8's higher-order equivalence, S16's general-order residual classification, S22–S24's native-block formulation, or S25–S26's extra root precision.

No numerical research run, data generation, Lean/Lake check, external model or repository publication was used. Hashing, source reads and document checks were not mathematical experiments.

## 1. Derivative and polynomial normalization

The reference derivative S5 is correct. Differentiating the terminal product and subtracting the source product gives

```math
Q\left(\frac3{2^{e_j}q_{j+1}}-\frac1{q_j}\right)
=-\frac{Q}{2^{e_j}q_jq_{j+1}}
=-Qa_j\sigma_j.
```

All displayed denominators are three-units. The product defect is a polynomial with coefficients in $\mathbb Z_3$, so displacement in $3^K\mathbb Z_3$ makes every term of degree at least two divisible by $3^{2K}$. Exact native integer admission makes the product defect itself an ordinary integer; it does not follow merely from a rational reference perturbation. The source separates those domains correctly.

## 2. Exact higher-order slope equivalence

The identity S9 follows directly from $2^{e_j}q_{j+1}=3q_j+1$:

```math
-\sigma_j^{-1}
=(2^{e_j}-3)q_jq_{j+1}
=q_j\bigl(1-3(q_{j+1}-q_j)\bigr).
```

The induction from common slopes to common states is valid: common right-hand side $c$ first gives $q_j\equiv c\pmod3$; common states modulo $3^t$ kill the difference term modulo $3^{t+1}$. The converse is immediate. The equivalence between common states and common exponent powers uses a cyclic recurrence with coefficient $s^u-3^u$, which is a three-unit. It does not divide by a possibly singular determinant modulo three.

It follows that the minima of the pairwise difference orders agree for a nonconstant word. The formula $h=1+\nu_3(g/2)$ in the same-parity branch is correct. The elementary proof of $\nu_3(4^a-1)=1+\nu_3(a)$ handles the higher three-power factors and does not assume that all exponent differences have their minimal ordinary size. Mixed parity gives order zero. The constant-word exception is correctly excluded from that finite-order statement.

S12–S13 correctly locate an attaining pair using predecessor powers. Once all states agree modulo $3^h$, the factor of three in the recurrence raises the required approximation by one digit; the common factor $sc_0$ is a unit. For $h=0$, the mod-three predecessor formula supplies the stated special case.

## 3. Automatic precision and its sharpness interpretation

Subtracting one common slope times the exact moment gives S14. The linear remainder has order at least $K+h$, while the quadratic remainder has order at least $2K$. The divisibility claim remains valid at $K=h$, as the note says; strict $K>h$ is required for the later simple normalized derivative.

**Precision clarification for the orientation.** “Exactly” describes the exact global slope order and the first potentially varying digit on a nonempty unrestricted native moment fiber. The displayed divisibility theorem S14 itself is a lower bound on every point's precision. Some points have more digits, a physical subfiber may be empty, and a word with no ordinary moment base point gives no attained sharpness statement. Given a native moment base point, the full-set instance of §4 supplies the unrestricted arithmetic next-digit sharpness. Its physical sharpness still requires the paid parameter interval. The detailed theorem statements already retain these conditions; compact uptake should preserve them.

## 4. Entire mutable fiber, quadratic coefficients and ordinary-root boundary

The proof of S16 subtracts two Taylor expansions around the same original reference. The difference is supported in the same mutable set, and exact moment cancels a common slope modulo $3^{r_I}$. Both quadratic remainders have order $2K>K+r_I$. Thus the residual is constant over the entire declared fixed-outside moment lattice, not only on the displayed pair line. A nonzero residual rejects all physical subfibers of that exact frozen-data fiber. It supplies no rejection after changing the outside values.

The two-coordinate move S17 preserves moment exactly, because its native increments change the two moment contributions by opposite $2\cdot3^K b_ib_jt$. Direct expansion gives S18 with the stated sign. Its bracket is a unit modulo three: its first term contains only three-units and its second is divisible by nine. Therefore $\nu_3(A_2)=2K$ exactly. The first coefficient has the displayed unit normalization in S19, because the derivative error contributes only at order $2K$.

On the passing residual branch, $G=P/3^{K+r}$ is an ordinary integer quadratic whose linear coefficient is a unit modulo three and whose quadratic coefficient is divisible by three. Its reduction is globally affine and nonconstant, so the unique compatible ternary classes follow by the elementary lift induction. The source does not infer positivity, original caps, preserved selected joins, or ordinary integer equality from these classes.

The discriminant calculation S21 is also correct: the order of $A_1^2$ is $2(K+r)$, while that of $4A_2A_0$ is at least $3K+r$, strictly higher since $K>r$. The normalized residue is a nonzero square modulo three. Hence the discriminant is a square in $\mathbb Q_3$. The second root has order $r-K<0$ by the root sum, including the case where the first root is zero. This second parameter fails the declared integral PIN-$K$ parameter lattice. The assertion is not a prohibition on state integrality at a lower precision.

The ordinary discriminant-square, coefficient-divisibility and physical-interval requirements remain genuine additional gates. Their identification is compatible with AOP-R56, not an independent product invariant or an integer Hasse-principle claim.

## 5. Genuine native blocks

For an actual nonempty ordered native block, $B_i$ is a three-unit, and $b_i=A_i-P_i$ is also a three-unit. Differentiating its block terminal/start product gives exactly $-Qa_i\sigma_i$ with S22's $B_i$ numerator. The pair directions S23 preserve the original full native block class and exact moment. The quadratic coefficient S24 has exact order $2K$ because $P_iP_jX_{ij}$ is a unit and $A_iA_jY_{ij}$ is divisible by three.

Thus the mutable-fiber and normalized quadratic arguments transfer to the stated block slopes, retaining genuine internal itineraries. The source correctly does not transfer the singleton exponent-power equivalence S8 to arbitrary blocks. Coincident block slopes, especially repeated complete blocks, remain a singular class outside this unit-direction statement. Physical propagation of the changed interiors is still a separate obligation.

## 6. Frozen-root extra precision

S26 follows by isolating the root term in the same Taylor/moment subtraction. All nonroot linear terms and the quadratic remainder vanish modulo $3^{K+r}$. The root coefficient has exact order $s$, so its displacement must have order at least $K+r-s$. This is valid with every nonroot coordinate still variable and does not require fixed nonroot values.

The one-parity root example retains $K\ge2$, and the source correctly distinguishes a root that fails the extra PIN from a root already in the deeper class. No statement says every numerically allowed root fails it. Root-cap elimination still requires a comparison with the deeper residue progression on the same original root interval.

## 7. Prior, source scope and conclusions retained

The comparison to ORCA PD1 is accurate: its parity derivative and automatic all-odd first digit are absorbed. BISON15/08 supplies the selected-family quadratic Hensel mechanism; the note does not claim first finite product lifting. I also read the actual latest BOBCAT15/06 PM5 statement from the local snapshot and verified its Git blob `48fc3465f3dafd7757eb4aeae8de635f8f603ec2`. It explicitly combines coherent mod-seven labels, growing centerwise past histories, arbitrary selected true clusters under its guards, exact moment, product congruence, and phase-zero past occurrences below $M$ on its BISON source family. That peer extension remains independently unreviewed in its own statement; describing its claimed conjunction here is not independent acceptance of its proof.

IAHS-R6's adopted M10/M11 statement already pays distinctness, long true blocks, compensation and finite product precision on its selected binary family. The arithmetic note claims no dominance of those physical witnesses. AOP-R53/R55/R56/R60/R61 remain the absorbing resource and fixed-completion baselines.

**Accepted conclusion:** the higher-order slope invariant, full fixed-outside residual obstruction, unit quadratic on the passing branch, native-block version and conditional extra root PIN are correct as stated. Their genuinely new content is the stated nonseparable dependence of moment and product precision. They do not establish an ordinary exact-product point, physical lift admission without a bound, an unavoidable residual class, or exclusion of the union over varying words and outside histories.
