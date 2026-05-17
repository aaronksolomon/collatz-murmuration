# Corrections to Cycle Linear System Letter

Correction note for `docs/research/cycle-linear-system-letter.md`.

## Cyclic Condition

Original text:

```text
If we assume there is a cycle of length n, then we will have:

x_n = x_1
```

Corrected text:

```text
If we assume there is a cycle of length n, then we will have:

C(x_n) = x_1
```

The variables in a length `n` cycle are distinct positions in the orbit, with
the map returning the last position back to the first. The closing condition is
therefore `C(x_n) = x_1`, not necessarily `x_n = x_1`.

## Sparse Linear System

Original text:

```text
We can solve this system (simple though it is using gaussian eliminaton or any
advanced techniques). A is also sparse so solvers that work on well on sparse
matricies work well.
```

Corrected text:

```text
We can solve this system and any larger matrix using Gaussian elimination or
any advanced techniques. Also in general, as n grows, nonzero elements are only
on the diagonal, in one one off-diagonal that is one position above the main
diagonal, and in one position in the first column, last row. So A is sparse.
Solvers that work on well on sparse matrices work well.
```

Cleaned version:

```text
We can solve this system, and larger systems of the same form, using Gaussian
elimination or more advanced linear algebra methods. As n grows, the matrix A
remains sparse: its nonzero entries occur only on the main diagonal, on the
superdiagonal one position above the main diagonal, and in the wraparound entry
in the last row and first column. Sparse solvers are therefore a natural fit.
```

## Rational Rather Than Integer Solutions

Original text:

```text
The guaranteed solution may be a rational number, not just a fraction. And it
will be a rational with an odd denominator. In fact, to embrace the problem
fully we have to enlarge C(x) to be defined also on rationals (which
fortunately, also include Z):
```

Corrected text:

```text
The guaranteed solution may be a rational number, not necessarily an integer.
Further, it will be a rational number with an odd denominator since the
determinant of A is odd. In fact, to embrace the problem fully we have to
enlarge C(x) to be defined also on rationals (which, fortunately, also include
Z). Since Z is contained within the rationals, Q, we know that all integer
cycles will also be included in the set of all rational cycles.
```

Cleaned version:

```text
The guaranteed solution need not be integral. In general it is rational. Since
the determinant of A is odd, the denominator of each solution coordinate, in
lowest terms, is odd. It is therefore natural to extend C from integers to
rationals with odd denominator. Because Z is contained in Q, every integer
cycle is also represented among these rational cycles.
```
