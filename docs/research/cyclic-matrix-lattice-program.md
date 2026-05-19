# Cyclic Matrix Lattice Program

This note records a concrete formulation of the cycle problem as an integer
linear-algebra problem. It is closely related to the cyclic denominator and
$\rho$ formulations in `cycles.md`, but it emphasizes the sparse matrix family
itself.

## Core Formulation

Fix a cyclic parity word

```math
b = (b_1,\ldots,b_n), \qquad b_i \in \{0,1\}.
```

Set

```math
c_i = -2b_i - 1 =
\begin{cases}
-1, & b_i = 0,\\
-3, & b_i = 1.
\end{cases}
```

The proposed accelerated Collatz cycle is the cyclic linear system

```math
A_b x = b,
```

where

```math
A_b =
\begin{pmatrix}
c_1 & 2   & 0   & \cdots & 0 \\
0   & c_2 & 2   & \cdots & 0 \\
0   & 0   & c_3 & \ddots & 0 \\
\vdots & \vdots & \ddots & \ddots & 2 \\
2   & 0   & 0   & \cdots & c_n
\end{pmatrix}.
```

For $n=1$, the diagonal and wraparound terms occupy the same entry, so the
matrix is $[c_1 + 2]$. For $n \ge 2$, the displayed sparse cyclic form applies.

The determinant is

```math
\det A_b = \pm(2^n - 3^u), \qquad u = \sum_i b_i.
```

Thus every parity word has a unique rational solution. The integer cycle
problem is not existence over $\mathbb{Q}$; it is the stronger condition that
$A_b^{-1}b$ lies in $\mathbb{Z}^n$, has the specified parity pattern, and has
the desired sign.

## Integer Linear-Algebra View

For fixed $b$, this is an integer linear system:

```math
b \in A_b \mathbb{Z}^n.
```

If $b$ is allowed to vary, the problem becomes mixed-integer because the
diagonal entries of $A_b$ depend on the same binary parity word. The cleaner
research object is therefore the family of sparse cyclic integer matrices
$A_b$ indexed by necklaces or parity words.

Known primitive integer cycles should be treated as the baseline exceptions:

- positive length `2`: `1 -> 2 -> 1`;
- negative length `1`: `-1 -> -1`;
- negative length `3`: `-5 -> -7 -> -10 -> -5`;
- negative length `11`: `-17 -> -25 -> -37 -> -55 -> -82 -> -41 -> -61 -> -91 -> -136 -> -68 -> -34 -> -17`.

Longer repetitions of these cycles give longer words but not new primitive
cycles.

## Smith Normal Form Observation

The most promising matrix invariant is the Smith normal form of $A_b$.
Experiments suggest

```math
\operatorname{SNF}(A_b)
  =
  \operatorname{diag}(1,\ldots,1, |2^n - 3^u|)
```

for every nonempty parity word, with the $n=1$ matrix interpreted as
$[c_1+2]$.

If true, the cokernel is cyclic:

```math
\mathbb{Z}^n / A_b\mathbb{Z}^n
  \cong
  \mathbb{Z}/|2^n - 3^u|\mathbb{Z}.
```

This would explain why the integer obstruction collapses to the familiar
single cyclic denominator obstruction. The $\rho$ divisibility criterion is then
the scalar presentation of the same lattice-membership condition.

Scratch check:

- exhaustive for all nonzero parity words through length `11`;
- random samples of `50` words each at lengths `12`, `16`, `20`, `24`, and `32`;
- after adding library helpers, deterministic random checks also passed for
  `8` samples each at lengths `40`, `64`, `96`, `128`, and `160`, plus
  `5` samples at length `256` and `3` samples at length `512`;
- no counterexample to `diag(1,...,1, |D|)`.

The generic SymPy Smith normal form implementation hit recursion-depth or
runtime limits around length `1024` in this dense-matrix representation. That
looks like an implementation-scale issue rather than mathematical evidence
against the pattern. Longer experiments should either raise the recursion limit
for ad hoc checks or, better, use a proof-oriented determinantal-divisor
certificate that exploits the sparse cyclic form.

A faster certificate is now implemented. Deleting row `r` and column `s` gives
a codimension-one minor with absolute value

```math
2^a3^b,
```

where $a=(r-s)\bmod n$ and $b$ is the number of odd diagonal entries left
outside the forced superdiagonal chain. This avoids building a dense matrix or
running Smith normal form. The principal cofactor gives an odd minor, and
deleting any odd row together with the following column gives a minor not
divisible by `3`; for the all-zero word there is already a unit principal
cofactor. Since every codimension-one minor has only prime factors `2` and `3`,
these two witnesses force the codimension-one determinantal divisor to be `1`.

Deterministic random checks of the fast certificate passed:

- `100` samples at length `1_000`;
- `100` samples at length `10_000`;
- `20` samples at length `100_000`;
- `3` samples at length `1_000_000`.

The known negative `-17` cycle has parity word
`11110111000`, denominator $D = 2^{11} - 3^7 = -139$, and observed Smith form
`diag(1,1,1,1,1,1,1,1,1,1,139)`.

## Open Pathways

### 1. Prove the Smith Form

Show that all invariant factors except the last are `1`. Equivalently, prove
that the determinantal divisors below the full determinant are trivial. A direct
proof by row/column operations may be possible because the matrix uses only
`-1`, `-3`, and `2`, with `gcd(2,3)=1`.

The first quick check shows that a single unit $(n-1)\times(n-1)$ minor does not
always exist, but the gcd of the codimension-one minors is `1` in tested cases.
That points toward a determinantal-divisor proof rather than a single universal
minor.

The fast cofactor-exponent formula above is essentially this proof, modulo
writing out the forced-matching argument cleanly.

Expected payoff:

- a clean theorem for the matrix family;
- a rigorous bridge from `A_b x = b` to the cyclic denominator formulation;
- better language for why the matrix formulation is not merely numerical
  linear algebra.

### 2. Identify the RHS Class Explicitly

If the cokernel is cyclic, then the right-hand side vector $b$ has one residue
class modulo $D = 2^n - 3^u$. The practical question is to write that class
directly and show it is exactly one of the $\rho_k(b)$ divisibility tests.

Expected payoff:

- a precise dictionary between matrix lattice membership and
  `D | rho_k(b)`;
- possible shortcuts for integrality testing;
- a way to compare different rotations as the same cokernel obstruction in
  different coordinates.

### 3. Primitive Cycle Classification

Rephrase the cycle problem as:

```text
classify parity necklaces b for which A_b^{-1}b is an integer vector
with the correct parity pattern and sign.
```

Then prove that the only primitive solutions are the known positive and
negative cycles listed above.

This is not easier by default, but it is a clean target. It separates:

- rational existence, automatic for every word;
- integrality, a cokernel/lattice condition;
- parity correctness, an additional congruence condition;
- positivity or negativity, an ordering/sign condition.

### 4. Search for Matrix Structure by Necklace Class

Because rotations conjugate the cyclic system, experiments should work on
necklaces rather than raw words. Useful summaries:

- Smith form;
- determinant $D$;
- residue class of $b$ in the cokernel;
- coordinate vector $A_b^{-1}b$;
- primitive/repeated status;
- sign pattern and parity correctness.

This may connect the matrix notebooks, symbolic cosets, AB minimax, and
negative-cycle exploration into one finite search framework.

## Relation to Current Notes

`cycles.md` remains the source for the rational-cycle framework and the tested
$\rho$ formulas. This note is a side program: it asks whether the sparse cyclic
matrix family has a simple enough integer-lattice structure to become a useful
research object in its own right.

The reusable helpers live in `collatz.cycles`:

- `cycle_linear_system_matrix`;
- `cycle_linear_system_cofactor_factor_exponents`;
- `cycle_linear_system_cofactor_abs`;
- `cycle_matrix_smith_invariant_factors`;
- `expected_cycle_matrix_smith_invariant_factors`;
- `has_expected_cycle_matrix_smith_form`;
- `has_expected_cycle_matrix_smith_form_fast`.
