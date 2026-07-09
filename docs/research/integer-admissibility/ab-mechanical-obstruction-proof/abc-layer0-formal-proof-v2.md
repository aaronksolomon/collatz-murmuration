# ABC Layer 0 — Off-Critical Row Exclusion

Date: 2026-07-08

Canonical name: **IAP-L0-FP**.

## Purpose

This document proves the Layer 0 off-critical exclusion theorem used by later
integer-admissibility arguments.

The theorem is intentionally narrow. It uses only:

1. the Direct AB Envelope imported from **IAP-CB-FP**; and
2. the verified finite basin imported from Barina's verification result.

The final citable result is **Theorem L0.6**: any nontrivial positive integer
Collatz cycle in row $(n,u)$ must lie in the thin near-critical strip

```math
0 < n-u\log_2 3 \le \frac{n-u}{2^{71}}.
```

The proof proceeds by first excluding every positive-denominator row outside
this strip, then applying that exclusion to any hypothetical nontrivial cycle.

Numbering convention:

- Sections I0.1 through L0.6 are imported results, definitions, lemmas, or
  theorems.
- Every proof is written as a numbered sequence so that later documents can
  cite individual proof steps as `L0.x, step y`.

---

## Imported results

### I0.1 — Direct AB Envelope

The document **IAP-CB-FP** supplies a row floor certificate $M(n,u)$ and proves
that, for every positive-denominator row $(n,u)$,

```math
M(n,u) < \frac{n-u}{n-u\log_2 3}.
```

Layer 0 uses only the following formal consequence of that certificate:

> If a nontrivial positive integer Collatz cycle has row $(n,u)$, then at least
> one coordinate of the cycle is at most $M(n,u)$.

Thus $M(n,u)$ is a row-level upper certificate for the smallest coordinate that
any nontrivial cycle of row $(n,u)$ would have to contain.

### I0.2 — Verified basin below $2^{71}$

Barina's verification result is used in the following form:

> Every positive integer $x < 2^{71}$ reaches the trivial Collatz cycle $\{1,2\}$
> under accelerated Collatz iteration.

Consequently, no nontrivial positive integer Collatz cycle contains a coordinate
$x<2^{71}$.

---

## Definitions

### D0.1 — Accelerated Collatz map

Let $T$ be the accelerated Collatz map on positive integers:

```math
T(x)=
\begin{cases}
(3x+1)/2, & x \text{ odd},\\
x/2, & x \text{ even}.
\end{cases}
```

The trivial positive cycle is $\{1,2\}$.

A **nontrivial positive integer Collatz cycle** is a finite periodic orbit of
$T$ in positive integers that is not the trivial cycle $\{1,2\}$.

### D0.2 — Parity word and row

Let

```math
x_0,x_1,\ldots,x_{n-1}
```

be a periodic orbit of $T$, with indices taken modulo $n$.  Its parity word is

```math
b=(b_0,\ldots,b_{n-1})\in\{0,1\}^n,
\qquad
b_k \equiv x_k \pmod 2.
```

The **row** of the orbit is the integer pair

```math
(n,u),
\qquad
u = \sum_{k=0}^{n-1} b_k.
```

Thus $n$ is the period length and $u$ is the number of odd steps in one
period.  We say that a cycle has **row $(n,u)$**, or equivalently is **of row
$(n,u)$**, when its period length is $n$ and its parity word has exactly $u$
odd entries.

Throughout this document, an admissible row means an integer pair $(n,u)$
satisfying

```math
n\ge 1,
\qquad
1\le u<n.
```

Define

```math
z=z(n,u)=n-u,
```

so $z$ is the number of even steps in one period of any trajectory of row
$(n,u)$.

### D0.3 — Critical drift and denominator

For a row $(n,u)$, define

```math
D(n,u)=2^n-3^u,
\qquad
\varepsilon(n,u)=n-u\log_2 3.
```

A row $(n,u)$ is **positive-denominator** if

```math
D(n,u)>0.
```

Equivalently,

```math
D(n,u)>0
\iff
2^n>3^u
\iff
n>u\log_2 3
\iff
\varepsilon(n,u)>0.
```

Thus a row $(n,u)$ is positive-denominator exactly when

```math
\varepsilon(n,u)>0.
```

### D0.4 — Row support and row exclusion

A row $(n,u)$ **supports** a nontrivial positive integer Collatz cycle if there
exists a nontrivial positive integer Collatz cycle of row $(n,u)$.

A row $(n,u)$ is **excluded** if it supports no nontrivial positive integer
Collatz cycle.

Equivalently,

```math
(n,u)\text{ is excluded}
\quad\Longleftrightarrow\quad
\nexists\text{ nontrivial positive integer cycle of row }(n,u).
```

This definition deliberately excludes only new/nontrivial cycles.  The known
cycle $\{1,2\}$ is not part of the exclusion target.

---

## L0.1 — Positive cycles require positive denominator

**Lemma.**  If a positive integer Collatz cycle has row $(n,u)$, then

```math
D(n,u)=2^n-3^u>0.
```

Hence every positive integer Collatz cycle has

```math
\varepsilon(n,u)>0.
```

**Proof.**

1. Compose the accelerated affine maps along one period.  For a parity
   word with $u$ odd steps, there is a positive integer numerator $\rho(b)>0$ such
   that

   ```math
   x_n=\frac{3^u x_0+\rho(b)}{2^n}.
   ```

2. Since the orbit is periodic, $x_n=x_0$.  Therefore

   ```math
   2^n x_0=3^u x_0+\rho(b),
   ```

3. and hence

   ```math
   (2^n-3^u)x_0=\rho(b).
   ```

4. Because $x_0>0$ and $\rho(b)>0$, it follows that

   ```math
   2^n-3^u>0.
   ```

5. By Definition D0.3, this is equivalent to

   ```math
   \varepsilon(n,u)>0.
   ```

---

## L0.2 — Direct AB floor bound

**Theorem.**  For every positive-denominator row $(n,u)$, the imported row
floor certificate satisfies

```math
M(n,u) < \frac{z(n,u)}{\varepsilon(n,u)}.
```

**Proof.**

1. This is the Direct AB Envelope imported from **IAP-CB-FP**, using the notation

   ```math
   z(n,u)=n-u,
   \qquad
   \varepsilon(n,u)=n-u\log_2 3.
   ```

---

## L0.3 — Basin discharge

**Lemma.**  Let $(n,u)$ be a row.  If

```math
M(n,u)<2^{71},
```

then $(n,u)$ is excluded.

**Proof.**

1. Suppose, for contradiction, that $(n,u)$ supports a nontrivial
   positive integer Collatz cycle.  By the defining property of $M(n,u)$, that
   cycle has some coordinate $x$ satisfying

   ```math
   x\le M(n,u)<2^{71}.
   ```

2. By the verified basin input I0.2, the forward orbit of $x$ reaches the trivial
   cycle $\{1,2\}$.  Since $x$ already lies on a periodic orbit, that periodic
   orbit must be $\{1,2\}$.  This contradicts the assumption that the cycle is
   nontrivial.  Therefore $(n,u)$ supports no nontrivial positive integer Collatz
   cycle, so the row is excluded.

---

## L0.4 — Off-critical exclusion

**Lemma.**  Let $(n,u)$ be a positive-denominator row.  If

```math
\varepsilon(n,u)>\frac{z(n,u)}{2^{71}},
```

then $(n,u)$ is excluded.

**Proof.**

1. Since the row is positive-denominator,

   ```math
   \varepsilon(n,u)>0
   \qquad\text{and}\qquad
   z(n,u)=n-u>0.
   ```

2. The hypothesis gives

   ```math
   \varepsilon(n,u)>\frac{z(n,u)}{2^{71}}.
   ```

3. Dividing by the positive quantity $\varepsilon(n,u)$ and multiplying by
   $2^{71}$ gives

   ```math
   \frac{z(n,u)}{\varepsilon(n,u)}<2^{71}.
   ```

4. By L0.2,

   ```math
   M(n,u)<\frac{z(n,u)}{\varepsilon(n,u)}.
   ```

5. Therefore

   ```math
   M(n,u)<2^{71}.
   ```

6. By L0.3, $(n,u)$ is excluded.

---

## L0.5 — Layer 0 row exclusion

**Theorem.**  Every positive-denominator row satisfying

```math
\varepsilon(n,u)>\frac{z(n,u)}{2^{71}}
```

is excluded.

Equivalently, every positive-denominator row satisfying

```math
n-u\log_2 3>\frac{n-u}{2^{71}}
```

supports no nontrivial positive integer Collatz cycle.

**Proof.**

1. This is exactly L0.4, restated as a row-level exclusion theorem.

---

## L0.6 — Main cycle consequence

**Theorem.**  If a nontrivial positive integer Collatz cycle has row $(n,u)$,
then

```math
\boxed{
0<n-u\log_2 3\le \frac{n-u}{2^{71}}.
}
```

**Proof.**

1. By L0.1, the row of any positive integer Collatz cycle is
   positive-denominator, so

   ```math
   \varepsilon(n,u)>0.
   ```

2. If

   ```math
   \varepsilon(n,u)>\frac{z(n,u)}{2^{71}},
   ```

3. then L0.5 excludes row $(n,u)$, meaning that no nontrivial positive integer
   cycle can have row $(n,u)$.  This contradicts the hypothesis that the given
   nontrivial cycle has row $(n,u)$.  Therefore

   ```math
   \varepsilon(n,u)\le \frac{z(n,u)}{2^{71}}.
   ```

4. Combining the two inequalities gives

   ```math
   0<\varepsilon(n,u)\le \frac{z(n,u)}{2^{71}},
   ```

5. equivalently,

   ```math
   0<n-u\log_2 3\le \frac{n-u}{2^{71}}.
   ```

---

## Remarks for later documents

1. Later layers should cite **Theorem L0.5** when reasoning at the row-exclusion
   level:

   ```math
   \varepsilon(n,u)>\frac{z(n,u)}{2^{71}}
   \quad\Longrightarrow\quad
   (n,u)\text{ is excluded}.
   ```

2. Later layers should cite **Theorem L0.6** when reasoning directly from the
   existence of a hypothetical nontrivial cycle:

   ```math
   \exists\text{ nontrivial positive integer cycle of row }(n,u)
   \quad\Longrightarrow\quad
   0<n-u\log_2 3\le \frac{n-u}{2^{71}}.
   ```

3. No claim is made here about rows with nonpositive denominator.  Such rows
   are unnecessary for the final cycle consequence because L0.1 shows that a
   positive integer cycle cannot have $D(n,u)\le 0$.

---

## References

**IAP-CB-FP.**  ABC Cycle-Bound Formal Proof.  Supplies the Direct AB Envelope
and the row floor certificate $M(n,u)$ used in L0.2 and L0.3.

**Barina 2025.**  D. Barina, "Improved verification limit for the convergence
of the Collatz conjecture," *The Journal of Supercomputing* 81, Article 810
(2025).  Used only for the verified basin below $2^{71}$.
