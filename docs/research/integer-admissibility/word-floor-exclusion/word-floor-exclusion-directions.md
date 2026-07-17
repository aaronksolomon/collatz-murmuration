# Word-Floor Exclusion — Current Directions

Date: 2026-07-16  
Status: active empirical-to-theorem IA thread

Active append-only ledger:
[`word-floor-exclusion-work.md`](./word-floor-exclusion-work.md).

## 1. Objective

Exclude the largest word classes possible using purely Archimedean floor,
basin, and word-structure arguments, including the dyadic-mass and RLL
mechanisms. Concretely, construct a two-sided decomposition of a
positive-denominator row:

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
coordinate.  The formal audit is now complete as W1 in the
[`word-floor exclusion results`](./word-floor-exclusion-results.md). Put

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

Since $S_u(\Lambda)>u$ and $n\le2u$ in the AB strip, any class with
$Q_2(L)\le K$ has the proved ceiling
$m(L)/m_A<8\Lambda_{n,u}K/n$.  W2 also gives the exact conversion
$Q_2(L)=\sum_{h\ge1}2^{-h}N_h(L)$.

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

1. **Dyadic-mass ceiling.** Apply proved W1–W2 to concrete deterministic
   bridge classes and tabulate their basin predicates.
2. **Easy bulk classes.** Bound $Q_2(L)$ through finite low-level counts
   $N_h(L)=|\{p:L_p<h\}|$ and prove basin discharge wherever the resulting
   ceiling satisfies $m_A r<X$. W6 now closes the class with boundedly many
   contacts below $\lceil\log_2u\rceil+s$; the next step classifies its
   many-contact complement.
3. **Growing block count.** Use W5 to discharge all sublinear-block families
   allowed by the basin product, then seek bridge/discrepancy control in the
   linear-block regime.
4. **High-floor localization.** Prove that $r(w)>C/n$ forces large low-height
   mass and then localization into a bounded AB/RLL shell or a controlled
   laminar-token family.
5. **Finite-shell envelopes.** Reuse the proved H2 result, extend to H4 only
   when the localization theorem identifies it as necessary, and quantify
   accumulated deficit by shell.
6. **Tail handoff.** Map the remaining singleton, interval, and bounded-rank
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

## 6. Implementation note for higher scales

Exact word-floor evaluation must inspect every bit, so the optimal target is
$O(n)$ time with packed $O(n/8)$ word storage and $O(1)$ working state.  The
current Python log engine is reliable through at least $n=10^7$ but uses
linear Python-summary memory.  If $n\ge10^8$ becomes scientifically necessary,
replace it with a compiled packed-bit streaming kernel that keeps a log or
scaled mantissa/exponent coordinate; an ordinary unscaled double recurrence
already overflows on random near-critical words at $n=10^7$.  Parallelize
across independent words, retain per-word closure-error audits, and pair the
kernel with a memory-efficient exactly uniform fixed-weight sampler.  CPU
process/SIMD parallelism is the first target; GPU work is not justified before
that path is exhausted.
