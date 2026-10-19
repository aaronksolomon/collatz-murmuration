# Independent review of BFS1 §8: reduced outside product height

Reviewer: internal agent `/root/arithmetic_routes`, supporting ORCA15. Date: 2026-10-19 UTC. **Disposition: ACCEPT for a nonempty finite set of free blocks**, with the source's stated fixed-outside and original-phase cap scope. No mathematical correction is required in that scope. The reviewer did not construct this argument. This receipt is separate from the accepted BFS1 §§2–7 review and its R55 supplement.

Exact target: `/workspace/scratch/ab29802e6911/support03/product_geometry_pass03.md`, 26,576 bytes, SHA-256 `dc153c45f76a4acd17316e7f523618f4639d72c73cdcde7f216aacf245fbd621`. Section §8 is the zero-based interval `[21378,23902)`, 2,524 bytes, SHA-256 `4539cba6280c3d869f1bcc483daacdf9612e24e5414b5e170aa67e4a432e8dca`.

## Divisibility and cap implication

Write the frozen outside terminal/start ratio in lowest terms as \(A/B\), with \(A,B\) positive coprime integers. For \(s\ge1\) free blocks, exact product is

```math
A\prod_{i=1}^s z_i=B\prod_{i=1}^s r_i.
```

Euclid's lemma gives \(A\mid\prod_i r_i\) and \(B\mid\prod_i z_i\). Since these products are positive integers, \(A\le\prod_i r_i\) and \(B\le\prod_i z_i\). Multiplying the strict positive phase caps gives exactly

```math
A<\prod_i U_i^{\rm in},\qquad
B<\prod_i U_i^{\rm out}.
```

With a common cap \(U>1\), logarithms yield the source's strict bound \(s>\log\max(A,B)/\log U\). The nonempty-free-set convention matters only for the empty-product edge case: if no block is free, exact product is simply the already frozen condition \(A=B=1\), and the strict displayed cap inequalities are not a separate test.

## Why complementary true intervals already pass this coarse bound

Order the free blocks cyclically. The complementary outside portion between consecutive free blocks is a true native interval, so its internal product telescopes to its terminal divided by its start. Its terminal occupies the original phase of the next free entrance and is strictly below that entrance's cap. Its start occupies the original phase of the preceding free terminal and is strictly below that terminal's cap. Multiplying over the complementary intervals produces an unreduced numerator below \(\prod_i U_i^{\rm in}\) and an unreduced denominator below \(\prod_i U_i^{\rm out}\). Reducing the ratio divides both by a positive integer and cannot increase either. Empty complementary intervals contribute one and cause no problem; a phase cap containing a positive integer is greater than one.

This reasoning uses the original endpoint phases and the internal true-interval telescoping. It does not infer that a prospective new free value equals the frozen adjacent endpoint. Numerical attachment of the new free blocks would be an additional requirement, while the coarse cap inequalities are already automatic before imposing it.

The advertised failure is therefore exact: large individual outside values do not force a reduced numerator or denominator large enough to exceed the available free caps. Genuine complementary intervals cancel their interiors. A badly broken frozen outside can still fail the divisibility/cap test, but a lower bound on its reduced height would need proof on that same outside family. No such bound, variable-outside union exclusion, or independent prime invariant follows from this argument. AOP-R56 absorbs it on that result's exact two-free-block completion domain.

The review was analytic. Document reads and exact byte/hash checks were the only executed operations; no numerical research, trajectory generation, formal check, installation, or remote publication occurred.
