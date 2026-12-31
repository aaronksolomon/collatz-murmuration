# Empirical Result Index

> **Reading edition.** Local run records and some checkers are unavailable. Inspect the remaining evidence before treating an observation as reproducible. [Evidence and availability](../release/availability.md)

Date: 2026-09-04
Status: active index of reviewed computational evidence

This index complements `theory-result-index.md`.  It contains empirical
findings only when their population, method, domain, uncertainty, provenance,
and interpretation boundary are explicit.

This index is intentionally selective. It contains only reviewed
computational findings that future theory agents are expected to need as
durable structural constraints. Exceptional exact certificates that discharge
a named closure-proof obligation or establish a novel major bound/exclusion
belong in the standard results file and theory result index instead.
Supporting computations remain in `working_data/` and the active work ledger.

New workspace-level promotions are governed by
[`results-file-standard.md`](./results-file-standard.md) and live in a file
named `<workspace-folder-name>-emp-results.md`. Routine probe-outcome summaries
remain in `working_data/` and the active work ledger. Some entries below predate this
file convention and retain their existing canonical synthesis link until that
workspace is deliberately migrated; the evidence threshold is unchanged.

## Evidence classes

| Label | Meaning |
|---|---|
| **Exact census** | Exhaustive enumeration on the stated finite domain, with exact arithmetic or independently checked tolerances. |
| **Reviewed sample** | Reproducible sampling design, seed and population definition, durable raw output, uncertainty or coverage statement, and reviewed compact summary. |
| **Legacy reviewed sample** | Valuable reproducible historical data whose design is heterogeneous or lacks one current standard; limitations are explicit. |
| **Exploratory** | Useful probe output not yet suitable for a canonical empirical claim. It is not indexed as a result. |

Promotion to `data/` is reserved for small reviewed summaries or regression
datasets.  Large records and logs remain in `working_data/` and are linked by
their result files.

## Canonical empirical objects

For a binary word $w$ of length $n$ and one-count $u$, put

```math
D=2^n-3^u>0,
\qquad
X_j(w)=\frac{\rho_j(w)}D,
\qquad
m(w)=\min_jX_j(w),
```

where $\rho_j$ is the affine translation numerator of the $j$th cyclic
rotation.  Let $m_A(n,u)$ be the proved AB-mechanical maximum of $m(w)$ on
the row.  Define

```math
r(w)=\frac{m(w)}{m_A(n,u)},
\qquad
C_p(n,u)=n\,r_p(n,u),
```

where $r_p$ is the population or cohort $p$-quantile stated in the result.
$C_p$ is the **row-scaled floor quantile**.  For a sample of size $N$, write

```math
\operatorname{DKW}_{1-\alpha}(N)
=
\sqrt{\frac{\log(2/\alpha)}{2N}}
```

for the named Dvoretzky--Kiefer--Wolfowitz uniform empirical-CDF bound used
below.  A simultaneous multi-row band states its Bonferroni adjustment
separately.

For a canonical bridge $L$, define the **dyadic floor proxy ratio**

```math
H_2(L)=\frac{u\,r(w(L))}{Q_2(L)},
\qquad
Q_2(L)=\sum_t2^{-L_t}.
```

For the legacy integer-cylinder program, choose the program's canonical
Haar/local weighted-minimum root $h(w)$.  For incoming depth $H$ and outgoing
depth $K$, define the **Haar-rooted two-sided cylinder**

```math
\mathcal C_{H,K}(w)
=
\bigl(w_{h-H}\cdots w_{h-1},\,
       w_h\cdots w_{h+K-1}\bigr).
```

For a cohort event $A$, its **integer-cylinder lift** is

```math
\Lambda_{H,K}(C;A)
=
\frac{
\Pr_{\mathrm{integer}}(\mathcal C_{H,K}=C\mid n,u,A)
}{
\Pr_{\mathrm{symbolic}}(\mathcal C_{H,K}=C\mid n,u,A)
}.
```

The symbolic law is uniform fixed-row sampling with the same canonical root
and cohort gate.  The associated **same-cylinder cohort ratio** is

```math
\mathcal B_C(A)
=
\frac{
\Pr_{\mathrm{integer}}(A\mid n,u,\mathcal C=C)
}{
\Pr_{\mathrm{symbolic}}(A\mid n,u,\mathcal C=C)
}.
```

The program's **Haar loss in bits** is

```math
L_H(w)=-\log_2r(w),
\qquad
r(w)=2^{-L_H(w)}.
```

For a rooted word with finite-window visibility lower bound $L_F(w)$ and
one-sided parity-cylinder residue $R(w)\pmod{2^n}$, define its **first visible
entry exponent**

```math
e_F(w)
=
\log_2\min\{x\ge L_F(w):x\equiv R(w)\pmod{2^n}\}.
```

For an observed integer window whose least local value is $x_{\mathrm{obs}}$
and whose rational cyclic floor is $m(w)$, define the **candidate-scale gap**

```math
G_{\mathrm{scale}}(w)
=
\log_2x_{\mathrm{obs}}-\log_2m(w).
```

For the odd values $N_i$ occurring in an observed integer window, define its
legacy **closure-load ratio**

```math
\chi_{\mathrm{load}}
=
\frac{\Xi_{\mathrm{obs}}}{\varepsilon},
\qquad
\Xi_{\mathrm{obs}}
=
\sum_{i:w_i=1}
\log_2\!\left(1+\frac1{3N_i}\right),
\qquad
\varepsilon=n-u\log_2 3.
```

The historical files call this quantity `Xi/R`; $\chi_{\mathrm{load}}=1$ is
the exact cycle-product identity for a closed integer cycle.

For a cap $B$, suffix stop $n-C$, multiplier prefixes $P_t$, and canonically
rooted AB active-well set $A(n,u)$, define the **shadow-minimum index set**,
**shadow-minimum cyclic position**, and **shadow-to-AB cyclic distance** by

```math
M_{B,C}(w)
=
\left\{B+t:P_t=\min_{0\leq s\leq n-C-B}P_s\right\},
\qquad
\theta_{\mathrm{sh}}(w)=\frac{\min M_{B,C}(w)}n,
```

```math
d_{\mathrm{sh},A}(w)=\frac1n
\min_{j\in M_{B,C}(w),\,a\in A(n,u)}d_{\mathbb Z/n\mathbb Z}(j,a).
```

For a declared finite cohort $G$, its **shadow–AB cyclic displacement
profile** is the exact finite-population CDF

```math
F_{n,u;B,C,G}(\delta)
=
\frac1{|G|}\#\{w\in G:d_{\mathrm{sh},A}(w)<\delta\}.
```

These are rooted cyclic-index objects. In particular,
$\theta_{\mathrm{sh}}$ is not $\operatorname{frac}(\log_2P_t)$.

These names apply only where the population, root convention, and gates are
stated.  They do not turn the heterogeneous legacy panels into one common
sampling law.

For a fixed-row residue population of size
$N_{\mathrm{row}}=\binom nu$, define the **residue load**, **Poisson occupancy
baseline**, and **panel occupancy error** by

```math
\lambda_D=\frac{N_{\mathrm{row}}}{D},
\qquad
p_{\mathrm{occ}}(\lambda_D)=1-e^{-\lambda_D},
```

```math
\Delta_{\mathrm{occ}}
=
\max_{(n,u)\text{ in panel}}
\left|p_{\mathrm{occ}}^{\mathrm{obs}}(n,u)
-p_{\mathrm{occ}}(\lambda_D)\right|.
```

For a sample of $K$ rather than the complete fixed row, replace
$N_{\mathrm{row}}$ by $K$ in $\lambda_D$.

## ER1 — Fixed-row $\rho\bmod D$ random-residue null model

**Class: exact census plus reviewed samples.**

For

```math
\widehat\mu(k/D)
=
\frac1{\binom nu}
\sum_{|w|_1=u}e^{2\pi i k\rho(w)/D},
```

define the **nontrivial CF rms ratio**

```math
R_{\mathrm{CF}}(n,u)
=
\sqrt{\binom nu}
\left(
\frac1{D-1}\sum_{k=1}^{D-1}
|\widehat\mu(k/D)|^2
\right)^{1/2}.
```

The reviewed exact-anchor table contains all fixed-weight words on

```math
\begin{gathered}
(6,3),(8,5),(10,5),(11,6),(12,6),(13,8),(15,9),\\
(16,9),(16,10),(19,11),(21,13),(22,13),(23,14),(24,15).
\end{gathered}
```

A right-to-left cascade DP computes exact residue
occupancies and high-precision characteristic functions.  On the 11 rows in
that table with zero residue excluded,

```math
0.895\le R_{\mathrm{CF}}(n,u)\le1.008.
```

The uniform-adaptive sampled panel contains 136 rows, $25\le n\le160$, with
`528,521`--`5,000,000` independent fixed-row words per row.  Its named
occupancy error is

```math
\boxed{\Delta_{\mathrm{occ}}=0.00301696\ldots}.
```

The separate long-range panel contains 230 rows through $n=254$ with
`260,000`--`2,000,000` samples per row; its sparser tail is retained as a
scale stress panel rather than the headline occupancy bound.  No reviewed
panel exhibits a reproducible special zero-residue concentration signal.

The null model makes a distinction that is important for IA. It assigns zero
the same occupancy probability as every other residue,

```math
\Pr(0\text{ is occupied})
\approx
1-\exp\!\left(-\frac{\binom{n}{u}}D\right).
```

It therefore supplies no detectable *special* avoidance or attraction of zero
and no deterministic row discriminator. This does not make divisibility weak:
when $\binom{n}{u}/D\ll1$, the null model itself predicts that almost every
row has no zero hit. The missing ingredient is a proof of exact zero
nonattainment for the relevant structured population, not a generic
probability heuristic.

Nor does the null law make divisibility a tractable standalone conditioning
coordinate. Conditioning on $D\mid\rho$ means describing the zero fiber
itself; the aggregate Poisson law supplies no effective description of the
words in that fiber. In current work, divisibility becomes usable only after a
second mechanism compresses or localizes it, as in a sparse resultant,
geometric cofactor, cylinder restriction, or return-structure theorem. A
future uniform anti-concentration or zero-fiber theorem could change this
assessment.

- canonical synthesis:
  [`rho-cascade/rho-cf-spectrum-probe-survey.md`](./rho-cascade/rho-cf-spectrum-probe-survey.md)
- reviewed exact anchors:
  [`../../data/rho_divisibility_exact_anchors_20260705.csv`](../../data/rho_divisibility_exact_anchors_20260705.csv)
- reviewed final checkpoints from the long-range and higher-sample panels:
  [`../../data/rho_divisibility_sampled_panels_20260712.csv`](../../data/rho_divisibility_sampled_panels_20260712.csv)
- reviewed compact convergence trace for the row-$(10000,6309)$ gcd panel:
  [`../../data/rho_high_epoch_gcd_panel_20260712.csv`](../../data/rho_high_epoch_gcd_panel_20260712.csv)
- promotion/reconstruction tool: `tools/promote_rho_explainer_data.py`
- public explanation:
  [Unavailable in this edition](../release/availability.md) · [Retained tables](../../data/README.md)
- large-run summaries: `working_data/rho_divisibility/*summary.md`
- boundary: these are finite exact rows and finite samples, not an
  equidistribution theorem.  The high-epoch gcd panels test factor absorption
  in selected word families and are not a whole-row residue panel.

The explainer figures read these tracked tables directly. Their generator no
longer chooses the newest untracked file from `working_data/`.

## ER2 — Supplied-window row-scaled floor quantiles

**Class: legacy reviewed sample.**

The six declared rows are

```math
(65,41),(149,94),(233,147),(317,200),(400,251),(402,253).
```

Their heterogeneous integer-trajectory scans contain `54,112,000` starts and
`22,948` matched windows in total.  Each panel extracts length-$n$ parity
windows with the declared one-count and saved return gate, evaluates the
AB-normalized cyclic floor by reciprocal-prefix weights, and reports
nearest-rank quantiles within that matched cohort.  Across the six cohorts,
the named row-scaled median $C_{0.50}$ obeys

```math
C_{0.50}(n,u)\in[19.60,23.80],
```

and the row-scaled $90$th percentile $C_{0.90}$ obeys

```math
C_{0.90}(n,u)\in[28.65,40.73].
```

- result file:
  [`integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-emp-results.md)
- reviewed data:
  [`../../data/ia_supplied_floor_quantiles_20260613.csv`](../../data/ia_supplied_floor_quantiles_20260613.csv)
- generating tool: `tools/run_adversarial_trace_grid.py`
- reproduction: the reviewed table's `source_file` field identifies each raw
  cohort; the saved per-panel commands and seeds are retained in the result
  file and archived scenario note.  There is no single homogeneous rerun
  command.
- boundary: heterogeneous search sizes, floors, and return gates; descriptive
  cohort quantiles without one common confidence model, not a cycle-word
  envelope.

## ER3 — Uniform fixed-row word-floor and dyadic-mass baseline

**Class: reviewed sample.**

The declared rows are

```math
(65,41),(149,94),(233,147),(317,200),
(401,253),(485,306),(1024,646).
```

Using master seed `2026071601`, the probe draws 10,000 independent uniform
fixed-weight words on each row (`70,000` total) by uniform sampling of the
one-bit positions without replacement.  It evaluates reciprocal-prefix floors
in floating point and exact integral bridge heights.  The result is

```math
C_{0.50}(n,u)\in[18.30,25.43],
\qquad
C_{0.90}(n,u)\in[27.25,46.27].
```

Each empirical CDF has the named bound
$\operatorname{DKW}_{0.99}(10{,}000)=0.0162763$. The bridge dyadic mass
$Q_2(L)$ has correlation `0.99922`–`0.99970` with the floor ratio, and the
median dyadic proxy ratio obeys

```math
\operatorname{median}H_2(L)\in[0.98314,0.99547].
```

- program:
  [`integer-admissibility/word-floor-exclusion/`](integer-admissibility/direct-exclusion/word-floor-exclusion/navigation/README.md)
- probe: `tools/probe_random_word_floor_distribution.py`
- result file:
  [`integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-emp-results.md)
- reviewed data:
  [`../../data/ia_random_word_floor_baseline_20260716.csv`](../../data/ia_random_word_floor_baseline_20260716.csv)
- reproduction command and raw record path: the result file's E1 artifact
  block and `working_data/run_random_word_floor_baseline_20260716.zsh`
- boundary: uniform fixed-row words only; DKW controls distribution error, not
  the maximum or any cycle-candidate envelope.

## ER4 — Large-row uniform fixed-row floor scaling

**Class: reviewed sample.**

At rows

```math
(10^4,6309),
\qquad
(10^5,63092),
\qquad
(10^6,630929),
```

the log-coordinate integer-word engine evaluated 4,000, 800, and 200
independent uniform fixed-weight words using NumPy seed `2026071601`.  The
named row-scaled medians $C_{0.50}$ are

```math
25.55,\qquad 23.42,\qquad 22.91,
```

and $C_{0.90}=48.36,49.15,43.61$.  This extends
the finite-panel bulk $C/n$ signal by three orders of magnitude in row length.
The named bounds $\operatorname{DKW}_{0.99}(N)$ are `0.0257`, `0.0575`, and
`0.1151`; the
million-row cohort therefore establishes scale, not a precise tail quantile.
Combining $n=1024,10^4,10^5,10^6$ with simultaneous 99%
Bonferroni–DKW median bands gives the named **simultaneous median-constant
compatibility interval**

```math
I_{0.50}^{\mathrm{sim}}
=
\bigcap_n I_{0.50,n}^{\mathrm{Bonf\text{-}DKW}}
=
[24.8673,25.2069].
```

Thus a stable row-scaled median near $25$ is
supported, while convergence and any worst-case ceiling remain open.

The engine composes packed-byte numerator summaries and scans the cyclic
recurrence in log coordinates.  Maximum saved full-word closure errors are
$2.57\times10^{-11}$, $1.00\times10^{-9}$, and
$1.49\times10^{-8}$.  A replayed $n=10^4$ word agrees with an exact
10,024-bit numerator recurrence to $2.94\times10^{-13}$ in log floor.

- engine: `collatz.rho_int`
- probe: `tools/probe_large_row_log_floor.py`
- result file:
  [`integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-emp-results.md)
- reviewed compact data:
  [`../../data/ia_uniform_large_row_log_floor_20260716.csv`](../../data/ia_uniform_large_row_log_floor_20260716.csv)
- stable-median band table:
  [`../../data/ia_uniform_median_constant_20260716.csv`](../../data/ia_uniform_median_constant_20260716.csv)
- raw word-level records:
  `working_data/average_word_floor/large_row_log_floor_20260716_20260717T002244Z.csv`
- reproduction command: the result file's E2 command block
- boundary: random fixed-row words, not integer-supplied or cycle-admissible
  words; the common interval is compatibility of simultaneous finite-sample
  median bands, not proof of convergence; sample maxima have no envelope
  interpretation.

## ER5 — Primitive small $3x+q$ fiber census

**Class: exact census.**

For the generalized branches

```math
T_{0,q}(x)=\frac x2,
\qquad
T_{1,q}(x)=\frac{3x+q}{2},
```

define the **least absolute integral offset**

```math
q_0(w)=\frac{|2^n-3^u|}{\gcd(|2^n-3^u|,\rho(w))}.
```

The exact generator enumerates every binary word of lengths $1\le n\le12$
whose least period is $n$, retaining rotations.  The tracked table therefore
contains `8,032` primitive rotations, or `747` primitive necklaces after
lexicographically least-rotation quotienting.  Exact integer gcd arithmetic
gives, after excluding the all-zero word, exactly `17` positive-cycle
$q_0=1$ rotations:

```math
\begin{array}{c|c|c}
n&\text{signed }q&\text{rotations}\\ \hline
1&-1&1\\
2&+1&2\\
3&-1&3\\
11&-1&11
\end{array}
```

These are the known $3x-1$ cycles at lengths $1,3,11$ and the ordinary
$3x+1$ cycle at length $2$.

- result file:
  [`generalized-cycles/3xq-cycle-fiber-map-primitive-small.md`](./generalized-cycles/3xq-cycle-fiber-map-primitive-small.md)
- exact table:
  [`../../data/3xq_cycle_fiber_map_primitive_n_le_12.csv`](../../data/3xq_cycle_fiber_map_primitive_n_le_12.csv)
- generator: `tools/map_3xq_cycle_fibers.py --max-n 12`
- boundary: an exact finite generalized-cycle calibration, not an asymptotic
  low-offset theorem.  The count is over rotations; `747` is the corresponding
  necklace count.

## ER6 — Integer-cylinder supply, entry-scale, and scale-gap results

**Class: legacy reviewed sample.**

This entry records five named finite-sample results.  The panels use different
gates and are not pooled into one population.

### ER6-A — Matched-window rate fit

Across the 15 nonempty declared rows

```math
\begin{gathered}
(65,41),(149,94),(233,147),(300,189),(317,200),\\
(340,214),(360,227),(390,245),(400,251),(401,252),\\
(402,253),(405,255),(410,258),(420,264),(430,270)
\end{gathered}
```

of the historical near-critical `mtail` grid, define the **matched-window
rate**

```math
S_{\mathrm{match}}(n,u)
=
\frac{N_{\mathrm{matched\ windows}}}{N_{\mathrm{seed\ starts}}}.
```

Overlapping windows allow $S_{\mathrm{match}}>1$; it is not a probability.
The unweighted log-linear fit is

```math
\ln S_{\mathrm{match}}
=
2.999-0.03530n,
```

with fitted half-life `19.6` rows.  The Bernoulli fixed-row large-deviation
rate on the tested densities $u/n\approx0.63$ is about `0.034` per row.  The
observed first-order supply decay is therefore numerically accounted for by
the row event itself; it is not evidence for an additional endpoint-return or
modular penalty.

Source: `working_data/trajectory/trajectory_structure_classification_mtail_current.md`.

### ER6-B — Haar-rooted two-sided-cylinder lift

At $(317,184)$, the H6 panel contains `30,000` integer starts, `9,434`
eligible windows, `3,098` integer records, and `120,000` symbolic records.
Named low-loss/high-floor cylinders attain

```math
305.5\le\Lambda_{6,10}(C;A)\le1058.7.
```

At $(317,190)$, the corresponding counts are `50,000`, `15,748`, `669`, and
`120,000`, with

```math
1232.4\le\Lambda_{6,10}(C;A)\le2016.6
```

for the four displayed top named cylinders.  These are selected top-cylinder
lifts, not simultaneous lower confidence bounds and not a claim that every
cylinder has positive lift.

The exact selected records are

```math
\begin{array}{c|c|c|r}
(n,u)&A&C=(\text{incoming}\to\text{outgoing})&\Lambda_{6,10}\\ \hline
(317,184)&L_H\le3.5&001000\to1110011000&1058.7\\
(317,184)&\text{all}&110000\to1111000001&561.7\\
(317,184)&L_H\le3&010000\to1101011111&529.2\\
(317,184)&r\ge0.15&011000\to1111010101&305.5\\
(317,190)&L_H\le3&100000\to1100101010&2016.6\\
(317,190)&\text{all}&101000\to1011100001&1435.0\\
(317,190)&r\ge0.1&100000\to1100101010&1272.2\\
(317,190)&L_H\le3&011000\to1111000101&1232.4
\end{array}
```

Sources:
`working_data/cylinder_supply/two_sided_cylinder_lift_317_184_H6_30k_seed20260605.md`
and
`working_data/cylinder_supply/two_sided_cylinder_lift_317_190_H6_50k_seed20260605.md`.

### ER6-C — Same-cylinder low-loss bias

Conditioning both laws on the same named cylinder leaves a measurable
completion bias.  For the four nonneutral displayed cylinders,

```math
\begin{array}{c|c|c|c|c}
(n,u)&C&(N_{\mathrm{int}},N_{\mathrm{sym}})
&\Pr_{\mathrm{int}}(L_H\le3)
&\Pr_{\mathrm{sym}}(L_H\le3)\\ \hline
(317,184)&010000\to1101011111&(24,3483)&0.7917&0.0178\\
(317,184)&011000\to1111010101&(36,192)&1.0000&0.2552\\
(317,190)&100000\to1100101010&(12,2767)&0.7500&0.03325\\
(317,190)&011000\to1111000101&(11,615)&1.0000&0.1724
\end{array}
```

Thus the corresponding observed same-cylinder ratios satisfy

```math
3.92\le\mathcal B_C(L_H\le3)\le44.48.
```

Two named controls have zero low-loss share in both laws.  The integer sample
sizes are small; these are descriptive legacy proportions without a common
confidence guarantee.

Sources:
`working_data/cylinder_supply/cylinder_integer_bias_317_184_30k_seed202606062.md`
and
`working_data/cylinder_supply/cylinder_integer_bias_317_190_50k_seed202606063.md`.

### ER6-D — First-visible-entry separation

For seven named cylinders across rows $(317,184)$ and $(317,190)$, the integer
median and $90$th-percentile first-visible-entry exponents satisfy

```math
e_{F,0.50}^{\mathrm{int}}\in[38.31,67.77],
\qquad
e_{F,0.90}^{\mathrm{int}}\in[41.93,88.30].
```

Uniform symbolic completions rooted in the same cylinder satisfy

```math
e_{F,0.50}^{\mathrm{sym}}\in[315.9,316.4],
\qquad
e_{F,0.90}^{\mathrm{sym}}\in[316.8,316.9],
```

and offset-matched symbolic completions give the same scale.  Even the lowest
symbolic tails in `2,000`-attempt panels lie near `304`--`314` bits.  The
finite-window lower bound $L_F$ therefore does not explain the observed
roughly $228$--$278$ bit median entry separation.

Sources:
`working_data/cylinder_supply/cylinder_visibility_bias_317_184_floor12_30k_sym2k_seed202606062.md`
and
`working_data/cylinder_supply/cylinder_visibility_bias_317_190_floor12_50k_sym2k_seed202606063.md`.

### ER6-E — Candidate-scale-gap panel

On the completed `250,000`-start scale-gap panel,

```math
\begin{array}{c|c|c|c|c}
(n,u)&N&G_{\mathrm{scale},0.50}&G_{\mathrm{scale},0.90}
&G_{\mathrm{scale},0.50}\text{ in top }1\%\ \chi_{\mathrm{load}}\\ \hline
(317,184)&23295&33.9&57.7&16.0\\
(317,190)&3765&38.2&61.2&14.2
\end{array}
```

The floor-$\ge0.15$ median gaps are `33.1` and `37.0` bits.  Thus sampled
integer windows usually occur far above their own rational-cycle floor;
selecting the top `1%` of the named closure-load ratio $\chi_{\mathrm{load}}$
narrows
but does not remove the gap.  This is not a theorem about an exact cycle,
where $G_{\mathrm{scale}}=0$ at the corresponding minimum coordinate.

Source:
`working_data/xi_descent/xi_descent_obstruction_317_184_190_250k_seed20260606.md`.

- compact synthesis:
  [`../../data/integer_cylinder_program_summary.json`](../../data/integer_cylinder_program_summary.json)
- provenance ledger:
  [`archive/integer-supply/integer-tree-cylinder-program.md`](./archive/integer-supply/integer-tree-cylinder-program.md)
- raw reports: the `source_reports` array in the compact synthesis and the
  exact report names in the provenance ledger;
- boundary: use as five historical finite-sample results, not as one
  homogeneous statistical experiment.  Cylinder lifts are selected maxima,
  the same-cylinder integer counts are small, the symbolic entry event is too
  rare for naive sampling to estimate its tail probability, and ER2 supersedes
  the legacy supplied-floor table for quantitative floor scaling.

## ER7 — Clumped-family basin evaluation on the row catalog

**Class: reviewed finite-catalog evaluation.**

Define the **clumped-floor basin indicator**

```math
B_{\mathrm{clump}}(n,u;X)
=
\mathbf1\!\left\{
m(1^u0^z)<X
\right\},
```

where

```math
\log_2m(1^u0^z)
=
-\varepsilon
+\log_2\!\left(1-(2/3)^u\right)
-\log_2\!\left(1-2^{-\varepsilon}\right),
\qquad
\varepsilon=n-u\log_2 3.
```

The formula was evaluated on all 101 rows marked `D_positive` in the tracked
continued-fraction/semiconvergent catalog.  Against
$X_{\mathrm{IA}}=2^{71}$,

```math
\sum B_{\mathrm{clump}}(n,u;2^{71})=96.
```

The five catalog rows with $B_{\mathrm{clump}}=0$ have

```math
\begin{array}{c|c|c|r|r|c}
\text{type}&k&j&n&u&\log_2m\\ \hline
\text{convergent}&43&0
&325919355854421968365&205632218873398596256&73.2504\\
\text{semiconvergent}&44&1
&12587715785705330118969&7941964418702608664581&73.6633\\
\text{semiconvergent}&44&2
&24849512215556238269573&15678296618531818732906&74.2440\\
\text{semiconvergent}&44&3
&37111308645407146420177&23414628818361028801231&75.2311\\
\text{convergent}&45&0
&49373105075258054570781&31150961018190238869556&81.0514
\end{array}
```

- result file:
  [`integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-emp-results.md)
- evaluated catalog:
  [`../../data/convergents_log2_3.csv`](../../data/convergents_log2_3.csv)
- reproduction: the result file's E3 `uv run python` block; catalog generator
  `tools/generate_convergents_table.py`
- boundary: the floor formula is exact, but the classifications use the
  catalog's stored floating-point approximation to
  $\varepsilon=n-u\log_2 3$; this is a finite catalog evaluation, not a new
  Diophantine certificate or an all-row basin theorem.

## ER8 — Coprime singleton Knight census through $n=1000$

**Class: exact census.**

The finite domain is

```math
n\le1000,
\qquad
D=2^n-3^u>0,
\qquad
z\le u<2z,
\qquad
\gcd(n,u)=1,
\qquad
1\le\delta<z.
```

For each legal singleton remainder, the probe computes a Bézout unit
$\gamma=2^q3^{-k}\pmod D$ with $qu-kn=1$ and tests the named **singleton
Knight residue**

```math
K_{n,u}(\delta)
=
\gamma^{\delta+1}-\gamma+1
\pmod D.
```

Exact integer modular arithmetic gives

```math
39{,}826\text{ rows},
\qquad
11{,}501{,}261\text{ legal phases},
\qquad
\boxed{0\text{ hits }K_{n,u}(\delta)=0}.
```

- result file:
  [`constrained-rho-families-emp-results.md`](integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-emp-results.md)
- reviewed compact row:
  [`singleton_knight_census_summary_20260716.csv`](../../data/singleton_knight_census_summary_20260716.csv)
- raw summary and artifacts:
  `working_data/constrained_rho_families/singleton_knight_census_n1000_20260716_summary.md`
- probe, focused tests, and launch script:
  `tools/probe_singleton_knight_census.py`,
  `tests/test_probe_singleton_knight_census.py`, and
  `working_data/run_singleton_knight_census_20260716.zsh`
- boundary: bounded regression evidence only; R45 uses the explicit resultant
  onset and CB-R8, not this census.

## ER9 — AB-floor obstruction boundary and two-interval Mahler screen

**Class: reviewed finite numerical census plus reproducible samples.**

For endpoint triples $c_1<d_1<c_2<B$, define the **two-interval Knight
polynomial**

```math
Q_{B,c_1,d_1,c_2}(X)
=
X^B-X^{B-c_1}+X^{B-d_1}-X^{B-c_2}+1.
```

The two named cap-edge Mahler thresholds are

```math
\tau_{2^n}=1.577671605,
\qquad
\tau_{0.951}=1.494985962.
```

All `4,845` endpoint triples through $B=20$ were screened.  Both targets fail
already at

```math
Q(X)=X^6-X^5+X^4-X^2+1,
\qquad
\mathcal M(Q)=1.65377127020514\ldots.
```

The degree-16 witness

```math
Q(X)=X^{16}-X^{10}+X^6-X^5+1,
\qquad
\mathcal M(Q)=1.90179579265795\ldots
```

satisfies $\mathcal M(Q(X^s))=\mathcal M(Q)$, and $Q(X^s)$ remains in the two-interval family
for every $s\ge1$.

For the `1,000` distinct endpoint triples sampled uniformly without
replacement at each degree, define the **Mahler exceedance fraction**

```math
\widehat p_B(\tau)
=
\frac1{1000}
\#\{Q:\mathcal M(Q)\ge\tau\}.
```

With seed `20260717`,

```math
\begin{array}{c|c|c}
B&\widehat p_B(\tau_{2^n})&\widehat p_B(\tau_{0.951})\\ \hline
64&0.985&0.997\\
128&0.998&0.999\\
256&1.000&1.000
\end{array}
```

Mahler measure is evaluated by shifted 4,096-point unit-circle quadrature,
with 8,192/16,384-point refinements and independent root-product checks on
the named witnesses.  The arithmetic is binary64; these are reviewed
numerical screens, not interval certificates.

Combined with ER1's random-residue null model, ER2--ER4's bulk $C/n$ floor
evidence, and W7's exact fixed-row minimum, this supports the program
conclusion that neither AB-normalized floor loss nor an undifferentiated
residue-distribution statistic is the terminal integer-admissibility
obstruction. The remaining problem is exact integer return:
modular/cylinder incompatibility for high-return near-AB words, or a
deterministic return-loss theorem for structurally remote words.

- result file:
  [`integer-admissibility/word-floor-exclusion/word-floor-exclusion-emp-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-emp-results.md)
- reviewed compact table:
  [`../../data/ia_two_interval_mahler_screen_20260717.csv`](../../data/ia_two_interval_mahler_screen_20260717.csv)
- probe: `tools/probe_two_interval_mahler.py`
- focused tests: `tests/test_probe_two_interval_mahler.py`
- full raw summary and artifacts:
  `working_data/word_floor_exclusion/two_interval_mahler_20260717_summary.md`
- reproduction script:
  `working_data/run_two_interval_mahler_calibration_v2_20260717.zsh`
- boundary: this falsifies a uniform sufficient Mahler-size route, not exact
  row-specific divisibility and not every possible arithmetic exclusion of
  two Knight intervals. The return/modular split is current program synthesis,
  not a proved exhaustive theorem.

## ER10 — Exact shadow–AB cyclic displacement profile

**Class: exact census.**

For cap $B$, suffix stop $n-C$, exact multiplier-minimum index set
$M_{B,C}(w)$, and canonical AB active-well set $A(n,u)$, define

```math
\theta_{\mathrm{sh}}(w)=\frac{\min M_{B,C}(w)}n,
\qquad
d_{\mathrm{sh},A}(w)=\frac1n
\min_{j\in M_{B,C}(w),\,a\in A(n,u)}d_{\mathbb Z/n\mathbb Z}(j,a),
```

where $M_{B,C}(w)$ contains the already offset cyclic indices. Exhaustive
enumeration over $1\leq x<2^B$ gives:

| Row | $B$ | Accepted | median $\theta_{\mathrm{sh}}$ | AB well $a/n$ | median $d_{\mathrm{sh},A}$ | minimum $d_{\mathrm{sh},A}$ | $d<0.15$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(89,56)$ | 20 | 3065 | 0.528 | 0.326 | 0.202 | 0.000 | 1295 |
| $(145,91)$ | 20 | 191 | 0.366 | 0.662 | 0.297 | 0.000 | 61 |
| $(233,147)$ | 22 | 4 | 0.655 | 0.369 | 0.285 | 0.275 | 0 |
| $(233,147)$ | 23 | 13 | 0.657 | 0.369 | 0.288 | 0.086 | 1 |
| $(233,147)$ | 24 | 62 | 0.813 | 0.369 | 0.444 | 0.082 | 4 |
| $(233,147)$ | 25 | 189 | 0.768 | 0.369 | 0.399 | 0.009 | 40 |

The selected $(233,147),B=24$ displacement is confirmed. For the exact full
population $G=\Omega_{233,147;24}$,

```math
|G|=62,
\qquad
\operatorname{med}d_{\mathrm{sh},A}=0.444206\ldots,
\qquad
F(0.10)=3/62,
\qquad
F(0.15)=4/62.
```

For the deterministic low-fluctuation slice
$G=\{\sigma_{\text{arc}}\leq1.2\}$,

```math
|G|=27,
\qquad
\operatorname{med}d_{\mathrm{sh},A}=0.459227\ldots,
\qquad
\min d_{\mathrm{sh},A}=0.081545\ldots,
\qquad
F(0.15)=3/27.
```

These are exact descriptive finite-population values: no random sampling, iid
model, confidence interval, $p$-value, or asymptotic inference is used. The
specific locations and a common lower bound are not stable across the declared
rows and caps; the full sensitivity table contains exact near- and
zero-separation witnesses.

The audit also corrects the earlier coordinate interpretation:

```math
\theta_{\mathrm{sh}}=j/n
\neq
\operatorname{frac}(\log_2P_j).
```

- result file:
  [`selector-phase-emp-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-emp-results.md)
  (SP-ER1)
- reviewed compact table:
  [`../../data/ia_shadow_ab_displacement_profile_20260717.csv`](../../data/ia_shadow_ab_displacement_profile_20260717.csv)
- reviewed selected-panel records:
  [`../../data/ia_shadow_ab_displacement_row233_147_B24_20260717.csv`](../../data/ia_shadow_ab_displacement_row233_147_B24_20260717.csv)
- direct enumerator and focused tests: `tools/enumerate_shadow_ab_displacement.py`
  and `tests/test_enumerate_shadow_ab_displacement.py`
- deterministic promoter and tests: `tools/promote_shadow_ab_displacement_data.py`
  and `tests/test_promote_shadow_ab_displacement_data.py`
- detached direct-enumeration rerun:
  `working_data/run_shadow_ab_displacement_profile_20260717.zsh`
- boundary: exact finite cap panels under the stated canonical roots and
  truncated suffixes; no uniform separation, root-free phase law, AB-well
  width comparison, or transfer to the cyclic-profile minimum.

## ER11 — Wall-unification selector, carry, and lift-gap censuses

**Class: deterministic catalog plus exact finite canonical censuses.**

The wall-unification compute rounds promote four direction-shaping findings:

1. **WU-E1:** the reviewed panels reject three universal mechanisms. The
   locking ratio is not uniformly below one on the `36` eligible catalog rows
   through $n\le10^6$; low bridge height/support does not control signed
   gap-carry support through $n=18$; and signed Knight derivative support is
   larger than unsigned support on `3,462/14,206` coprime rows.
2. **WU-E2:** among all `26,787` primitive nonintegral canonical necklaces
   through $n=18$, no lift gap is at or below $1/2$; the exact minimum is
   $128156/255583$ at row $(18,8)$.
3. **WU-E3:** on all `26` positive-$D$ catalog rows with
   $505\le n\le1{,}000{,}000$, every deterministic WU-R14 forced completion
   fails the required odd count. Across five caps per row, the largest
   mechanical address continuation is $\tau_B-B=8$.  On the same `130`
   row/cap prefixes, every exact WU-R18 comparison has
   $\mathscr E(U;R)<\varepsilon$; at the quarter cap,
   $\log_2(\mathscr E/\varepsilon)$ ranges from `-368.369...` to
   `-75461.486...`.
4. **WU-E4:** across `9,548` exact Hensel-valuation records on a dense panel
   through $n=5000$, a logarithmic sample through $n=10^6$, and the eligible
   catalog rows, the tail closely tracks $2^{-c}$ and the maximum is $C_B=12$.
   No record has linear-scale continuation, but the panel proves no
   asymptotic bound.

The first item falsifies only the unconditioned universal formulations. The
second does not prove a $1/2$ lift-gap theorem. The third excludes the
late-depth branch only on the declared catalog panel. The fourth supports a
generic $2$-adic finite null; neither address result proves an asymptotic
bound.

- canonical result file:
  [`wall-unification-emp-results.md`](integer-admissibility/direct-exclusion/wall-unification/results/wall-unification-emp-results.md)
- raw artifacts and exact reproduction commands: linked within that result
  file
- boundary: the declared catalog and canonical finite domains only.

## ER12 — Historical selector-phase v4 attrition profile

**Class: exact finite panels plus labeled adversarial and sampled controls.**

The frozen v4 selector-phase round is now preserved canonically as SP-ER2.
Its principal attrition facts are:

- exact low-entry rates fall from `14,895/4,194,303` on row $(89,56)$ to
  `62/16,777,215` on row $(233,147)$; row $(377,237)$ has `0/16,777,215` at
  cap 24 and `18/268,435,455` at cap 28;
- among `15,148` exact low-entry records on the first three rows, `12,966`
  pass the floor gate but none passes $nG_A^-\le10$; the observed minimum is
  `86.18`;
- word-first H2 fronts contain `730` formal-hard records across the three
  rows but zero singleton low-prefix hits; structured nearest misses are
  `66.794`, `122.72`, and `208.92` bits;
- row-$(89,56)$ and row-$(145,91)$ active fronts contain `1,452` and `3,448`
  nonempty intervals with zero legal progression hits; the nearest row-89
  miss is `16.560` bits;
- adversarial rows $(1024,646)$ and $(4096,2584)$ reach `39` and `6` active
  cap cells, with zero hits and exact lifted cap-residue exclusion on all
  `45` cells;
- low-address hard-band panels have zero required-row-count hits on three
  exact populations of sizes `4,457`, `250,145`, and `1,241,899`, plus zero
  in a `200,000`-record sampled high-row panel.

These panels are not pooled. Several long-suffix no-hit counts are expected
under a tiny uniform low-window null, and all `3,362` first-downcrossing
control intervals fail the theorem scale gate. The result therefore records a
repeated scarcity/nearest-miss pattern and the failure modes of naive probes;
it does not establish a universal integer-supply wall.

- canonical selector-phase result:
  [`selector-phase-emp-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-emp-results.md)
- frozen cross-program attrition synthesis:
  [`integer-supply-attrition-survey-2026-07-27.md`](./archive/integer-supply/integer-supply-attrition-survey-2026-07-27.md)
- frozen synthesis and provenance: linked by SP-ER2
- boundary: the exact, adversarial, and sampled populations declared in
  SP-ER2; no theorem-scale or all-row extrapolation.

## ER13 — Two-Knight-interval complementary-resultant census

**Class: exact exhaustive finite arithmetic census.**

Every legal two-maximal-interval R51 cap was tested in every eligible coprime
positive-$D$ AB row through $n=60$: `141` rows and `738,963` cap
polynomials.  In every case,

```math
\gcd\left(
\operatorname{Res}(Q_J,X^u-2),
\operatorname{Res}(Q_J,X^n-3)
\right)<D.
```

The largest ratio is $11/1909=0.005762179\ldots$ at row $(12,7)$.  The exact
decomposition also finds `73` modulus-relevant root-switching cases with

```math
\gcd(D,R_2,R_3)>
\gcd(D,Q_J(\gamma)),
```

but no case in which the switched component supplies all of $D$.  Thus the
census supports the complementary-gcd inequality while falsifying equality
with the exact Knight fiber, including after intersection with $D$.  The
finite strict inequality is stronger than the uniform exclusion target
$D\nmid\gcd(R_2,R_3)$.

PLC-E1 resolves the same population at prime-power scale and strengthens the
finite statement: every cap separately satisfies

```math
D\nmid R_2(Q_J)
\quad\text{and}\quad
D\nmid R_3(Q_J).
```

Its `2,064,674` local records contain `2,023,198` clean killers, `41,403`
exact hits, `73` switch-filled prime powers, and no partial-switch killers.
The depths are not ordered: `18,093` records have $a_p<b_p$, `18,035` have
$a_p>b_p$, and `2,028,546` have equality.  At full prime-power depth, `17,135`
records have $R_3$ full and $R_2$ deficient, while `17,426` have the reverse.
Writing $G_i=\gcd(D,R_i)$, the cap-level relation is: $G_2=G_3$ on `703,528`
caps, proper $G_2\mid G_3$ on `17,533`, proper $G_3\mid G_2$ on `17,854`,
and incomparability on `48`.  Thus dual-resultant equivalence and both nesting
directions are false on the finite domain.  The largest prime factor of $D$
is a shared killer in all but one cap, but the depth data do not select one
norm projection over the other.

The paired-killer refinement defines
$K_2(J)=\{p^e\parallel D:a_p<e\}$ and
$K_3(J)=\{p^e\parallel D:b_p<e\}$.  Every one of the `738,963` caps has
$K_2(J)\cap K_3(J)\ne\varnothing$; the common-killer count ranges from `1`
to `6`.  In particular, each of the `48` incomparable cap-gcd pairs still has
a prime power deficient for both resultants.  This is an exact finite
common-prime statement, not an all-row theorem.

- canonical result:
  [`constrained-rho-families-emp-results.md`](integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-emp-results.md)
  (E1), with prime-local refinement in
  [`prime-local-coordination-emp-results.md`](integer-admissibility/direct-exclusion/prime-local-coordination/results/prime-local-coordination-emp-results.md)
  (PLC-E1)
- exact tool and focused tests: `tools/probe_two_knight_resultants.py` and
  `tests/test_probe_two_knight_resultants.py`, plus
  `tools/probe_two_knight_prime_local.py` and
  `tests/test_probe_two_knight_prime_local.py`, plus
  `tools/probe_paired_norm_killer_sets.py` and
  `tests/test_probe_paired_norm_killer_sets.py`
- raw row summaries, switched-component witnesses, progress, logs, and
  detached reproduction command: linked from E1; the cap-by-prime-power
  tables and single-resultant run are linked from PLC-E1
- boundary: coprime positive-$D$ AB rows through $n=60$ and exactly two
  maximal Knight intervals; no asymptotic or all-rank claim.

## ER14 — Unbounded-trajectory first-descent and charged sparse censuses

**Class: exact exhaustive finite censuses on two separately stated domains.**

The unbounded-trajectories workspace promotes two durable finite findings:

1. **UT-E1:** exact positive-Syracuse first descent was computed for every odd
   start in the low panel $3\le r\le2^{22}-1$ and every odd start in the
   disjoint above-basin panel
   $2^{71}+1\le r\le2^{71}+2^{22}-1$. All $4{,}194{,}303$ starts reached a
   strict descent within the declared limits. All $3{,}121{,}724$ nonempty
   no-drop prefixes were bare expanding; no additive-correction rescue was
   found. This is not a uniform first-descent or correction-rescue theorem.
2. **UT-E2:** every legal singleton and adjacent height-one charged top-row
   profile was enumerated for $3\le u\le500$. Among $145{,}534$ candidates,
   including $124{,}251$ one-bottom profiles and $89{,}396$ candidates on
   coprime rows, no canonical endpoint rise was positive. The largest rise
   was $-2$ overall and $-3$ on the one-bottom subfamily. This census alone is
   finite; its raw exact artifacts are cited directly as the finite half of
   computer-assisted proved UT-R23 after a separate analytic reduction;
   UT-R26 then combines that theorem with the all-row temporal predecessor
   reduction to close one bottom on every gcd branch.

- canonical empirical result:
  [`unbounded-trajectories-emp-results.md`](./unbounded-trajectories/unbounded-trajectories-emp-results.md)
  (UT-E1--UT-E2)
- exact tools and focused tests:
  `tools/probe_syracuse_first_descent.py`,
  `tools/probe_ut_sparse_charged.py`, and
  `tests/test_probe_syracuse_first_descent.py`, plus
  `tests/test_probe_ut_sparse_charged.py`
- raw rows, logs, metadata, checksums, detached launch commands, and exact
  domains: linked from the canonical result and its two consolidated reports
  under `working_data/unbounded_trajectories/`
- boundary: the two declared odd-start panels for UT-E1 and the displayed
  singleton/adjacent family through $u=500$ for UT-E2; no arbitrary-start,
  arbitrary-row, wrap, or multi-bottom extrapolation.

## ER15 — Adversarial-pseudocycle seam and adjacency spectra

**Class: exact exhaustive finite censuses on two nested domains.**

The adversarial-pseudocycle workspace promotes two durable finite findings:

1. **APS-E1:** all `1,126,477` recorded legal inverse-top lifts on the seven
   completed rows through $u=17$ were classified by exact seam charge and
   cokernel order. There are `42` unit-charge lifts with `42` distinct
   canonical active seam words. The known lift-`59469` remains unique only for
   its particular $\boldsymbol\delta^\star$ template. At $(17,11)$ there are
   no unit-charge lifts and the exact charge floor is $7$, even though
   `765,117` of `766,934` lifts have full cokernel order.
2. **APS-E2:** every one-cell edge among the `47,089` stored parent vertices
   through $u=14$ was exhausted, totaling `215,110` edges. The mismatch jump
   can have support zero, support one, or full support. On $(14,9)$ its median
   support is `12` of `14`, with `42,483` full-support jumps. Thus the coupled
   mismatch map is neither edge-injective nor uniformly local.

- canonical empirical results:
  [`adversarial-pseudocycle-emp-results.md`](integer-admissibility/shared-research/adversarial-pseudocycle/results/adversarial-pseudocycle-emp-results.md)
  (`APS-E1`--`APS-E2`)
- exact tools and focused tests:
  `tools/analyze_aps_seam_spectrum.py`,
  `tools/analyze_aps_mismatch_adjacency.py`,
  `tests/test_analyze_aps_seam_spectrum.py`, and
  `tests/test_analyze_aps_mismatch_adjacency.py`
- raw candidates, row tables, histograms, events, checkpoints, logs, and
  detached reproduction commands: linked from APS-E1--APS-E2
- boundary: exactly the declared completed finite rows; no unbounded seam
  family, persistent charge floor, primitive $S$-unit grammar, or asymptotic
  discontinuity theorem.

## ER16 — SZA fixed bounded-seam Fourier-inverse failure panel

**Class: exact census on four declared rows.**

`SZA-E1` exhausts $25$ occupied heights, $295{,}681$ canonical
conjugacy-reduced frequencies, $4{,}635{,}286$ nonzero frequency-height
evaluations, and $111{,}246{,}864$ threshold evaluations on
$(12,7),(13,8),(18,11),(21,13)$. No fixed
$(S,K)\in\{1,2,3,4\}\times\{1,2,4,8,16,32\}$ qualified. At $(4,32)$ the
unclassified $L^1$ mass rises from $0.8538286$ to $0.9993657$ across the
panel, and an unclassified frequency attains the full row envelope on every
row.

- canonical empirical result:
  [`sparse-zero-avoidance-emp-results.md`](integer-admissibility/direct-exclusion/sparse-zero-avoidance/results/sparse-zero-avoidance-emp-results.md)
  (`SZA-E1`)
- boundary: the exact four-row panel and declared bounded threshold grid; no
  growing-complexity, asymptotic, or universal Fourier conclusion.

## ER17 — SSR exact small-row endpoint and activity census

**Class: exact census on all 13 coprime positive rows through $u+z\le18$.**

`SSR-E1` enumerates $5{,}840$ nonzero legal chains and $14{,}640$
intermediate levels. Of those levels, $13{,}496$ have full additive order.
The chains occupy $5{,}789$ rowwise endpoint classes, with $51$ collision
pairs, maximum fiber $2$, and no same-height endpoint collision. Every
one-event-per-level signature has negative unit-boundary deficit. Carry
activity has positive deficit on $5{,}572$ chains and reaches deficit $50$.
No terminal hit occurs in the census.

- canonical empirical result:
  [`space-scale-rigidity-emp-results.md`](integer-admissibility/shared-research/space-scale-rigidity/results/space-scale-rigidity-emp-results.md)
  (`SSR-E1`)
- boundary: exactly the stated finite rows; no asymptotic near-injectivity,
  terminal exclusion, random-hash law, or universal carry theorem.

## ER18 — IA integrated finite obstruction and decision boundary

**Class: four exact finite findings on their separately stated domains.**

The consolidated report records `XRS-E1`--`XRS-E2` and `TFT-E1`--`TFT-E2`:
the full-$D$/proper-marginal gap, prime-typed local phase-gap overlap,
root/residual excluded-family census, and matched missing-target decision
frontier.

- canonical empirical report:
  [`IA16-finite-report.md`](integer-admissibility/results/IA16-finite-report.md)
- boundary: exactly the four stated finite domains; no zero uniqueness,
  asymptotic row law, prime supply, actual-cycle obstruction, or generic
  Collatz exclusion.

## Other tracked research assets

The continued-fraction row catalogs in `data/convergents_log2_3*.csv` are
deterministic arithmetic catalogs rather than empirical results.  The tracked
HTML fiber maps and the $mx+q$ PNG raster are presentation artifacts; their
underlying claims are indexed only where a reviewed exact table or result file
exists.
