# Selector-Phase Empirical Results

Date: 2026-07-18
Status: active reviewed empirical results

This file contains the selector-phase findings that satisfy the repository
empirical-results standard.

## SP-ER1 — Canonical-root shadow–AB displacement census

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

| Row; $B,C$ | Cohort $G$ | $\lvert G\rvert$ | $a/n$ | median $\theta_{\mathrm{sh}}$ | $\Delta_{0.50}$ | $\Delta_{\min}$ | $F(0.05)$ | $F(0.10)$ | $F(0.15)$ |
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
  [`../../../../data/ia_shadow_ab_displacement_profile_20260717.csv`](../../../../../../data/ia_shadow_ab_displacement_profile_20260717.csv)
- reviewed selected-panel records:
  [`../../../../data/ia_shadow_ab_displacement_row233_147_B24_20260717.csv`](../../../../../../data/ia_shadow_ab_displacement_row233_147_B24_20260717.csv)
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
  [`../../../explanations/integer-admissibility-explainer.md#section-8`](../../../../../explanations/integer-admissibility-explainer.md#section-8)
- boundary: six exact finite cap panels under one canonical root and declared
  truncated suffixes; no asymptotic, cross-root, or cycle-word claim.

## SP-ER2 — Historical v4 selector-phase attrition profile

**Class: exact finite panels plus explicitly labeled adversarial and sampled
controls.**

This result preserves the main empirical content of the frozen selector-phase
v4 round. The panels are heterogeneous and are not pooled into a survival
probability. Historical $H_p$ terminology is translated as the
harmful-middle/active-interval gate $\mathcal M_p$.

### Exact low-entry supply and theorem-gate starvation

The core exact cap enumerations give:

| Row | Cap | Starts | Exact low-entry matches | Rate |
|---|---:|---:|---:|---:|
| $(89,56)$ | 22 | `4,194,303` | `14,895` | $3.55\times10^{-3}$ |
| $(145,91)$ | 20 | `1,048,575` | `191` | $1.82\times10^{-4}$ |
| $(233,147)$ | 24 | `16,777,215` | `62` | $3.70\times10^{-6}$ |
| $(377,237)$ | 24 | `16,777,215` | `0` | zero on the exact cap |
| $(377,237)$ | 28 | `268,435,455` | `18` | $6.71\times10^{-8}$ |

The first three panels contain `15,148` exact low-entry records. Of these,
`12,966` pass the floor gate $m/m_A\ge0.15$, but `0/15,148` satisfy
$nG_A^-\le10$, and hence `0/15,148` satisfy both gates. The observed defect
profile is

```math
nG_A^-:quad
86.18/142.26/163.82/244.22/458.61
```

at minimum/median/90th/99th percentile/maximum. Thus the nearest observed
record still misses the declared centered gate by a factor about `8.6`.
At row $(377,237)$, the 18 cap-28 low-entry matches all fail the tested return-
quality gates and have top floor only `0.095089`.

### Word-first reversal and nearest misses

H2 one-swap fronts deliberately populate the formal centered band:

| Row | Generated | Formal hard | Singleton low-prefix hits |
|---|---:|---:|---:|
| $(89,56)$ | `1,849` | `145` | `0` |
| $(145,91)$ | `4,915` | `179` | `0` |
| $(233,147)$ | `12,643` | `406` | `0` |

Structured depth-1 neighborhoods retain `454`, `323`, and `465` formal-hard
records, again with zero singleton hits. Their nearest low-prefix misses are
`66.794`, `122.72`, and `208.92` bits. A row-89 cyclic-root control scores
`22,188` roots, retains `149` formal-hard records, and has zero hits with best
miss `66.919` bits.

These long-suffix zero counts are compatible with the uniform low-window null,
whose expected counts are tiny. A short-suffix random control with expected
count `4.88` observes `2` low-window hits, though still no singleton equality.
Thus the long-suffix no-hit counts calibrate rarity and margin; by themselves
they do not prove special dyadic avoidance.

### Active intervals and harmful-middle scarcity

On the H2 active-interval fronts:

```math
(89,56): 1452\text{ nonempty intervals}, 0\text{ progression hits},
```

```math
(145,91): 3448\text{ nonempty intervals}, 0\text{ progression hits}.
```

The nearest row-89 progression miss is `16.560` bits. Generated second
contacts are frequently dependent: `1053/1435` in row $(89,56)$ and
`3332/3447` in row $(145,91)$ have $\Xi=0$. This falsifies treating raw
second-contact existence as independent arithmetic compression.

The first-downcrossing control emits `582`, `2774`, and `6` nonempty intervals
from `22,264`, `108,674`, and `336` candidates, with zero low-prefix hits in
all three files. Every emitted interval misses on the same high side, but all
`3362` intervals fail the theorem scale gate. This identifies a stable control
geometry, not a theorem-facing exclusion.

### Adversarial and terminal-collapse controls

Adversarial cap-residue generation reaches formal hard records at larger rows:

| Row | Scored | Formal hard | Active cap cells | Hits | Best gap |
|---|---:|---:|---:|---:|---:|
| $(1024,646)$ | `385` | `2` | `39` | `0` | `23.3951` bits |
| $(4096,2584)$ | `225` | `2` | `6` | `0` | `23.3956` bits |

All `45/45` active cells pass the lifted cap-residue exclusion used by the
probe. These are selected adversarial panels, not exhaustive row populations.

Separately, the HSE residual set at suffix length `32` contains `172` records:
all are terminal-deficit-1; `160` have terminal absorbers and `12` have
positive ridge damage, leaving `0` shield-without-ridge records. At block
length `90`, all `8,916` tested records receive a block-positive certificate.
These are separate panels answering different questions. The length-90
certificates use cut-dependent cyclic partitions on only rows $(89,56)$,
$(145,91)$, and $(233,147)$; their maximum rowwise witness lengths are `33`,
`54`, and `79`, and all `8,916` records lie outside the coefficient window
used by the existing tool. Moreover, `7,338/8,916` lack the stronger naive
component certificate. This finite collapse was historically important, but
it proves neither a uniform length-90 bound nor a local finite-state closure
theorem.

### Low-address row-weight starvation

Exact hard-band address panels also show zero required-row-count hits:

| Row | Hard-band bit height | Population | Required-row hits |
|---|---:|---:|---:|
| $(485,306)$ | 17 | `4,457` | `0` |
| $(24727,15601)$ | 28 | `250,145` | `0` |
| $(125743,79335)$ | 33 | `1,241,899` | `0` |
| $(301994,190537)$ | 40 | sampled `200,000` | `0` |

The corresponding entropy thresholds grow from `24.3` to `15113` bits. This
is strong finite evidence that the low-address hard band undersupplies the
near-critical row weight, but the final row is sampled and no deterministic
row-uniform lower bound for $R(w)$ was proved.

### Interpretation boundary and provenance

The v4 round repeatedly found scarcity after intersecting low entry, centered
AB structure, row weight, and exact residue/interval gates. It also showed why
raw zero counts are insufficient: some are predicted by a tiny null window,
some control panels lie outside theorem scale, and adversarial generation can
reach formal-hard records even when broad enumeration cannot.

- frozen synthesis:
  [`proof-outline-v4.md`](../proofs/proof-outline-v4.md)
- crux ledger:
  [`lemma5-work/lemma5-crux-ledger.md`](../lemma5-work/work/lemma5-crux-ledger.md)
- centered-corridor summary:
  `working_data/l5_diagnostics/l5_centered_corridor_probe_20260619.md`
- terminal-collapse summary:
  `working_data/terminal_deficit/terminal_deficit1_cert_findings_20260625.md`
- exact row-377 records:
  `working_data/low_entry_mtail/low_entry_language_row377_237_B{24,28}_2026061{8,9}_records.csv`
- adversarial summaries:
  `working_data/l5_adversarial_cap/l5_adversarial_cap_residue_row{1024,4096}_B24_C8_20260620.md`
- detailed artifact catalog: `working_data/FOLDER_MAP.md`,
  `working_data/INDEX_DATA.md`, and `working_data/INDEX_REPORTS.md`
- boundary: declared exact, adversarial, or sampled panels only; no pooled
  rate, no universal selector theorem, and no restoration of the frozen v4
  proof architecture.
