# $\rho$ Local-Ladder — Current Directions

Date: 2026-07-14  
Status: parked supporting program after branch to constrained word–$\rho$
families; the full RLL theorem is not a current IA prerequisite

This document is the forward-looking synthesis for the $\rho$ local-ladder
(RLL) program.  Exact claims belong in
[`rho-local-ladder-results-v3.md`](./rho-local-ladder-results-v3.md), and new
derivations and experiments belong in
[`rho-ll-work.md`](./rho-ll-work.md).

Program decision, 2026-07-14: the generalized RLL exploration has served its
current purpose.  Its exact recurrences, plateau/return reductions, monodromy
kernel, and convexity diagnostics remain available as structural
infrastructure, but closure of the full local-ladder conjecture is not needed
for the active arithmetic program.  New primary work has moved to
[`../integer-admissibility/constrained-rho-families/`](../integer-admissibility/direct-exclusion/constrained-rho-families/navigation/README.md), which studies
one canonical AB-rooted representative per necklace, legal floor-defect
bridges, and attainable $\rho$-loss residues.

## 1. Scope And Placement Inside Integer Admissibility

RLL studies the fixed-row function

```math
\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma)
```

on cyclic gap words

```math
\boldsymbol\gamma\in\mathbb Z_{\ge0}^u,
\qquad
\sum_i \gamma_i=z,
\qquad
D=2^{u+z}-3^u>0.
```

Its main conjecture says that every primitive, mixed, nonbalanced word has an
oriented one-unit transfer that strictly increases $\rho_{\min}([\boldsymbol\gamma])$.  This is a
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
[`../integer-admissibility/integer-admissibility-directions.md`](../integer-admissibility/directions/integer-admissibility-directions.md).

## 2. Current Proved Backbone

The present theorem-facing chain is:

1. The rooted translation numerators $F_i(\boldsymbol\gamma)=\rho_i(w)$ obey an exact cyclic
   affine recurrence.
2. An oriented unit transfer improves $\rho_{\min}([\boldsymbol\gamma])$ exactly when
   $\widetilde F_q>2\min_i\widetilde F_i$.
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
   \frac{\widetilde F_q-2\widetilde F_r}{B}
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
\widetilde F_q-2\widetilde F_r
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
must keep $\lambda>1$, integrality of $\boldsymbol\gamma$, primitivity, and full plateau
realizability explicit.  Rational abstract states with no legal integer shift
remain useful geometric controls but are not theorem counterexamples.

## 8. Discrete Exchange Convexity — Numerical Forms Closed

RLL has the form of a single-improvement theorem on a fixed-sum integer
simplex.  The exact panel through $u+z\le12$ tested standard exchange
inequalities for

```math
\rho_{\min}([\boldsymbol\gamma]),
\qquad
\log \rho_{\min}([\boldsymbol\gamma]),
\qquad
\min_i\widetilde F_i(\boldsymbol\gamma),
```

under unrestricted and cyclic-adjacent unit exchanges.  All numerical forms
are falsified:

| Axiom | Exact comparisons | Failures |
|---|---:|---:|
| additive M-concavity | $1{,}470{,}043$ | $291{,}537$ |
| M-concavity of $\log R$ | $1{,}470{,}043$ | $318{,}402$ |
| adjacent additive inequality | $606{,}207$ | $212{,}528$ |
| adjacent product inequality | $606{,}207$ | $232{,}370$ |

The first failure occurs in row $(2,4)$.  More importantly for RLL, every
axiom already fails with both words primitive and mixed zero-return in row
$(5,5)$.  Thus ordinary numerical M-concavity, log-M-concavity, and their
adjacent restrictions do not explain RLL.

The global order-only variants also fail.  On the same exact panel, strong
ordinal exchange had $3{,}390$ failures in $1{,}470{,}043$ obligations, weak
ordinal exchange had $75$ failures in $370{,}156$ pairs, and the forced-
predecessor variant had $19{,}037$ failures in $606{,}207$ counterflows.

The failure stratification nevertheless left one specific structural
direction.  Strong and weak ordinal exchange had zero failures when both
inputs were primitive mixed zero-return; the forced-predecessor form had
$150$ failures even there.  A large-$n$ sample then closed the conditional
strong form: $656$ of $5{,}092$ exact sampled-donor obligations failed across
rows of total length $52$ through $812$.  Conditional weak ordinal exchange
survived all $1{,}280$ sampled pairs and is now the only broad pairwise
concavity candidate left.  Because the primitive-mixed subset is not exchange
closed, this pattern should not be called a theorem of standard ordinal
concavity without an appropriate domain formulation.  See
[Fujishige, Kojima, and Yokote, *A Note on Ordinally Concave
Functions*](https://arxiv.org/abs/2406.19697).

Independently, the selector-level signal remains intact: among every
nonbalanced word in all $32$ audited rows, there were zero failures of either
existence of an improving oriented predecessor move or improvement of the
plateau-selected move.  The large near-critical noncoprime panel likewise
found zero plateau-selected failures on all $320$ sampled words.

The adversarial weak-exchange round is now complete.  It combined near-$R$
ranks, both $R$-tails, opposite tails, relative cyclic alignments, random
controls, and neighborhoods of strong-failure witnesses.  All $10{,}846$
pairs had a successful reciprocal exchange.  Exhaustive audits of the hardest
pair in each row and its two neighboring alignments also survived.  The
thinnest success set occurred at $(u,z)=(256,150)$: $198$ of $9{,}702$
eligible exchanges succeeded, an exact density of $1/49$.

This is the stopping point for the computation-first convexity round.  The
surviving conditional weak pattern and the zero-failure plateau-selected
pattern are recorded as empirical outputs without assigning either a proof
role.

Artifacts:
[`working_data summary`](../../../working_data/local_ladder/rll_exchange_convexity_max12_20260714.md)
and
[`event CSV`](../../../working_data/local_ladder/rll_exchange_convexity_max12_20260714.csv).
The ordinal extension is recorded in
[`ordinal summary`](../../../working_data/local_ladder/rll_ordinal_exchange_max12_20260714.md).
The large-row conditional panel is recorded in
[`large-$n$ summary`](../../../working_data/local_ladder/rll_ordinal_large_n_20260714.md).
The adversarial round and hard-pair density audit are recorded in
[`adversarial summary`](../../../working_data/local_ladder/rll_ordinal_adversarial_20260714.md)
and
[`hard-neighbor summary`](../../../working_data/local_ladder/rll_ordinal_hard_neighbors_20260714.md).

## 9. Empirical Separation

Keep two explicitly labeled universes.

### Geometry universe

Rational abstract profiles are allowed.  Use them to discover identities,
falsify overly broad inequalities, and search for dual certificates.

### Legal-word universe

Require from the start

```math
\boldsymbol\gamma\in\mathbb Z_{\ge0}^u,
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

No general RLL proof computation is currently scheduled.  Resume a listed
RLL obligation only when the constrained-family program produces a residual
family that specifically requires local-ladder comparison or rigidity.  The
active order of work is maintained in
[`../integer-admissibility/constrained-rho-families/constrained-rho-families-directions.md`](../integer-admissibility/direct-exclusion/constrained-rho-families/directions/constrained-rho-families-directions.md).

## 13. Governing Documents

- [`rho-local-ladder-results-v3.md`](./rho-local-ladder-results-v3.md) — exact
  results, empirical claims, falsified routes, and open obligations.
- [`rho-ll-work.md`](./rho-ll-work.md) — active append-only RLL work ledger.
- [`../rho-cascade/rho-monodromy-work.md`](../rho-cascade/rho-monodromy-work.md)
  — completed monodromy-phase
  ledger through the selector/Green audit.
- [`../rho-cascade/rho-collatz-connection-directions.md`](../rho-cascade/rho-collatz-connection-directions.md)
  — specialized bridge note; subordinate to the canonical IA synthesis.
- [`../integer-admissibility/integer-admissibility-directions.md`](../integer-admissibility/directions/integer-admissibility-directions.md)
  — canonical placement of RLL inside the larger admissibility program.
