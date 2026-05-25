# Hercher Local-Minimum Affine Program

## Purpose

This note records the next Hercher-facing direction after the latest
defect/absorption probes.  The working conclusion is that repeated statistics
on $D$, $\rho$, $\gcd(D,\rho)$, AB-nearness, and coarse defect buckets are not
meeting the integer-cycle problem.  They are useful negative controls, but they
keep rephrasing the relaxed cyclic quotient picture.

The next direction should ask a different question:

```text
Can many local-minimum block transitions be simultaneously ordered, positive,
integral, and compatible with one global scale?
```

This keeps the focus on why an integer m-cycle is constrained, rather than on
why a rational parity word has or lacks denominator absorption.

## Parked Channel

The following should be considered parked as a primary route:

- searching for better absorption in $D\mid\rho$;
- stratifying by AB-nearness, floor, or defect $L-m$ in the hope of a clean
  exclusion;
- probing $\rho$ residue statistics unless they are tied to a specific
  integer-local inequality;
- treating $Q_{\text{odd}}$ or $\mathbb{Z}/D\mathbb{Z}$ structure as more than
  coordinate infrastructure and negative control.

The reason is empirical and structural.  Recent probes repeatedly show that
absorption, floor, defect, and residual quality do not align into a theorem-like
survivor class.  The relaxed rational model is too permissive, and improving
the buckets has mostly improved the negative evidence.

## Main Target

Use local minima as the variables.  For a rise/fall block
$1^{k_i}0^{\ell_i}$, write the block transition as

```math
x_{i+1}
=
\frac{3^{k_i}x_i+c_i}{2^{k_i+\ell_i}}.
```

The cycle is then an $m$-variable affine system together with integer and order
constraints:

```math
x_i\in\mathbb{Z}_{>0},\qquad
x_i\text{ is a local minimum},\qquad
x_{i+m}=x_i.
```

The next question is whether the feasible integer region for these variables
becomes too thin, too ordered, or too scale-forcing when $m$ is large.

## Promising Angles

### 1. Local-Minimum Matrix And Inequality Cone

Build the explicit $m$-variable affine system from run pairs
$(k_i,\ell_i)$.  Then study the system together with inequalities, not only
with determinant or Smith form.

Useful objects:

- the local-minimum transition matrix;
- the affine offset vector;
- positivity and local-minimum inequalities;
- divisibility constraints for each block transition;
- determinant/SNF only as bookkeeping, not as the main statistic.

The key shift is from quotient invariants to an integer feasible region.

### 2. Product System With Additive Forcing

Each block has multiplicative ratio

```math
\lambda_i=\frac{3^{k_i}}{2^{k_i+\ell_i}}.
```

The local-minimum recurrence has the shape

```math
x_{i+1}=\lambda_i x_i+\epsilon_i.
```

A cycle needs the product of the $\lambda_i$ to close globally, but the additive
terms $\epsilon_i$ must remain coherent across many integer transitions.

Potential target:

```text
large m + near-neutral product + positivity
forces local minima above the verified search threshold.
```

This is closer to Hercher's size-forcing logic than another residue table.

### 3. Spacing Or Collision Of Local Minima

If a hypothetical cycle has many local minima below an upper bound $B$, then it
places many positive integers into a finite interval, each carrying a forward
block context.

Possible route:

```text
many local minima below B
+ many block contexts
=> two contexts are too close or collide
=> shorter cycle, forbidden merge, or scale contradiction.
```

This would be an integer-native pigeonhole or spacing argument.  It should be
tested on toy block systems before being aimed at large Hercher rows.

### 4. Reverse-Tree Compatibility Between Minima

A cycle with many local minima can also be viewed as many reverse-tree branches
glued into one closed component.  Rather than sampling forward parity words,
study whether prescribed rise/fall transitions can coexist in a closed
positive-integer reverse structure below a bound.

The useful question is:

```text
How many local minima with specified block transitions can coexist in one
closed reverse-tree component below B?
```

This may expose branch scarcity or local modular incompatibility that the
$Q_{\text{odd}}$ quotient erases.

### 5. Faithful Hercher Profiler Before More Novelty

Before making this too abstract, build a small profiler that reproduces the
shape of Hercher / Simons pressure:

- input a block profile $(k_i,\ell_i)$;
- compute the reciprocal or load terms that appear in the literature;
- compute the lower scale pressure on the minimum element;
- compare with the verified upper threshold;
- identify which block features drive the size explosion.

This is not an attempt to reprove Hercher immediately.  It is a way to learn
which integer-local constraints are actually doing work.

## Suggested First Step

Implement the local-minimum affine system explicitly for modest block profiles:

1. build the $m$ local-minimum variables and block transitions;
2. emit the affine matrix, offset vector, and per-block divisibility conditions;
3. attach positivity and local-minimum inequalities;
4. test the system on known trivial cycles and small artificial block profiles;
5. compare the feasible-region view with the existing cyclic quotient
   determinant/SNF view.

The success criterion is not better prediction of $\gcd(D,\rho)$.  The success
criterion is whether the local-minimum system exposes an integer size,
ordering, spacing, or feasibility constraint that is invisible in the relaxed
$Q_{\text{odd}}$ model.
