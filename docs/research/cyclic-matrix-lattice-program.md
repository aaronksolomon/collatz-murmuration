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

## Smith Normal Form Theorem

The sparse cyclic matrix has a simple Smith normal form:

```math
\operatorname{SNF}(A_b)
  =
  \operatorname{diag}(1,\ldots,1, |2^n - 3^u|)
```

for every nonempty parity word, with the $n=1$ matrix interpreted as $[c_1+2]$.

Consequently the cokernel is cyclic:

```math
\mathbb{Z}^n / A_b\mathbb{Z}^n
  \cong
  \mathbb{Z}/|2^n - 3^u|\mathbb{Z}.
```

This explains why the integer obstruction collapses to the familiar single
cyclic denominator obstruction. The $\rho$ divisibility criterion is then the
scalar presentation of the same lattice-membership condition.

### Role of the Result

This theorem should be treated as an infrastructure lemma, not as a new cycle
exclusion by itself. It does not add a stronger obstruction than the existing
condition

```math
D \mid \rho_k(b).
```

Instead, it shows that this condition is the complete integer-lattice
obstruction for the cyclic matrix system. The rational solution exists for every
word; integrality is a single cyclic residue condition; parity correctness,
sign, and primitivity remain separate constraints.

This is useful because it gives a compact algebraic container for later work:

- it makes the matrix formulation equivalent to one cyclic denominator
  obstruction, rather than an uncontrolled system of many equations;
- it separates integrality from parity correctness and sign constraints;
- it gives a natural way to compare rotations and necklace classes through a
  cyclic quotient;
- it should generalize cleanly to odd-multiplier `mx+k` systems with denominator
  $2^n-m^u$;
- it may provide a reusable lattice language for symbolic-coset, generalized-map,
  and rational-cycle searches.

### Proof

We use the determinant-divisor characterization of Smith normal form. Let
$\Delta_k(A_b)$ be the gcd of all $k\times k$ minors, with
$\Delta_0(A_b)=1$. If the Smith invariant factors are
$d_1,\ldots,d_n$, then

```math
\Delta_k(A_b) = d_1\cdots d_k.
```

First, the determinant has only two nonzero permutation terms. One term chooses
all diagonal entries and contributes $\prod_i c_i = (-1)^n3^u$. The other
chooses all cyclic superdiagonal/wraparound entries and contributes
$(-1)^{n-1}2^n$. Hence

```math
|\det A_b| = |2^n - 3^u|.
```

This gives $\Delta_n(A_b)=|2^n-3^u|$.

It remains to show $\Delta_{n-1}(A_b)=1$. Delete row $r$ and column $s$.
In the remaining graph of allowed nonzero entries, every row has at most one
superdiagonal edge and one diagonal edge. Since one row and one column have been
removed from the original directed cycle, any nonzero perfect matching is forced:
starting at column $s$, follow the cyclic superdiagonal chain until row $r$ is
reached, and use diagonal entries everywhere else. Therefore each
codimension-one minor has absolute value

```math
2^a3^b,
```

where $a=(r-s)\bmod n$ counts the forced `2` entries and $b$ counts the odd
diagonal entries left outside that forced chain.

Now choose two cofactors. A principal cofactor, say deleting row and column `0`,
has $a=0$, so it is odd. If the word has some odd row $r$ with $b_r=1$, delete
row $r$ and column $r+1$ modulo $n$. The forced chain has length $n-1$ and
passes through every remaining row, so $b=0$; that cofactor is a power of `2`
and is not divisible by `3`. Thus the gcd of all codimension-one minors is
divisible by neither `2` nor `3`. Since every codimension-one minor has no prime
factors other than `2` and `3`, the gcd is `1`.

If the word is all zeros, a principal cofactor already has value `1`, so again
$\Delta_{n-1}(A_b)=1$.

Therefore

```math
d_1\cdots d_{n-1} = \Delta_{n-1}(A_b)=1,
```

so $d_1=\cdots=d_{n-1}=1$. Since the product of all invariant factors is
$|\det A_b|$, the final invariant factor is $|2^n-3^u|$. This proves the Smith
normal form and the cyclic cokernel statement.

## Computational Checks

The theorem was first found experimentally:

- exhaustive Smith normal form checks for all nonzero parity words through
  length `11`;
- random samples of `50` words each at lengths `12`, `16`, `20`, `24`, and `32`;
- deterministic random Smith normal form checks for `8` samples each at lengths
  `40`, `64`, `96`, `128`, and `160`, plus `5` samples at length `256` and
  `3` samples at length `512`;
- no counterexample to `diag(1,...,1, |D|)`.

The generic SymPy Smith normal form implementation hit recursion-depth or
runtime limits around length `1024` in this dense-matrix representation. The
cofactor certificate above is the better large-scale check because it avoids
dense Smith normal form and uses the sparse cyclic proof directly.

Deterministic random checks of the fast certificate passed:

- `100` samples at length `1_000`;
- `100` samples at length `10_000`;
- `20` samples at length `100_000`;
- `3` samples at length `1_000_000`.

The known negative `-17` cycle has parity word
`11110111000`, denominator $D = 2^{11} - 3^7 = -139$, and observed Smith form
`diag(1,1,1,1,1,1,1,1,1,1,139)`.

## Open Pathways

### 1. Identify the RHS Class Explicitly

Since the cokernel is cyclic, the right-hand side vector $b$ has one residue
class modulo $D = 2^n - 3^u$. The practical question is to write that class
directly and show it is exactly one of the $\rho_k(b)$ divisibility tests.

Expected payoff:

- a precise dictionary between matrix lattice membership and
  `D | rho_k(b)`;
- possible shortcuts for integrality testing;
- a way to compare different rotations as the same cokernel obstruction in
  different coordinates.

### 2. Primitive Cycle Classification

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

### 3. Search for Matrix Structure by Necklace Class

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
