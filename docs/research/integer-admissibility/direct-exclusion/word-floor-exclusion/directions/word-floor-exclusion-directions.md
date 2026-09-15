# Word-Floor Exclusion — Current Directions

Date: 2026-07-17
Status: closed as a standalone floor-exclusion route; arithmetic handoff only

Active append-only ledger:
[`word-floor-exclusion-work.md`](../work/word-floor-exclusion-work.md).

## 1. Program conclusion

The standalone objective is closed negatively in the terminal critical rows.
AB-normalized floor loss remains useful for describing word populations and
for intermediate finite-basin discharge, but it cannot be the final IA
obstruction. WFE-W7 proves that the exact fixed-row minimum already has relative
scale $\Theta(1/n)$, so no nonempty class can gain the additional critical-row
factor needed for uniform basin entry. E4 also falsifies the first uniform
Mahler-size continuation of the two-Knight-interval arithmetic handoff.

The residue evidence gives a separate negative boundary. Repository-wide ER1
assigns zero the same approximate occupancy probability as any other residue,

```math
1-\exp\!\left(-\frac{\binom{n}{u}}D\right).
```

Raw $\rho\bmod D$ statistics therefore show no special zero-residue
fingerprint or deterministic row discriminator. This does not make
divisibility weak: the same null law predicts zero hits to be sparse whenever
$\binom{n}{u}/D\ll1$. A proof must replace that heuristic with exact
nonattainment on a structured class.

Divisibility is therefore a necessary endpoint but not presently a tractable
standalone conditioning coordinate. Conditioning on $D\mid\rho$ asks for the
zero fiber itself, while the aggregate null law gives no structural
description of that fiber. It becomes usable only after another mechanism
compresses or localizes the condition, as in a sparse resultant, geometric
cofactor, cylinder restriction, or return-structure theorem. This is a
current-method boundary, not an impossibility theorem.

The surviving program is an exact-return handoff:

1. near-AB/high-return words require a structured modular, resultant,
   divisibility, or cylinder incompatibility;
2. words structurally far from AB require a deterministic return-loss theorem
   strong enough to prevent exact closure.

The distinction is forced by the parity-cylinder geometry. A finite parity
word is realized by an integer residue class modulo $2^n$, so the existence of
many integer trajectories traversing that word is not evidence for cyclic
closure and cannot itself exclude the word. For $D>0$, the cyclic word defines
a positive rational fixed profile; becoming an integer cycle additionally
requires exact closure in its integer cylinder. The obstruction must therefore
act on return, not merely on finite traversal.

This is the present research classification, not a proved exhaustive
dichotomy. Reopen the word-class ladder only when a new arithmetic or return
interface can consume the classification.

## 2. Closed objective and retained structural record

Classify the largest word families possible using Archimedean floor,
canonical-bridge, and word-structure arguments, including the dyadic-mass and
RLL mechanisms. Concretely, construct a two-sided decomposition of a
positive-denominator row:

```math
\text{easy low-floor bulk}
\quad\cup\quad
\text{classified high-floor tail}.
```

For the bulk, seek sharp deterministic constants at the attainable $1/n$
scale, where $\varepsilon=n-u\log_2 3$, and identify exactly how far those
constants extend basin discharge inside the Layer 0 survivor strip. Beyond
the exact clumped-floor basin cutoff, seek a classification useful
independently of basin entry. For the tail, prove
localization into sparse bridge, finite-shell, interval-token, or other
families that can be handed to the constrained-$\rho$ arithmetic program.

The empirical motivation is a stable $C/n$ scale in the median and upper
quantiles of both uniform fixed-row samples and saved integer-supplied
windows. This is a structural population law, not a cycle-word population
statement. It can still add class-specific basin discharge inside the Layer 0
survivor strip: $C/n$ works while $\varepsilon$ exceeds a constant multiple of
$2^{-71}$. In the terminal ultra-critical tail,
$m_A=\Theta(u/\varepsilon)$ would require $O(\varepsilon/n)$ relative decay, but
WFE-W7 proves that the fixed-row minimum itself is only $\Theta(1/n)$. No
nonempty word class can supply the extra factor there.

## 3. Existing exact algebraic interface

CRF-R35–CRF-R36 of the constrained-$\rho$ results provide an immediate bulk
coordinate.  The formal audit is now complete as WFE-W1 in the
[`word-floor exclusion results`](../results/word-floor-exclusion-results.md). Put

```math
Q_2(L)=\sum_{p=0}^{u-1}2^{-L_p}.
```

With $\pi_i(p)$ the Green-column probability weights, CRF-R35 gives the exact
mixture identity

```math
\frac{y_i}{\alpha_i}
=
\sum_p2^{-L_p}\pi_i(p).
```

At the canonical mechanical trough, $L_0=0$ and $\alpha_0=m_A$, so CRF-R36 implies

```math
\boxed{
\frac{m(L)}{m_A}
\le
\sum_p2^{-L_p}\pi_0(p)
<
\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}Q_2(L).
}
```

WFE-W8 now identifies the canonical-root measure exactly as
$\pi_0(t)=\omega_t/M_{u,z}$ and sharpens the convenient row bound. Any class
with $Q_2(L)\le K$ has

```math
\frac{m(L)}{m_A}<\frac{4\Lambda_{n,u}}nK.
```

WFE-W2 gives the cardinal conversion
$Q_2(L)=\sum_{h\ge1}2^{-h}N_h(L)$, while WFE-W9 gives its exact weighted analogue
in the actual Green measure. WFE-W10 also proves $Q_2(L)<4k$ for cyclic one-run
count $k$, making the block and bridge-mass coordinates directly comparable.

Singletons occupy the opposite endpoint: for $L=e_p$, almost every bridge
height is zero and $Q_2(L)=\Theta(u)$.  Thus $Q_2$ separates the proposed
low-floor bulk from the sparse near-AB tail in the correct direction.

## 4. Deferred empirical ladder

The stages below are retained as a reproducibility and optional pure-structure
program. They are not current cycle-facing priorities after the conclusion in
Section 1.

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

## 5. Deferred theorem ladder

1. **Dyadic-mass ceiling.** Apply proved WFE-W1–WFE-W2 to concrete deterministic
   bridge classes, sharpen their $1/n$ constants, and tabulate the exact
   interval of $\varepsilon$ on which those constants imply basin entry.
2. **Easy bulk classes.** Bound $Q_2(L)$ through finite low-level counts
   $N_h(L)=|\{p:L_p<h\}|$. WFE-W6 closes the class with boundedly many contacts
   below $\lceil\log_2u\rceil+s$ at the $C/n$ relative scale. WFE-W7 rules out an
   additional asymptotic factor $\varepsilon$ for any nonempty class, so beyond
   the clumped-floor cutoff the task is classification for a non-basin
   obstruction.
3. **Growing block count.** Use WFE-W5 to discharge all sublinear-block families
   allowed by the basin product, then seek bridge/discrepancy control in the
   linear-block regime.
4. **High-floor localization.** Prove that $r(w)>C/n$ forces large low-height
   mass and then localization into a bounded AB/RLL shell or a controlled
   laminar-token family.
5. **Finite-shell envelopes.** Reuse the proved H2 result, extend to H4 only
   when the localization theorem identifies it as necessary, and quantify
   accumulated deficit by shell.
6. **Tail handoff.** Singletons are now completely excluded by constrained-
   $\rho$ CRF-R45. Map the remaining interval and higher-rank families into the
   CRF-R46 noncoprime cofactor gate or CRF-R47 coprime Laurent-polynomial coordinate.

RLL is supporting infrastructure for Steps 3–4.  A full global local-ladder
theorem is not required before proving useful bulk ceilings.

## 6. Basin logic

For every proposed ceiling $r(w)\le f(n,u)$, the actual discharge condition is

```math
m_A(n,u)f(n,u)<X.
```

Put $X=2^{71}$. Layer 0 discharges every row with
$\varepsilon>(n-u)/X$ using the AB envelope. Inside the remaining strip, the
proved bound $m_A\le u/[3(\log 2)\varepsilon]$ shows that a class ceiling $C/n$
still enters the basin whenever
$\varepsilon>C/[3(\log 2)X]$. Thus $C/n$ genuinely enlarges the discharged
domain, but it leaves a terminal tail. WFE-W7 identifies the exact fixed-row
minimum

```math
m_{\min}=\frac{1-(2/3)^u}{2^\varepsilon-1},
```

and $m_{\min}/m_A=\Theta(1/n)$ near criticality. Once
$m_{\min}\ge X$, no word can enter the fixed basin by floor loss, and the
formally needed $O(\varepsilon/n)$ relative scale is unattainable by any nonempty
class. All remaining classification must feed an obstruction that does not
rely on absolute basin entry.

## 7. Implementation note for higher scales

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
