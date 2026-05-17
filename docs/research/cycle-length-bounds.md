# Cycle Length Bounds

This note collects the parts of the cycle program concerned with bounding the
largest possible minimum coordinate once the AB minimax statement is assumed.
The companion notes are:

- `cycles.md` for the rational-cycle framework and the global conditional implication;
- `ab-minimax-proof-strategy.md` for the open H1 theorem that AB maximizes the row minimum.

## Overview

For fixed $(n,u)$ in the positive-denominator regime, define

```math
M(n,u)=\max_b \min_k x_k(b),
\qquad
x_k(b)=\frac{\rho_k(b)}{2^n-3^u}.
```

If H1 holds, then at the top feasible one-count $u(n)$ this becomes the AB
quantity

```math
M(n,u(n))
  =
\frac{\rho_{\min,\text{AB}}(n,u(n))}{D(n,u(n))},
\qquad
D(n,u)=2^n-3^u.
```

The bounding problem is to show that the AB quantity stays below the verified
range $2^{68}$ through a useful range of lengths. Current evidence points to a
candidate threshold near $n^* \approx 3 \times 10^{10}$, but the argument still
needs either a proved analytic bound or a justified milestone / running-maximum
argument.

## Lemma M: Monotonicity in $u$

**Theorem.** Fix $n \ge 2$ and let $1 \le u' < u \le u(n)$ be feasible odd-step
counts, so both denominators are positive. Then

```math
M(n,u') < M(n,u).
```

In particular, for a fixed length $n$, it is enough to control the largest
feasible one-count $u(n)=\texttt{max\_one\_count\_positive\_denom}(n)$.

**Proof.** It suffices to show $M(n,u-1)<M(n,u)$. Let $b$ be any word with
$u-1$ one bits and let $b^+$ be obtained by changing any zero bit to one.
For every rotation $k$, the new odd bit contributes a positive term to
$\rho_k$, and every earlier odd bit in that rotation gains one extra factor of
$3$. Hence

```math
\rho_k(b^+)>\rho_k(b)
\qquad\text{for every }k.
```

At the same time,

```math
D(n,u)=2^n-3^u < 2^n-3^{u-1}=D(n,u-1),
```

so every coordinate increases:

```math
x_k(b^+,u)
  =
\frac{\rho_k(b^+)}{D(n,u)}
  >
\frac{\rho_k(b)}{D(n,u-1)}
  =
x_k(b,u-1).
```

Taking minima over $k$, then maximizing over all words with the relevant
one-counts, gives $M(n,u-1)<M(n,u)$. Repeating the one-step inequality proves
the theorem. $\square$

## Denominator Near-Misses and Milestones

The function $u(n)=\lfloor n/\log_2 3\rfloor$ is the largest one-count with
$D(n,u)>0$. The denominator becomes unusually small when $n/u$ is an excellent
rational approximation to $\log_2 3$. The important lengths are continued
fraction convergent or semiconvergent milestones of $\log_2 3$, beginning

```text
n = 2, 8, 65, 485, 24727, 125743, ...
```

Empirically, the running maxima of the AB values occur at these milestones.
That is a strong organizing observation, but it still needs proof if used to
replace direct verification over an interval.

At the main convergents, the denominator satisfies behavior close to

```math
D(n,u(n)) \approx \frac{2^n}{n}.
```

The denominator side is the more classical part of the problem: it is governed
by continued-fraction approximation and lower bounds for linear forms in
logarithms.

## Computed Milestones and Fast-Bound Values

The exact full-rho computations currently include the smaller convergents
through $n=24727$:

| $n$ | $u$ | $\log_2(M)$ | $\Delta\log_2(M)$ | $\Delta\log_2(n)$ | ratio |
|---|---|---|---|---|---|
| $8$ | $5$ | $4.62$ | -- | -- | -- |
| $65$ | $41$ | $9.83$ | $+5.21$ | $3.02$ | $1.73$ |
| $485$ | $306$ | $16.13$ | $+6.30$ | $2.90$ | $2.17$ |
| $24727$ | $15601$ | $27.62$ | $+11.49$ | $5.68$ | $2.02$ |

The notebook `notebooks/nb cycles/cycle_length_bound.ipynb` also computes a
fast canonical-root value at $n=125743$:

| $n$ | $u$ | canonical-root value |
|---|---|---|
| $125743$ | $79335$ | $\log_2(\rho_0/D) \approx 32.28$ |

The distinction matters. If $k^*=0$ is proved for the canonical AB word, then
the fast canonical-root value equals the exact AB minimum. Without that theorem,
it is still an unconditional upper bound because

```math
\rho_{\min,\text{AB}} \le \rho_0.
```

That upper bound is already useful for exclusion arguments; $k^*=0$ is needed
only when the value is claimed as the exact minimum.

The observed ratios strongly support near-quadratic growth rather than an
exponential model, but they do not by themselves prove an asymptotic theorem.

## Two-Factor Decomposition

The AB value factors as

```math
\frac{\rho_{\min,\text{AB}}}{D}.
```

The current heuristic decomposition is:

1. **Denominator factor.**

   ```math
   D(n,u(n)) \approx \frac{2^n}{n}
   ```

   at convergent milestones.

2. **Numerator factor.**

   ```math
   \rho_{\min,\text{AB}}(n,u(n)) \approx C\, n\,2^n.
   ```

   This is the new part. It requires understanding the minimizing AB rotation,
   with the observed `0101101` context currently serving as experimental
   evidence rather than a proved universal rule.

If both factors are made precise, then

```math
\log_2 M
  \approx
(n+\log_2 n) - (n-\log_2 n)
  =
2\log_2 n,
```

so the AB value would be near quadratic in $n$.

## Current Bounding Routes

1. **Exact rho-vector computation.**  
   Compute every rotation and divide by the common denominator. This is exact
   and currently practical through the $n=24727$ milestone.

2. **Fast canonical-root upper bound.**  
   Compute $\rho_0/D$ for the canonical AB word. This is enough for an upper
   bound on the AB minimum even before $k^*=0$ is proved.

3. **Analytic minimizing-root theorem.**  
   Prove the root description, likely alongside the $A2$ trough-root work in the
   AB proof. This would turn the fast canonical computation into an exact AB
   minimum formula.

4. **Denominator control by continued fractions and Baker-type bounds.**  
   Use classical approximation theory to control the $D$ factor and identify the
   only lengths at which a running maximum could plausibly occur.

The baseline value

```math
\rho_{\mathrm{abs\,min}}(u)=3^u-2^u
```

is useful for understanding the opposite clumped endpoint of a row, but it is a
lower bound and therefore is not itself a route to the upper bound needed for
cycle exclusion.

## Candidate Threshold

If the near-quadratic AB bound is proved with the observed scale, then solving

```math
\log_2 M(n,u(n)) = 68
```

places the candidate threshold near

```math
n^* \approx 3 \times 10^{10}.
```

This would complement the unconditional Simons--de Weger bound excluding
nontrivial positive integer cycles of length below $17{,}087{,}915$.
The conclusion remains conditional on H1 and on completing the AB-bound side of
the argument.
