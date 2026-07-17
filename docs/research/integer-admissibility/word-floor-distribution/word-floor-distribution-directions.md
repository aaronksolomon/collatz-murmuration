# Word-Floor Distribution — Current Directions

Date: 2026-07-16  
Status: active empirical-to-theorem IA thread

## 1. Objective

Construct a two-sided decomposition of a positive-denominator row:

```math
\text{easy low-floor bulk}
\quad\cup\quad
\text{classified high-floor tail}.
```

For the bulk, seek deterministic structural classes whose floor is below a
symbolic basin cutoff $X$.  For the tail, prove localization into sparse
bridge, finite-shell, interval-token, or other families that can be handed to
the constrained-$\rho$ arithmetic program.

The empirical motivation is a stable $C/n$ scale in the median and upper
quantiles of saved integer-supplied windows.  This is not yet a theorem or a
cycle-word population statement.

## 2. Existing exact algebraic interface

R35–R36 of the constrained-$\rho$ results provide an immediate bulk
coordinate.  Put

```math
Q_2(L)=\sum_{p=0}^{u-1}2^{-L_p}.
```

With $\pi_i(p)$ the Green-column probability weights, R35 gives the exact
mixture identity

```math
\frac{y_i}{\alpha_i}
=
\sum_p2^{-L_p}\pi_i(p).
```

At the canonical mechanical trough, $L_0=0$ and $\alpha_0=m_A$, so R36 implies

```math
\boxed{
\frac{m(L)}{m_A}
\le
\sum_p2^{-L_p}\pi_0(p)
<
\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}Q_2(L).
}
```

Near criticality, $S_u(\Lambda)\sim u\asymp n$.  Consequently any class with
$Q_2(L)\le K$ has a proved $O(K/n)$ floor-ratio ceiling.  This derivation must
be promoted to the constrained-$\rho$ results and theory index only after a
formal notation and hypothesis audit; it is recorded here as the first exact
theorem target rather than silently treated as established.

Singletons occupy the opposite endpoint: for $L=e_p$, almost every bridge
height is zero and $Q_2(L)=\Theta(u)$.  Thus $Q_2$ separates the proposed
low-floor bulk from the sparse near-AB tail in the correct direction.

## 3. Empirical ladder

### Stage E1 — Uniform fixed-row baseline

For declared near-critical rows, sample uniformly from all fixed-weight words
and record:

- $r(w)=m(w)/m_A$ and $nr(w)$;
- quantiles with Dvoretzky–Kiefer–Wolfowitz confidence bands;
- $Q_2(L)$, maximum bridge height, and maximum-root multiplicity;
- complete sample metadata and compact word encodings.

Fit $C/n$, $C/n^p$, and $Ce^{-cn}$ only after plotting raw quantiles and
holding out rows.  The primary question is whether $Q_2(L)$ is tight and
whether it explains the scale of $nr(w)$.

### Stage E2 — Integer-supply comparison

Repeat the same fields on a single declared integer-supply sampler with fixed
return-quality, start-scale, seed, and search-budget conventions.  Compare
uniform and supplied cohorts on the same rows.  Do not combine negative-return
and positive-return rows in one fitted envelope.

### Stage E3 — Upper-tail resolution

Estimate $q_{0.99}$ and higher quantiles with declared uncertainty, then use
importance sampling or structural stratification for the tail.  Sample maxima
are diagnostics only.  Every tail search must report effective sample size and
show how the observed maximum changes with budget.

## 4. Theorem ladder

1. **Dyadic-mass ceiling.** Prove the displayed $Q_2$ floor inequality from
   R35–R36 with exact root conventions.
2. **Easy bulk classes.** Express $Q_2(L)\le K$ through finite low-level counts
   $N_h(L)=|\{p:L_p<h\}|$ and prove basin discharge wherever the resulting
   ceiling satisfies $m_A r<X$.
3. **High-floor localization.** Prove that $r(w)>C/n$ forces large low-height
   mass and then localization into a bounded AB/RLL shell or a controlled
   laminar-token family.
4. **Finite-shell envelopes.** Reuse the proved H2 result, extend to H4 only
   when the localization theorem identifies it as necessary, and quantify
   accumulated deficit by shell.
5. **Tail handoff.** Map the remaining singleton, interval, and bounded-rank
   families into the constrained-$\rho$ residue/contact program.

RLL is supporting infrastructure for Steps 3–4.  A full global local-ladder
theorem is not required before proving useful bulk ceilings.

## 5. Basin logic

For every proposed ceiling $r(w)\le f(n,u)$, the actual discharge condition is

```math
m_A(n,u)f(n,u)<X.
```

The program will tabulate this product on the continued-fraction and
semiconvergent catalog.  A $C/n$ theorem may discharge a very large domain and
still leave an asymptotic Diophantine tail; an exponential ceiling would be
stronger but is not inferred from the current heterogeneous supplied-window
maxima.
