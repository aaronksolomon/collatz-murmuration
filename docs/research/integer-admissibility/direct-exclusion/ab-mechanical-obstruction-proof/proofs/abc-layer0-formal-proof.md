# ABC Layer 0 — Formal Proof

Date: 2026-07-06  

Canonical name: **IAP-L0-FP**.

This document is a standalone formal proof document for ABC Layer 0.  It may
cite only published work and canonically named formal proof documents.

Formal source:

- **IAP-CB-FP** — ABC Cycle-Bound Formal Proof.  Supplies the Direct AB
  Envelope used in L0-B1.  Current repo sources:
  `../cycle-bounds/cycles.md` and
  `../cycle-bounds/cycle-length-bound-standalone.md`.

Published source:

- **Barina 2025** — supplies the verified Collatz convergence basin criterion
  used in L0-B2.

---

## L0-F0 — Collatz Domain

Let $\mathbb{Q}_\text{odd}$ denote the ring of rationals with odd denominator.
Every $x \in \mathbb{Q}_\text{odd}$ has a unique representation

```math
x = \frac{m}{d}, \qquad d \text{ odd},\quad \gcd(m,d)=1.
```

The *parity* of $x$ is $m \bmod 2$.  The *accelerated Collatz maps*
$T_1, T_0 \colon \mathbb{Q}_\text{odd} \to \mathbb{Q}_\text{odd}$ are

```math
T_1(x) = \frac{3x+1}{2} \quad (m \text{ odd}),
\qquad
T_0(x) = \frac{x}{2} \quad (m \text{ even}).
```

Both maps preserve $\mathbb{Q}_\text{odd}$: $T_1$ maps $m/d \mapsto (3m+d)/(2d)$
with $3m+d$ even and $2d$ having odd part $d$; $T_0$ maps $m/d \mapsto (m/2)/d$
with $m/2$ an integer since $m$ is even.

A *positive integer Collatz cycle* of length $n$ is a finite orbit
$x_0, x_1, \ldots, x_{n-1}$ of positive integers satisfying

```math
x_{k+1} = T_{b_k}(x_k), \qquad x_n = x_0,
```

for a binary *parity word* $b = (b_0, \ldots, b_{n-1}) \in \{0,1\}^n$, where
$b_k$ is the parity of $x_k$.  Writing $u = \sum_{k=0}^{n-1} b_k$ for the
number of $T_1$-steps, the cycle equation reduces to

```math
2^n\,x_0 = 3^u\,x_0 + \rho_0(b),
```

so that $x_0 = \rho_0(b)/D(n,u)$ where $\rho_0(b)$ is the cyclic numerator
and $D(n,u) = 2^n - 3^u$.  

---

## L0-A1 — Definitions

A *row* is an ordered pair $(n,u)$ with

```math
n\ge 1,
\qquad
1\le u<n.
```

For a row $(n,u)$, define

```math
D(n,u)=2^n-3^u,
\qquad
z=n-u,
\qquad
\varepsilon(n,u)=n-u\log_2 3.
```

A row is *positive-denominator* if

```math
D(n,u)>0.
```

Since

```math
D(n,u)>0
\iff
2^n>3^u
\iff
n>u\log_2 3
\iff
\varepsilon(n,u)>0,
```

positive-denominator rows are exactly the rows with

```math
\varepsilon(n,u)>0.
```

Let $M(n,u)$ denote the AB row minimum coordinate supplied by **IAP-CB-FP**.
$M(n,u)$ is the infimum over all parity words $b$ with $u$ ones of
$\min_k x_k(b)$; any positive integer Collatz cycle in row $(n,u)$ must have
some coordinate $\le M(n,u)$.

A positive-denominator row $(n,u)$ is *excluded* if it supports no positive
integer Collatz cycle.

---

## L0-B1 — Direct AB Envelope Theorem

**Theorem.**  For every positive-denominator row,

```math
\boxed{
M(n,u)<\frac{z}{\varepsilon(n,u)}.
}
```

**Formal source.**  This is the Direct AB Envelope theorem from
**IAP-CB-FP**.

---

## L0-B2 — Verified Basin Discharge

**Criterion.**  If $M(n,u)<2^{71}$, then the row $(n,u)$ is excluded.

**Proof.**  By definition of $M(n,u)$, any positive integer cycle in row
$(n,u)$ has some coordinate $x \le M(n,u) < 2^{71}$.  By **Barina 2025**,
every positive integer below $2^{71}$ converges to $\{1,2\}$ under iteration
of $T_1, T_0$, so it belongs to no new cycle.  Therefore row $(n,u)$ supports
no positive integer cycle, i.e., it is excluded.

---

## L0-C1 — Off-Critical Exclusion Lemma

**Lemma.**  Let $(n,u)$ be a positive-denominator row.  If

```math
\varepsilon(n,u)>\frac{z}{2^{71}},
```

then $(n,u)$ is excluded.

**Proof.**

1. By L0-B1,

   ```math
   M(n,u)<\frac{z}{\varepsilon(n,u)}.
   ```

2. The hypothesis is

   ```math
   \varepsilon(n,u)>\frac{z}{2^{71}}.
   ```

3. Since $z>0$ and $\varepsilon(n,u)>0$ for a positive-denominator row, all
divisions below preserve the inequality orientation.

4. Divide the hypothesis by $\varepsilon(n,u)$ and multiply by $2^{71}$:

   ```math
   2^{71}>\frac{z}{\varepsilon(n,u)}.
   ```

5. Equivalently,

   ```math
   \frac{z}{\varepsilon(n,u)}<2^{71}.
   ```

6. Combining steps 1 and 5 gives

   ```math
   M(n,u)<2^{71}.
   ```

7. By L0-B2, this implies that $(n,u)$ is excluded.

8. Therefore $(n,u)$ is excluded.

---

## L0-C2 — Survivor Strip Theorem

**Theorem.**  Let $(n,u)$ be a positive-denominator row.  If $(n,u)$ is not
excluded, then

```math
\boxed{
0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
}
```

**Proof.**

1. Since $(n,u)$ is positive-denominator, L0-A1 gives

   ```math
   \varepsilon(n,u)>0.
   ```

2. Suppose, for contradiction, that

   ```math
   \varepsilon(n,u)>\frac{z}{2^{71}}.
   ```

3. Then L0-C1 applies and $(n,u)$ is excluded.

4. This contradicts the hypothesis that $(n,u)$ is not excluded.

5. Therefore

   ```math
   \varepsilon(n,u)\le \frac{z}{2^{71}}.
   ```

6. Combining steps 1 and 5 gives

   ```math
   0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
   ```

---

**Remark L0-R1.**  The theorem L0-C2 is the only Layer 0 result used by later
arguments.

**Remark L0-R2.**  A nontrivial positive integer cycle whose row is not excluded
therefore satisfies the survivor-strip condition:

```math
0<\varepsilon(n,u)\le \frac{z}{2^{71}}.
```

Later arguments refer directly to L0-C2 when the survivor-strip condition is
needed.

---

## References

**Barina 2025.**  D. Barina, "Improved verification limit for the convergence
of the Collatz conjecture," *The Journal of Supercomputing* 81, Article 810
(2025).  Used only for the verified basin discharge implication.
