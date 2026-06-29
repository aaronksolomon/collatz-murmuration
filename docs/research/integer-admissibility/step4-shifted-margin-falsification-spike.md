# Step 4 Shifted-Margin Falsification Spike

Date: 2026-06-17

Purpose: formulate algebraic hypotheses for the shifted-margin Step 4 lemma
and prioritize attempts to falsify them.  This is not a data log.  It is a
proof-spike note for deciding which theorem statement is actually plausible.

Parent outline:

- `integer-admissibility-proof-outline.md`

Detailed provenance:

- `step3-centered-envelope-working-log.md`

## Current Object

Fix a near-critical positive-denominator row $(n,u)$, a cap $B$, a suffix stop
$N=n-C$, and $J=[B,N)$.  On a zero-address integer-itinerary suffix,

```math
X_{B+t}=Y_t(X_B)=P_tX_B+H_t,\qquad 0\le t<N-B.
```

For floor gate $f$ and suffix upper gate $M$, define

```math
I_s(f,M)
=
\left\{
X:f m_A\le\min_{j\in J}Y_j(X)\le M m_A
\right\}.
```

The shifted margin is

```math
\mu_s(X;f)
=
\max_{j\in J}
\left[
f+\frac{h_A(j)}{m_A}
-
\frac{Y_j(X)}{m_A}
\right].
```

The strong Step 4 candidate is:

```math
\inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta
```

for fixed $f,M,\eta>0$ after a finite row front.

This is equivalent to a one-dimensional shifted-line cover: for every
$X\in I_s(f,M)$, some suffix coordinate $j$ satisfies

```math
Y_j(X)\le f m_A+h_A(j)-\eta m_A.
```

## Candidate Hypothesis Classes

The phrase "dangerous forced suffix" should be split into explicit layers.

### H0: Row Regime

Rows satisfy:

```math
n\to\infty,\qquad u/n\to\alpha,\qquad 2^n-3^u>0,
```

with $\alpha$ in the fixed near-critical window used by the AB minimax /
Green work.  Small rows are not a theorem target; they are only tooling
checks or finite-front exceptions.

### H1: Zero-Address Integer-Itinerary Suffix

The high triangular address is zero on $J$:

```math
\ell_j=0\qquad(B\le j<N).
```

Equivalently, the triangular quotient follows the ordinary accelerated
branches:

```math
q_{j+1}=C_{w_j}(q_j).
```

This hypothesis is exact once low entry is known; it is not the Step 4 debt.

### H2: Long-Suffix Quotient Rigidity

For suffix length $L=N-B$, the suffix fixes

```math
q_B\equiv r_2(s)\pmod{2^L}.
```

If $q_B<2^L$, then $q_B=r_2(s)$.  A sufficient current growth condition is
$L>2B$.

This removes fake quotient freedom but not fake continuum freedom in
$X_B-q_B$.

### H3: Dangerous Floor/Band

The global AB-centered dangerous cell supplies the lower gate:

```math
m(w)\ge f m_A.
```

The Step 4 interval statement also needs an upper suffix-band gate:

```math
\min_{j\in J}Y_j(X_B)\le M m_A.
```

This is a real debt.  It may follow from suffix contact, low-entry closure,
or a separate active-well-in-suffix theorem.  If it fails asymptotically, the
continuum $I_s(f,M)$ theorem is not the right formulation.

### H4: Suffix Regularity

The empirical low-sigma gate should be replaced by a theorem-facing
regularity condition such as:

```math
\left|
\sum_{i=a}^{b-1}w_i-\alpha(b-a)
\right|
\le \sigma\sqrt{b-a}
```

for all arcs of length above a fixed threshold inside $J$, or by a weaker
regularity condition implied by the cycle-to-dangerous-cell reduction.

This hypothesis is suspect until it is tied to Lemmas 1 and 2.

### H5: Admissible Amplitude

The strongest continuum version treats $X$ as any real point in $I_s(f,M)$.
A weaker and possibly more accurate version only treats amplitudes generated
by low-address prefixes:

```math
\mathcal A_B(s)
=
\{X_B-q_B:\text{valid low-address prefix attached to }s\}.
```

The discrete version tests

```math
\inf_{X\in (q_B+\mathcal A_B(s))\cap I_s(f,M)}\mu_s(X;f)\ge\eta.
```

This distinction matters because the suffix lower hull may include fake
continuum amplitudes that no low-address prefix can produce.

## Lemma 5 Variants To Falsify

### Version A: Strong Continuum Lemma

Hypotheses: H0, H1, H2, H3, H4, with $I_s(f,M)$ nonempty.

Conclusion:

```math
\inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta.
```

This is the cleanest theorem if true.

Falsifier: construct a balanced zero-address suffix satisfying H1/H2/H4 and
a point $X\in I_s(f,M)$ with $\mu_s(X;f)\le0$ or with margins tending to
zero along a row sequence.

### Version B: Discrete-Amplitude Lemma

Hypotheses: H0, H1, H2, H3, H4, plus $X_B-q_B\in\mathcal A_B(s)$.

Conclusion:

```math
\inf_{X\in (q_B+\mathcal A_B(s))\cap I_s(f,M)}\mu_s(X;f)\ge\eta.
```

This is less elegant but may be the correct integer-admissibility statement.

Falsifier: construct actual low-address completions whose generated entrance
amplitudes lie in the bad shifted-hull interval.

### Version C: Two-Case Band Lemma

Hypotheses: H0, H1, H2, H4, plus a split by actual suffix minimum.

Case 1:

```math
f m_A\le\min_JY_j(X_B)\le M_0m_A.
```

Use the narrow continuum shifted-margin bound.

Case 2:

```math
M_0m_A<\min_JY_j(X_B)\le M_1m_A.
```

Use an outside-suffix active-well or closure-amplitude lemma instead of asking
the same suffix lower hull to cover every broad-band continuum point.

Falsifier: find actual dangerous records in the tail band whose shifted
margin is small and whose active well/closure amplitude does not provide a
separate obstruction.

## Best Falsification Order

1. **Try to break Version A algebraically.**  Ignore generated starts.  Search
   for suffix words satisfying row density and arc-discrepancy hypotheses
   whose shifted-line envelope has small or negative infimum on $I_s(f,M)$.
   This tests the clean theorem statement directly.
2. **If Version A breaks, inspect whether the bad $X$ is a fake continuum
   amplitude.**  Compute the interval of bad amplitudes and ask whether it can
   intersect $q_B+\mathcal A_B(s)$ under low-address prefix constraints.
3. **If bad amplitudes are fake, formulate Version B.**  The proof should use
   suffix congruence $q_B=r_2(s)$ plus prefix denominator/closure constraints,
   not broad empirical scans.
4. **If bad amplitudes are real, try Version C.**  Split by suffix-minimum
   band and prove a separate outside-suffix active-well obstruction.
5. **If Version C also breaks on actual dangerous amplitudes, abandon the
   shifted-margin route as the main Step 4 engine and return to the older
   scale-transfer route.

## Algebraic Falsifier Targets

A counterexample to the strong version should have all of:

- long suffix length $L=N-B$ with $L>2B$;
- row density near the target $\alpha$;
- bounded arc discrepancy in the chosen H4 sense;
- nonempty $I_s(f,M)$;
- shifted envelope minimum

  ```math
  \inf_{X\in I_s(f,M)}\mu_s(X;f)
  ```

  small compared with the desired fixed $\eta$;
- no obvious small-row/front explanation.

The likely failure mechanisms are:

1. **AB-ridge drought.**  The suffix lower hull avoids coordinates where
   $h_A(j)$ is large.
2. **Wide-band failure.**  The lower bound is true near suffix contact but
   false over a broad continuum $I_s(f,M)$.
3. **Fake-amplitude failure.**  The bad interval exists in real $X$ but is not
   generated by low-address prefix amplitudes.
4. **Regularity mismatch.**  Low sigma is not the right algebraic regularity
   condition; the true dangerous class needs a stronger or different suffix
   constraint.
5. **Row-regime failure.**  The statement needs a stricter asymptotic window
   than the current near-critical row language.

## Current Assessment

The strongest immediate spike is Version A.  It is clean, falsifiable, and
does not require more low-entry enumeration.  If it survives adversarial
suffix construction under H0/H1/H2/H4, then the next proof work should focus
on the convex-envelope geometry of AB ridge heights against suffix affine
slopes.  If it fails, the failure classification above tells us whether to
move to discrete amplitudes, a two-case band statement, or a different Step 4
engine.
