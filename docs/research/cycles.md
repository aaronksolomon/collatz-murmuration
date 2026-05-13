# Cycle Research Notes

This note summarizes the current cycle-related notebook group and the package
code that should be treated as the tested source for reusable routines.

## Active Notebooks

- `notebooks/nb cycles/sparse_cycle.ipynb` explores sparse cyclic systems,
  solver behavior, AB block parity vectors, and large structured candidates.
- `notebooks/nb cycles/matrix_cycle_explore.ipynb` explores symbolic and
  concrete cyclic matrices, denominator terms, and solution ordering.
- `notebooks/nb cycles/symbolic_determinants.ipynb` explores determinant
  expansions and Cramer-rule expressions for cyclic systems.
- `notebooks/nb cycles/reverse_noncyclic_rational.ipynb` explores reverse
  residual sums for finite noncyclic parity vectors.
- `notebooks/nb symbolic cosets/cycles from symbolic.ipynb` connects symbolic
  coset conditions with denominator gaps, gcd searches, and factorization.

## Tested Package Routines

The stable scalar cycle helpers live in `collatz.cycles` and are covered by
`tests/test_cycles.py`.

- `affine_for_parity_vector` composes a parity vector into
  `(a*x + b) / 2**n`.
- `cycle_value` solves the fixed-point equation for that composed map.
- `cyclic_denominator` and `cyclic_denominator_from_counts` compute
  `2**n - m**u`.
- `denominator_via_binomial_expansion` keeps the old notebook binomial
  expansion as a tested identity.
- `cyclic_numerator` and `cyclic_numerator_terms` compute the odd-step
  numerator contributions.
- `ab_counts`, `ab_pattern_to_parity`, and `uniform_ab_parity_vector` capture
  the AB model used by the sparse cycle notebooks.
- `reverse_residue_terms` and `reverse_residue_sum` capture the residual-sum
  convention from the reverse noncyclic rational notebook.

## Current Mathematical Frame

For a parity vector `b` of length `n` with `u` odd steps, the accelerated
Collatz-like map composes to

```text
x -> (m**u * x + r(b)) / 2**n
```

where `r(b)` is the accumulated offset contributed by odd steps. A cycle
candidate for that exact parity vector must satisfy

```text
x = r(b) / (2**n - m**u)
```

For positive integer cycles with the standard `3x + 1` accelerated map, the
denominator must be positive and divide the numerator. This makes lower-bound
work on possible cycle lengths naturally split into:

- denominator gap estimates for `2**n - 3**u`;
- numerator growth and divisibility constraints for parity-vector structure;
- parity consistency checks for any integer candidate returned by the fixed
  point formula.

## Cleanup Direction

The notebooks should remain readable research artifacts. Reusable scalar
formulas should be imported from `collatz.cycles`; symbolic derivations,
matrix-building experiments, solver diagnostics, and exploratory plots can
remain in notebooks until they become stable enough for package code.
