# Collatz Cycles as Cyclic Linear Systems

This note isolates the mathematical argument behind the explanatory letter. It
uses the accelerated Collatz map

```math
C(x) =
\begin{cases}
(3x + 1)/2, & x \text{ odd},\\
x/2, & x \text{ even}.
\end{cases}
```

## Parity Data for a Proposed Cycle

Assume a cycle of length `n`:

```math
x_1, x_2, \ldots, x_n,
```

with closing condition

```math
C(x_n) = x_1.
```

Let the parity vector be

```math
b = (b_1, b_2, \ldots, b_n), \qquad b_i \in \{0,1\},
```

where

```math
b_i =
\begin{cases}
0, & x_i \text{ even},\\
1, & x_i \text{ odd}.
\end{cases}
```

For each position define

```math
c_i = -2b_i - 1.
```

Thus

```math
c_i =
\begin{cases}
-1, & b_i = 0,\\
-3, & b_i = 1.
\end{cases}
```

## Linear Equation at Each Step

The step equation `x_{i+1} = C(x_i)` can be written uniformly as

```math
c_i x_i + 2x_{i+1} = b_i.
```

Indeed:

- if `b_i = 0`, then `c_i = -1`, and the equation is
  `-x_i + 2x_{i+1} = 0`, so `x_{i+1} = x_i/2`;
- if `b_i = 1`, then `c_i = -3`, and the equation is
  `-3x_i + 2x_{i+1} = 1`, so `x_{i+1} = (3x_i + 1)/2`.

For the final step, use the cyclic convention

```math
x_{n+1} = x_1.
```

## Matrix Form

Let

```math
x = (x_1, x_2, \ldots, x_n)^T.
```

Then the cycle equations become

```math
A_b x = b,
```

where the right-hand side vector is the parity vector `b` itself, and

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

The matrix is sparse: the only nonzero entries are on the main diagonal, the
superdiagonal, and the wraparound entry in row `n`, column `1`.

## Example: The Basic Positive Cycle

For the known cycle

```math
1 \to 2 \to 1,
```

the parity vector is

```math
b = (1,0).
```

Then

```math
A_b =
\begin{pmatrix}
-3 & 2 \\
2 & -1
\end{pmatrix},
\qquad
b =
\begin{pmatrix}
1 \\
0
\end{pmatrix}.
```

The system is

```math
-3x_1 + 2x_2 = 1,
```

```math
2x_1 - x_2 = 0.
```

Solving gives

```math
x_1 = 1, \qquad x_2 = 2.
```

## Determinant and Uniqueness

Let

```math
u = \sum_{i=1}^n b_i
```

be the number of odd steps. The determinant is controlled, up to sign
convention, by

```math
2^n - 3^u.
```

Since powers of `2` and powers of `3` cannot be equal for positive `n` unless
both exponents are zero, this determinant is nonzero for nonempty cycles.
Therefore, for every proposed parity vector `b`, the linear system has a unique
solution over the rationals.

Also, `2^n - 3^u` is odd. This matters because the denominator of any rational
solution coordinate divides an odd determinant, so the solution has odd
denominators after reduction.

## Rational Extension

The linear system produces a rational cycle for every parity vector. To make
this natural dynamically, extend `C` to rationals with odd denominator.

For

```math
x = p/q, \qquad q \text{ odd},
```

define parity by the numerator `p`, and set

```math
C(p/q) =
\begin{cases}
(3p + q)/(2q), & p \text{ odd},\\
p/(2q), & p \text{ even}.
\end{cases}
```

The denominator remains odd after reduction because any factor of `2` introduced
in `2q` can only cancel against the numerator. Thus this rational domain is
closed under the extended map.

Since

```math
\mathbb{Z} \subset \mathbb{Q},
```

every integer cycle is included among these rational cycles.

## Fixed-Point Form of a Parity Vector

The same cycle condition can be written without the matrix. Composing the steps
for a fixed parity vector gives an affine map

```math
x \mapsto \frac{3^u x + \rho(b)}{2^n},
```

where `rho(b)` is the accumulated contribution of the odd steps. Older notes
used `r(b)` for this numerator; this note uses `rho(b)` to separate the cyclic
numerator from the reverse-residual convention developed in the rho-function
notebooks.

Reindexing from `(b_1,\ldots,b_n)` to `(b_0,\ldots,b_{n-1})` to match the
implementation convention, the cyclic numerator is

```math
\rho(b)
  =
  \sum_{i=0}^{n-1}
    b_i\,2^i\,3^{\sum_{j=i+1}^{n-1}b_j}.
```

This formula is directly implemented by `collatz.cycles.cyclic_numerator` and
verified in `tests/test_cycles.py`. A cycle candidate must satisfy

```math
x = \frac{3^u x + \rho(b)}{2^n}.
```

Equivalently,

```math
x = \frac{\rho(b)}{2^n - 3^u}.
```

This is the scalar form of the same denominator obstruction.

## Cyclic Rho Coordinates

The scalar fixed-point formula above computes the coordinate associated with
one chosen starting position. For the whole rational cycle, rotate the parity
vector. Define

```math
\rho_k(b) = \rho(\operatorname{rot}_k(b)).
```

Then the corresponding coordinate is

```math
x_k(b) = \frac{\rho_k(b)}{2^n - 3^u}.
```

For fixed `(n,u)`, the denominator is independent of the parity ordering and
of the rotation. Therefore, when `2^n - 3^u > 0`, comparing minimum cycle
coordinates is equivalent to comparing minimum cyclic rho values:

```math
\min_k x_k(b)
  =
\frac{\min_k \rho_k(b)}{2^n - 3^u}.
```

## Integer Cycle Criterion

For a proposed positive integer cycle, three things must hold:

- the rational solution associated with its parity vector must have integer
  coordinates;
- those coordinates must have the parity pattern specified by `b`;
- all coordinates must be positive.

Thus the existence of a rational cycle for every parity vector does not imply
the existence of an integer cycle for every parity vector. The Collatz cycle
problem is precisely the problem of showing that no parity vector, except the
basic `(1,0)` pattern and its rotations/repetitions, satisfies the integer and
positivity constraints.

## Lower-Bound Strategy

For fixed `n`, one can compare all parity vectors and ask which one maximizes
the minimum coordinate of its rational cycle:

```math
\max_b \min_i x_i(b).
```

If this maximum possible minimum is below a verified convergence bound for all
cycle lengths up to some threshold, then no integer cycle in that range can
exist outside the known cycle.

The current computational evidence suggests that structured AB parity patterns,
using blocks

```math
A = 10, \qquad B = 110,
```

play a central role in this max-min problem. The key proof obligation is to
replace this numerical observation with a theorem showing that the proposed
structured parity vector really maximizes the minimum coordinate, or at least
gives a rigorous upper bound on it.

In rho notation, the exact AB minimax hypothesis is:

```math
\min_k \rho_k(b)
  \leq
\min_k \rho_k(b_{AB})
```

for every parity vector `b` with the same length `n` and odd-step count `u`.
This is stronger than strictly needed for cycle exclusion; a computable upper
bound near the AB value may be sufficient.

## Proof Obligations

The argument should be separated into independently checkable claims:

- prove the determinant formula, with a fixed sign convention;
- prove the affine fixed-point formula agrees with the matrix system;
- characterize the numerator `rho(b)` and its dependence on the parity vector;
- prove that cyclic rotations give the coordinate vector through `rho_k(b)`;
- prove the parity-consistency conditions for rational and integer solutions;
- prove or bound the max-min claim for the structured AB parity vectors;
- connect the resulting minimum-coordinate bound to the verified computational
  convergence range.
