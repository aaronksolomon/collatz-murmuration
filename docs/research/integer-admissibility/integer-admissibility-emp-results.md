# Integer-Admissibility Empirical Results

Date: 2026-07-17
Status: active reviewed empirical results

This file contains only broad integer-admissibility findings that satisfy the
repository empirical-results standard. Local workspace findings remain in
their own `<workspace-folder-name>-emp-results.md` files.

## IA-ER1 — Canonical-root shadow–AB displacement census

**Class: exact census.**

For a fixed row $(n,u)$ and cap $B$, define the exact low-entry population

```math
\Omega_{n,u;B}
=
\left\{x:1\leq x<2^B,
\ \sum_{j=0}^{n-1}w_j(x)=u\right\},
```

where $w(x)$ is the first $n$ shortcut-Collatz parity bits of $x$. For suffix
stop $n-C$, define

```math
P_t=\frac{3^{s_t}}{2^t},
\qquad
s_t=\sum_{k=B}^{B+t-1}w_k,
\qquad
M_{B,C}(w)=
\left\{B+t:P_t=\min_{0\leq s\leq n-C-B}P_s\right\}.
```

Let $A(n,u)$ be the active-well set of the canonically rooted AB profile. The
**shadow-minimum cyclic position** and **shadow-to-AB cyclic distance** are

```math
\theta_{\mathrm{sh}}(w)=\frac{\min M_{B,C}(w)}n,
```

```math
d_{\mathrm{sh},A}(w)=\frac1n
\min_{j\in M_{B,C}(w),\,a\in A(n,u)}
d_{\mathbb Z/n\mathbb Z}(j,a).
```

For a declared cohort $G\subseteq\Omega_{n,u;B}$, define the exact
finite-population **shadow–AB cyclic displacement profile**

```math
F_{n,u;B,C,G}(\delta)
=
\frac1{|G|}
\#\left\{x\in G:d_{\mathrm{sh},A}(w(x))<\delta\right\}.
```

Its named location and lower-edge statistics are the **median displacement**
and **minimum displacement**

```math
\Delta_{0.50}(n,u;B,C,G)
=
\operatorname{med}_{x\in G}d_{\mathrm{sh},A}(w(x)),
\qquad
\Delta_{\min}(n,u;B,C,G)
=
\min_{x\in G}d_{\mathrm{sh},A}(w(x)).
```

The full cohort is $G=\Omega_{n,u;B}$. The low-fluctuation cohort is selected
deterministically by

```math
\sigma_{\text{arc}}(w)
=
\max_{I\subseteq[B,n-C):\,|I|\geq L_{\min}}
\frac{\left||w_I|_1-(u/n)|I|\right|}{\sqrt{|I|}}
\leq1.2,
```

with $L_{\min}=12,16,24$ for $n=89,145,233$, respectively. The median is the
ordinary finite-list median; for even $|G|$ it is the mean of the two central
values. All threshold events use the displayed strict inequality.

## Exact census values

| Row; $B,C$ | Cohort $G$ | $|G|$ | $a/n$ | median $\theta_{\mathrm{sh}}$ | $\Delta_{0.50}$ | $\Delta_{\min}$ | $F(0.05)$ | $F(0.10)$ | $F(0.15)$ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $(89,56)$; 20,16 | all | 3065 | 0.326 | 0.528 | 0.202 | 0.000 | 527/3065 | 895/3065 | 1295/3065 |
| $(89,56)$; 20,16 | $\sigma_{\text{arc}}\leq1.2$ | 2358 | 0.326 | 0.528 | 0.202 | 0.000 | 316/2358 | 598/2358 | 944/2358 |
| $(145,91)$; 20,24 | all | 191 | 0.662 | 0.366 | 0.297 | 0.000 | 25/191 | 41/191 | 61/191 |
| $(145,91)$; 20,24 | $\sigma_{\text{arc}}\leq1.2$ | 113 | 0.662 | 0.366 | 0.297 | 0.007 | 8/113 | 21/113 | 35/113 |
| $(233,147)$; 22,32 | all | 4 | 0.369 | 0.655 | 0.285 | 0.275 | 0/4 | 0/4 | 0/4 |
| $(233,147)$; 22,32 | $\sigma_{\text{arc}}\leq1.2$ | 1 | 0.369 | 0.854 | 0.485 | 0.485 | 0/1 | 0/1 | 0/1 |
| $(233,147)$; 23,32 | all | 13 | 0.369 | 0.657 | 0.288 | 0.086 | 0/13 | 1/13 | 1/13 |
| $(233,147)$; 23,32 | $\sigma_{\text{arc}}\leq1.2$ | 5 | 0.369 | 0.824 | 0.455 | 0.086 | 0/5 | 1/5 | 1/5 |
| $(233,147)$; 24,32 | all | 62 | 0.369 | 0.813 | 0.444 | 0.082 | 0/62 | 3/62 | 4/62 |
| $(233,147)$; 24,32 | $\sigma_{\text{arc}}\leq1.2$ | 27 | 0.369 | 0.828 | 0.459 | 0.082 | 0/27 | 3/27 | 3/27 |
| $(233,147)$; 25,32 | all | 189 | 0.369 | 0.768 | 0.399 | 0.009 | 9/189 | 23/189 | 40/189 |
| $(233,147)$; 25,32 | $\sigma_{\text{arc}}\leq1.2$ | 92 | 0.369 | 0.745 | 0.376 | 0.009 | 6/92 | 20/92 | 30/92 |

The principal selected-panel result is therefore

```math
(n,u;B,C)=(233,147;24,32),
\qquad
G=\Omega_{233,147;24}:\quad
|G|=62,\quad
\Delta_{0.50}=0.444206\ldots,\quad
F(0.10)=3/62,\quad F(0.15)=4/62,
```

```math
G=\{\sigma_{\text{arc}}\leq1.2\}:\quad
|G|=27,\quad
\Delta_{0.50}=0.459227\ldots,\quad
\Delta_{\min}=0.081545\ldots,\quad F(0.15)=3/27.
```

These are exact descriptive values of the declared finite populations. There
is no random sampling, iid model, confidence interval, $p$-value, or
large-$n$ inference. The $\sigma_{\text{arc}}$ cohort is a post-declared
deterministic structural slice, not a probabilistic conditioning model.

The selected $(233,147),B=24$ displacement is confirmed and substantial; its
low-fluctuation subset has minimum distance $0.0815\ldots$. The specific
locations and a common positive lower bound do not transfer across the
declared domains: the nearby $B=25$ cohort has different medians, the two
smaller rows have different AB well positions, and the complete panels include
zero- and near-separation witnesses. The result supports a panel-dependent
cyclic-position separation phenomenon. It does **not yet** support:

```math
\theta_{\mathrm{sh}}=\operatorname{frac}(\log_2P_t),
```

a uniform positive separation, a root-free phase law, an AB-well-width
comparison, or a transfer from the suffix-shadow minimum to the cyclic-profile
minimum.

### Method and reproduction

The canonical enumerator scans $1\leq x<2^B$ directly, generates the first
$n$ shortcut bits with early one-count pruning, retains exactly the starts in
$\Omega_{n,u;B}$, computes $P_t$ and $M_{B,C}$ by exact rational arithmetic,
constructs the AB active wells from exact cyclic fixed-point coordinates, and
then evaluates $d_{\mathrm{sh},A}$ and $\sigma_{\text{arc}}$. Floating-point
operations enter only in the displayed square-root normalization for
$\sigma_{\text{arc}}$ and decimal serialization; the multiplier minima, AB
wells, accepted population, and distance numerators are exact integers or
rationals.

- reviewed summary:
  [`../../../data/ia_shadow_ab_displacement_profile_20260717.csv`](../../../data/ia_shadow_ab_displacement_profile_20260717.csv)
- reviewed selected-panel records:
  [`../../../data/ia_shadow_ab_displacement_row233_147_B24_20260717.csv`](../../../data/ia_shadow_ab_displacement_row233_147_B24_20260717.csv)
- canonical enumeration tool: `tools/enumerate_shadow_ab_displacement.py`
- deterministic promotion tool: `tools/promote_shadow_ab_displacement_data.py`
- focused tests: `tests/test_enumerate_shadow_ab_displacement.py`
- promotion tests: `tests/test_promote_shadow_ab_displacement_data.py`
- detached rerun script:
  `working_data/run_shadow_ab_displacement_profile_20260717.zsh`
- run protocol: detached `screen` session; append-only accepted-row and
  progress checkpoint; progress every `250,000` starts; final summary emitted
  only after all six panels complete
- promotion command:

```text
uv run python tools/promote_shadow_ab_displacement_data.py \
  --checkpoint working_data/integer_itinerary/shadow_ab_displacement_profile_direct_20260717.jsonl \
  --summary working_data/integer_itinerary/shadow_ab_displacement_profile_direct_20260717.csv \
  --summary-output data/ia_shadow_ab_displacement_profile_20260717.csv \
  --selected-output data/ia_shadow_ab_displacement_row233_147_B24_20260717.csv
```

- public explanation:
  [`../../explanations/integer-admissibility-explainer.md#section-8`](../../explanations/integer-admissibility-explainer.md#section-8)
- boundary: six exact finite cap panels under one canonical root and declared
  truncated suffixes; no asymptotic, cross-root, or cycle-word claim.
