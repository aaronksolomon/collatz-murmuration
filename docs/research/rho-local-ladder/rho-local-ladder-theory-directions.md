# $\rho$ Local-Ladder Theory Directions

Status: superseded on 2026-07-14 by
[`rho-ll-directions.md`](./rho-ll-directions.md).  Retained as a historical
direction snapshot; do not treat its support-polynomial target or queue as the
current program.

This note records theory-facing directions for the $\rho$ local-ladder proof
program.  It is not a proof ledger.  Exact statements, proofs, falsified
routes, and current theorem targets belong in `rho-local-ladder-results.md`.

The purpose here is to keep the emerging structural picture visible without
rewriting the validated proof chain.

## Current Anchors

The exact local-ladder proof chain now contains:

- rooted numerator identity $F_i(\boldsymbol\gamma)=\rho_i(b(\boldsymbol\gamma))$;
- adjacent-root recurrence and oriented-transfer slack criterion;
- reduction to plateau-optimized extremal pairs;
- exact weighted slack, zero-return block, and barycentric transport
  identities;
- primitive-root descent for repeated necklaces;
- corridor-defect and binary-$E$ coordinates;
- terminal-full cohomology, return-rank rigidity, and stabilizer descent;
- constant-baseline terminal-full two-level column reduction;
- odd-order closure on the $t=N-1$ locus;
- even $N\ge6$ reduction to a binary antipodal-step word;
- isolation of the $N=4$ terminal-full exceptional family, which has positive
  geometric and exact slack.

The central open local-ladder target remains the primitive mixed zero-return
geometric dominance inequality

```math
G(\theta)
=
\sum_{\Delta_t\ge2}\theta^t
-
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t
>0,
\qquad
\theta=\lambda^{1/u}.
```

Any proposed unifying theory must eventually control this weighted quantity,
or an equivalent exact slack expression.  Unweighted combinatorics alone has
already proved insufficient.

## Primitive Quotient Principle

The theorem-facing domain should remain primitive cyclic gap words.  If

```math
\boldsymbol\gamma=h^k,
```

then $\boldsymbol\gamma$ belongs structurally to the lower row

```math
\left(\frac uk,\frac zk\right).
```

Thus imprimitive necklaces are not genuinely new current-row configurations;
they should be discharged by primitive-root descent.  A local transfer from a
primitive word may still land on an imprimitive boundary stratum, and that
should be treated as a descent outcome rather than as a forbidden move.

A useful side direction is the classification of primitive words one transfer
away from a repetition stratum.  These are local defects of periodic gap
patterns and may be tractable boundary cases for the full local-ladder
theorem.

## Four Structural Layers

The current work points to four interacting layers.

### Local Orbit Fibers

For a plateau-optimized pair $q,r$, set

```math
\tau=r-q\pmod u.
```

The comparison geometry decomposes along $\tau$-orbits.  In corridor-defect
coordinates one has

```math
\gamma_i-\gamma_{i+\tau}=c_{i-q}+e_{i-q}.
```

In terminal-full all-active form this sharpens to

```math
\gamma_i-\gamma_{i+\tau}=2c_{i-q}.
```

Along one orbit these equations are easy to integrate.  They produce ladder
profiles, two-level interval columns, finite-state defect patterns, and
additive orbit constants.  The difficult part is not local solvability; it is
global gluing.

### Conservation

The core conservation law is

```math
\sum_{a\in\Gamma_s}\Delta_a=NH
```

for every $\tau$-orbit $\Gamma_s$.  When the defect alphabet is small, this
turns a linear average into exact occupancy restrictions.  Terminal-full
geometry, where $\Delta_a\in\{0,2\}$, is the clean model.

A possible generalization is to classify orbit occupancy vectors

```math
\nu_s(j)=\#\{a\in\Gamma_s:\Delta_a=j\}
```

subject to

```math
\sum_j j\,\nu_s(j)=NH.
```

This may be a better language for binary-$E$ and bounded-defect branches than
case-by-case corridor analysis.

### Contact Rigidity

Zero returns are contact points, not merely debt sites.  The return-equality
matrix records how these contacts constrain orbit constants.  Full residue
coverage gives rank $m-1$, leaving only common translation freedom.

For broader branches, a useful invariant may be the contact-rank defect

```math
\delta_{\mathrm{contact}}
=
(m-1)-\operatorname{rank}M_Z.
```

Zero defect means normalized rigidity.  Positive defect identifies residual
deformation directions, which may lead to periodicity, narrow-strip behavior,
or finite exceptional families.

### Ordinary-Order Gluing

The local $\tau$-orbit profiles must be interlaced in ordinary cyclic order.
The gluing data includes:

- baselines $B_s$;
- zero-transversal phases $\zeta_s$;
- signed event displacements $r_s$;
- ordinary carry terms;
- winding number;
- stabilizers of the zero-transversal.

This is the layer where many false shortcuts have failed.  A pattern adjacent
in $\tau$-orbit order is not necessarily adjacent in ordinary order.  The
current signed-displacement reduction is an example of the right correction:
it records orientation and carry before drawing ordinary-order conclusions.

## Working Rigidity Principle

The broad principle suggested by the current evidence is:

```math
\boxed{
\text{local orbit freedom}
+\text{contact conservation}
+\text{ordinary gluing}
+\text{primitivity}
\Longrightarrow
\text{descent, weighted repayment, or finite exception}.
}
```

This is more accurate than a simple periodic-or-overshoot dichotomy.  The
$N=4$ terminal-full survivor shows that a primitive aperiodic configuration
can have constant baseline and trivial zero-transversal stabilizer while still
having strong positive slack.  Therefore the final theory must allow direct
weighted repayment in exceptional compatible geometries.

## Candidate Master Objects

The current partial measurements of global incompatibility include:

- baseline range $\operatorname{range}(B)$;
- contact rank and contact-rank defect;
- zero-transversal stabilizer;
- signed event displacements $r_s$;
- winding number;
- active-support polynomial $G(\theta)$;
- exact slack $A_q-2A_r$;
- barycentric transport slacks.

A possible unifier is a weighted gluing energy

```math
\mathcal E
=
\mathcal E_{\mathrm{baseline}}
+\mathcal E_{\mathrm{phase}}
+\mathcal E_{\mathrm{contact}},
```

with the intended behavior

```math
\mathcal E=0
\Longrightarrow
\text{periodic, reducible, or finite exceptional},
```

and

```math
\mathcal E>0
\Longrightarrow
A_q-2A_r>0.
```

This energy cannot be purely combinatorial; it must remember the actual row
weight

```math
\theta=\lambda^{1/u}=\frac{2^{1+z/u}}{3}.
```

The observed failures of $G(1)$ and $G'(1)$ as substitutes for $G(\theta)$
make this non-negotiable.

## Transport View

The barycentric transport lemma suggests a measure-order formulation.  Define

```math
Z_t=W_t(2^{\Delta_t}-1),
\qquad
T_Z=\sum_t Z_t,
\qquad
F_Z(a)=\sum_{t<a}Z_t.
```

For every nontrivial zero return $a$,

```math
F_Z(a)
\le
\frac{\lambda^{a/u}-1}{\lambda-1}T_Z.
```

This is a distributional constraint on surplus mass relative to zero-return
locations.  A future route may combine all such inequalities into a global
transport or convex-order statement, then classify equality or near-equality
cases through orbit conservation and gluing rigidity.

## Finite-State View

Several branches have small alphabets:

- terminal-full: $\Delta_t\in\{0,2\}$;
- binary-$E$ endpoint systems;
- two-level orbit columns;
- even $N\ge6$ binary antipodal-step words.

This suggests a finite-state model whose states record defect height, contact
status, column type, phase/carry data, and weighted surplus/debt.  The goal
would not be to replace proof by automata, but to identify recurrent
components corresponding to imprimitive lifts, positive cycle weight, or
finite exceptional geometries.

The first useful test cases are:

1. terminal-full binary defect;
2. binary-$E$ endpoint systems;
3. the even $N\ge6$ antipodal-step branch.

## Cohomological View

The orbit equation

```math
\gamma_i-\gamma_{i+\tau}=c_i+e_i
```

is a coboundary equation for translation by $\tau$.  Its kernel consists of
orbit constants.  Return equalities and plateau constraints restrict those
kernel directions, while ordinary translation by $1$ supplies the gluing
cocycle.

This is a two-action compatibility problem:

```text
translation by tau
translation by 1
```

Stabilizers are trivial cocycle classes.  Baseline range, signed phase
holonomy, and winding are nontrivial classes.  The abstraction is useful only
if it yields quantitative control of $G(\theta)$ or exact slack.

## Near-Term Research Program

1. Maintain `rho-local-ladder-results.md` as the exact result file.  Do not
   rewrite proved lemmas into the conceptual language until the proof chain is
   stable.
2. Continue the current theorem-facing closures:
   - even $N\ge6$ binary antipodal-step branch;
   - fractional narrow-strip rigidity;
   - binary-$E$ endpoint inequality;
   - direct slack theorem for the $N=4$ exceptional family.
3. Build a structural map assigning each RLL result to one of:
   primitive quotient, local orbit fiber, conservation, contact rigidity,
   gluing cocycle, weighted repayment, or exceptional family.
4. Search for a weighted gluing energy or transport inequality that implies
   $G(\theta)>0$ outside descent and finite exceptions.
5. Use finite-state probes only where they expose exact candidate lemmas, and
   keep all probe outputs in `working_data/` according to repo rules.

## Meta-Conjecture

For a primitive nonbalanced gap necklace, a plateau-optimized mixed
zero-return comparison with nonpositive weighted slack should force reducible
gluing or a finite low-order exceptional structure.  Reducible gluing descends
to a lower primitive quotient; exceptional gluing has direct positive slack.

Equivalently,

```math
G(\theta)\le0
```

should force one of:

```text
ordinary periodicity / primitive-root descent
contact-rank degeneracy producing reducibility
narrow finite-state exceptional geometry
```

The long-term goal is a master rigidity lemma converting primitive global
gluing into descent, positive weighted repayment, or a finite exceptional
family.
