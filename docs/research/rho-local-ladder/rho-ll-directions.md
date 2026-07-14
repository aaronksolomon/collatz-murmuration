# $\rho$ Local-Ladder — Current Directions

Date: 2026-07-14  
Status: canonical current RLL directions; research program, not a proof claim

This document is the forward-looking synthesis for the $\rho$ local-ladder
(RLL) program.  Exact claims belong in
[`rho-local-ladder-results-v3.md`](./rho-local-ladder-results-v3.md), and new
derivations and experiments belong in
[`rho-ll-work.md`](./rho-ll-work.md).

## 1. Scope And Placement Inside Integer Admissibility

RLL studies the fixed-row function

```math
R(g)=\rho_{\min}(g)=\min_iF_i(g)
```

on cyclic gap words

```math
g\in\mathbb Z_{\ge0}^u,
\qquad
\sum_i g_i=z,
\qquad
D=2^{u+z}-3^u>0.
```

Its main conjecture says that every primitive, mixed, nonbalanced word has an
oriented one-unit transfer that strictly increases $R(g)$.  This is a
structural statement about possible word geometry in one row.

Within the Integer Admissibility (IA) program, RLL is a classification and
comparison layer:

```math
\text{potentially admissible word}
\longrightarrow
\text{AB-relative floor / near-equality analysis}
\longrightarrow
\text{extremal, return, and gluing structure}
\longrightarrow
\text{RLL comparison or rigidity module}.
```

RLL is not intended to turn one admissible word into another admissible word
at every ladder step.  The ladder move is a comparison operation on the full
fixed-row word space.  In particular, the fact that the move need not preserve
$D\mid\rho$ does not create a missing hypothesis in the RLL theorem.  Integer
divisibility, parity-cylinder supply, and closure remain separate IA filters
on the original candidate word.

The canonical larger placement is described in
[`../integer-admissibility/integer-admissibility-directions.md`](../integer-admissibility/integer-admissibility-directions.md).

## 2. Current Proved Backbone

The present theorem-facing chain is:

1. The rooted translation numerators $F_i(g)=\rho_i(w)$ obey an exact cyclic
   affine recurrence.
2. An oriented unit transfer improves $R(g)$ exactly when
   $A_q>2\min_iA_i$.
3. Plateau optimization reduces the hard mixed case to simultaneous extremal
   pairs and supplies a family of shifted-return barycentric inequalities.
4. Zero-free and coprime cases close; repeated necklaces descend to primitive
   roots.
5. Terminal-full geometry has orbitwise defect conservation, return-rank
   rigidity, stabilizer descent, a closed $N=2$ branch, and a closed known
   $N=4$ family.
6. The column-floor gauge gives constant-slope affine monodromy and a cyclic
   Green representation.
7. Every aligned $\tau$-block uses one common positive height kernel:

   ```math
   C_j=\sum_{t=0}^{\tau-1}\kappa_t2^{-h_{j,t}}.
   ```

8. Terminal-full slack has the exact height-repayment form

   ```math
   \frac{A_q-2A_r}{B}
   =
   \sum_{\Delta_t=2}\theta^t2^{h_t-1}
   -
   \sum_{\substack{\Delta_t=0\\0<t<u}}\theta^t.
   ```

9. If each $\tau$-orbit has $p$ active phases, then

   ```math
   H=\frac{2p}{N},
   \qquad
   \Gamma>0
   \Longleftrightarrow
   2p+d\log_2\lambda>N.
   ```

These are reductions, not a proof of general RLL.  The main unresolved
implication is still weighted repayment for the plateau-selected pair.

## 3. Current Crux: Selector-Forced Distributed Repayment

The monodromy system is an exact diagnostic normal form:

```math
Y_{j+1}=aY_j+C_j,
\qquad
C_j=\sum_t\kappa_t2^{-h_{j,t}},
\qquad
0<a<1.
```

When $\Gamma_j>0$, the strong repayment target is equivalent to

```math
\mathcal R_j>\Theta(a,H,N).
```

The immediate predecessor inequality $C_{j-1}>C_j$ is false in the full
abstract geometry and even misses on some optimized $\Gamma>0$ edges.  The
distributed Green inequality survived all $150$ audited optimized abstract
edges with $\Gamma>0$.  This makes predecessor dominance a useful sufficient
lemma, not the organizing theorem.

The proof should use the information that actually selects the edge.  For
every simultaneous return shift $s$, plateau optimization gives the proved
barycentric slack

```math
\sigma_s
=
\frac{\lambda^{s/u}-1}{\lambda-1}T_Z-F_Z(s)
\ge0.
```

The primary theorem search is therefore a nonnegative certificate such as

```math
A_q-2A_r
=
\sum_{s\in Z\setminus\{0\}}c_s\sigma_s+\mathcal P,
\qquad
c_s\ge0,
\qquad
\mathcal P\ge0,
```

or the corresponding identity for $\mathcal R_j-\Theta$.  Such a certificate
would explain why the selected edge repays even when no single neighboring
block dominates.

## 4. Priority A — Exact Selector-Duality Certificates

For exact small legal terminal-full profiles:

1. Express the target, every plateau-selector gap, and the elementary
   terminal-full constraints in one basis of weighted height monomials.
2. Search over exact rational/algebraic coefficients for a Farkas-type
   nonnegative certificate.
3. Save both primal failures and dual coefficients; near-zero target margins
   are more informative than comfortable positive cases.
4. Group certificates by return spacing, orbit order, and height-array type.
5. Promote only a stable coefficient pattern to a theorem attempt.

The search must distinguish a certificate valid on all abstract height arrays
from one that uses realizability, plateau barriers, or row arithmetic.  A
failure in the broader abstract cone is useful if the legal cone still closes.

## 5. Priority B — Separable Positive-Kernel Form

Writing

```math
U_{j,t}=2^{-h_{j,t}},
\qquad
K_s=a^{N-1-s},
```

the cyclic solution is

```math
Y_j
=
\frac{1}{1-a^N}
\sum_{s=0}^{N-1}\sum_{t=0}^{\tau-1}
K_s\kappa_tU_{j+s,t}.
```

The response kernel is the separable positive kernel $K\otimes\kappa$.  This
is the right common language for:

- selector inequalities;
- distributed Green repayment;
- rearrangement or cyclic-order comparisons;
- exact dual certificates;
- classification of extremal height arrays.

The next symbolic reduction should express both the selector gaps and the
Green margin on this same $N\times\tau$ array.  Total positivity,
variation-diminishing behavior, or rearrangement language is worth testing
only after the legal array constraints are written explicitly.

## 6. Priority C — Canonical Low-Slack Profiles

The nonterminal-full and terminal-full debts should not automatically be
treated as unrelated case trees.  For fixed return skeleton and compatible
lower/upper walks, minimize the exact slack

```math
\sum_tW_t(2^{\Delta_t}-2)
```

over feasible integral defect profiles.

The target is a proved reduction to a canonical low-defect class, possibly
terminal-full or terminal-full plus a finite collection of $\Delta=1$ faces.
Questions to test are:

- whether a $\Delta\ge3$ site can be lowered without violating feasibility;
- how neutral $\Delta=1$ sites are paired with forced excess;
- whether plateau selection confines minimizers to a low-dimensional face;
- whether the exact minimizers, rather than all positive samples, stabilize
  into finitely many templates.

Terminal-full is therefore a candidate extremal model, not an assumed
universal reduction.

## 7. Priority D — Exact $\Gamma$ Classification

Replace the old sufficient target $H\ge1$ by the exact discrete condition

```math
2p+d\log_2\lambda>N.
```

Classify legal optimized profiles in the complementary region.  The audit
must keep $\lambda>1$, integrality of $g$, primitivity, and full plateau
realizability explicit.  Rational abstract states with no legal integer shift
remain useful geometric controls but are not theorem counterexamples.

## 8. Short Diagnostic — Discrete Exchange Convexity

RLL has the form of a single-improvement theorem on a fixed-sum integer
simplex.  A bounded exact diagnostic should test standard exchange inequalities
for

```math
R(g),
\qquad
\log R(g),
\qquad
\min_iA_i(g),
```

under unrestricted and cyclic-adjacent unit exchanges.  The purpose is to
learn whether a known discrete-concavity framework captures the phenomenon or
to record minimal counterexamples that isolate the need for plateau selection.
This is not a replacement program unless the exact tests reveal an unusually
clean theorem.  Background: [Murota, *Discrete Convex Analysis: A Tool for
Economics and Game Theory*](https://arxiv.org/abs/2212.03598).

## 9. Empirical Separation

Keep two explicitly labeled universes.

### Geometry universe

Rational abstract profiles are allowed.  Use them to discover identities,
falsify overly broad inequalities, and search for dual certificates.

### Legal-word universe

Require from the start

```math
g\in\mathbb Z_{\ge0}^u,
\qquad
\lambda>1,
\qquad
\text{primitive},
\qquad
\text{full plateau realizability}.
```

Use this universe to search for RLL counterexamples, exact minimum margins,
and exceptional legal families.  Report the complete near-minimizing profile,
not only success counts.

Any new probe must stream progress and durable partial results, run detached
under `screen`, and maintain a cross-linked summary as required by
`AGENTS.md`.

## 10. Interface With IA

RLL can contribute to IA in three ways:

1. **Comparison geometry.**  It organizes how $\rho_{\min}$ changes across a
   fixed row and identifies balanced or near-balanced extremal structure.
2. **Rigidity vocabulary.**  Returns, contact rank, orbit fibers, stabilizers,
   and finite affine families provide descriptors for potential admissible
   words that avoid easy AB-relative loss.
3. **Closure modules for classified families.**  Once IA has imported an
   original candidate into an RLL-addressable family, proved descent or
   repayment results can discharge that structural branch.

The principal missing IA bridge is the entrance theorem: explain why a word
in the exact AB floor window must exhibit one of the structures RLL can
analyze.  RLL itself should not assume that import, nor should it be judged by
whether each comparison move preserves integer admissibility.

Residue evolution, increment spectra, and attainable-$\rho$ congruence spectra
may be useful downstream diagnostics.  They belong to the IA/arithmetic
interface and should not displace the selector-repayment proof.

## 11. Guardrails

- Do not replace exact weighted slack by support counts; support dominance is
  only sufficient and is known to fail.
- Do not make predecessor dominance the universal target.
- Do not infer legal gap words from rational abstract states.
- Do not assume terminal-full is extremal before proving the constrained
  minimization statement.
- Do not interpret a monotone RLL path as a path through admissible words.
- Keep proved identities, empirical patterns, and conjectural reductions
  visibly separated.

## 12. Immediate Order Of Work

1. Search for low-order exact selector-duality certificates.
2. Put selector gaps and Green repayment in the common separable-kernel basis.
3. Classify the legal nonpositive-$\Gamma$ region using orbit density.
4. Run exact low-slack minimization to test the canonical-profile reduction.
5. Complete the legal $N=4$ census before developing higher-order family
   algebra.
6. Run the discrete-convexity diagnostic only as a short bounded side test.
7. Feed stable RLL structural classes into the IA near-equality census.

## 13. Governing Documents

- [`rho-local-ladder-results-v3.md`](./rho-local-ladder-results-v3.md) — exact
  results, empirical claims, falsified routes, and open obligations.
- [`rho-ll-work.md`](./rho-ll-work.md) — active append-only RLL work ledger.
- [`rho-monodromy-work.md`](./rho-monodromy-work.md) — completed monodromy-phase
  ledger through the selector/Green audit.
- [`rho-collatz-connection-directions.md`](./rho-collatz-connection-directions.md)
  — specialized bridge note; subordinate to the canonical IA synthesis.
- [`../integer-admissibility/integer-admissibility-directions.md`](../integer-admissibility/integer-admissibility-directions.md)
  — canonical placement of RLL inside the larger admissibility program.
