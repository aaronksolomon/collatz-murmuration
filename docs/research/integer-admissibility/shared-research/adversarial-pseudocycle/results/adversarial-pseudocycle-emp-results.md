# Adversarial Pseudocycle Empirical Results

Date: 2026-08-08

Status: active empirical-results layer

This file follows the empirical-results standard in
[`results-file-standard.md`](../../../../results-file-standard.md). It contains only
reviewed computational findings expected to constrain future theory work.
Analytic statements remain in
[`adversarial-pseudocycle-results.md`](adversarial-pseudocycle-results.md),
and run history remains in the
[`work ledger`](../work/adversarial-pseudocycle-work.md).

## Common Empirical Context

For a completed legal inverse-top lift $(K,J)$ on a coprime positive row, put

```math
\Delta\mathbf q
:=\mathbf q^{\mathrm{snap}}(K)
-\mathbf q^{\mathrm{par}}(\mathbf e^J).
```

For nonzero $\Delta\mathbf q$, choose the longest cyclic zero corridor
$I=[p,q)$, breaking ties by the least temporal start $p$. Let $h_I$ be the
exact APS-R20 seam charge. APS-R23 gives

```math
\operatorname{ord}[\Delta\mathbf q]
=\frac{D}{\gcd(D,h_I)}.
```

The active seam word is the complementary cyclic segment $I^c$, canonicalized
only by global sign. No removal of internal zero subsums is performed, so a
unit-charge word here is not automatically a primitive $S$-unit solution in
the stronger proposed grammar.

## APS-E1. Coupled Seam-Charge Spectrum Through $u=17$

**Status: Empirical — exhaustive on the stated finite domain.**

**Result Statement.** On

```math
\mathcal R_1
:=\{(5,3),(8,5),(11,7),(13,8),(14,9),(17,10),(17,11)\},
```

the exhaustive exact census satisfies

```math
N_{\mathrm{lift}}(\mathcal R_1)=1{,}126{,}477,
\qquad
N_{|h_I|=1}(\mathcal R_1)=42,
\qquad
N_{\mathrm{distinct\ active\ word}}(\mathcal R_1)=42.
```

At $(u,z)=(17,11)$,

```math
N_{\mathrm{lift}}=766{,}934,
\quad
N_{\mathrm{full\ order}}=765{,}117,
\quad
N_{|h_I|=1}=0,
\quad
\min|h_I|=7.
\tag{APS-E1}
```

These are exact finite statements on $\mathcal R_1$, not an unbounded
unit-charge family, an asymptotic charge floor, or a primitive-seam
classification.

### Question

Within the completed exact coupled-mismatch censuses, are unit seam charge and
full cokernel order unique to the lift-`59469`
$\boldsymbol\delta^\star$ witness, and what charge floors occur by row?

### Domain

Every recorded legal inverse-top lift in the completed census files

- `aps_quantizer_mismatch_20260806_u14_lifts.csv`, containing rows
  $(5,3),(8,5),(11,7),(13,8),(14,9)$; and
- `aps_quantizer_mismatch_20260806_u17_lifts.csv`, containing rows
  $(17,10),(17,11)$.

The total domain is exactly `1,126,477` lifts. It is exhaustive for those
seven recorded finite rows and makes no claim for another row or larger $u$.

### Method

`tools/analyze_aps_seam_spectrum.py` parses every stored exact integer
mismatch, reconstructs every rooted transfer character by exact recurrence,
contracts the canonical longest zero corridor, verifies exact divisibility by
$2^{N_I}$, and computes $h_I$, $gcd(D,h_I)$, class order, support, norm, and
active span. The detached reproduction command is recorded in
[`run_aps_seam_spectrum_20260808.sh`](../../../../../../working_data/adversarial_pseudocycle/run_aps_seam_spectrum_20260808.sh).

### Finding

The exact row spectrum is

| $(u,z)$ | lifts | unit charge | full order | min support | min active span | min norm | min $|h_I|$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(5,3)$ | 6 | 2 | 6 | 4 | 4 | 1 | 1 |
| $(8,5)$ | 98 | 1 | 83 | 3 | 4 | 1 | 1 |
| $(11,7)$ | 1,767 | 3 | 1,605 | 4 | 5 | 1 | 1 |
| $(13,8)$ | 9,689 | 5 | 9,689 | 4 | 5 | 1 | 1 |
| $(14,9)$ | 35,529 | 2 | 35,074 | 3 | 6 | 1 | 1 |
| $(17,10)$ | 312,454 | 29 | 247,674 | 4 | 5 | 1 | 1 |
| $(17,11)$ | 766,934 | 0 | 765,117 | 4 | 7 | 1 | 7 |

There are exactly `42` unit-charge lifts and `42` distinct canonical active
seam words. The lift-`59469` word remains the unique signed rotation of the
particular $\boldsymbol\delta^\star$ template, but it is not the only coupled
unit-charge seam. At $(17,11)$ no unit-charge lift occurs; the exact charge
floor is $|h_I|=7$, attained at lifts `5042` and `732138`. Full cokernel order
is common—including `765,117` of `766,934` lifts at $(17,11)$—and therefore
does not isolate the named finite witness.

### Artifacts

- reviewed summary:
  [`aps_coupled_strategy_probe_summary.md`](../../../../../../working_data/adversarial_pseudocycle/aps_coupled_strategy_probe_summary.md)
- row table:
  [`aps_seam_spectrum_20260808_rows.csv`](../../../../../../working_data/adversarial_pseudocycle/aps_seam_spectrum_20260808_rows.csv),
  SHA-256 `c570045779a465d22ddb3d1185dc36970cf3b07e187a2166f2cb29f3603ccad9`
- adversarial witnesses:
  [`aps_seam_spectrum_20260808_candidates.csv`](../../../../../../working_data/adversarial_pseudocycle/aps_seam_spectrum_20260808_candidates.csv),
  SHA-256 `f497daa1114481ced59d6a6f96c871427678cf68c0dc5fffc3b664a368f44d38`
- exact histograms:
  [`aps_seam_spectrum_20260808_histograms.csv`](../../../../../../working_data/adversarial_pseudocycle/aps_seam_spectrum_20260808_histograms.csv)
- events, checkpoint, and log:
  [`events`](../../../../../../working_data/adversarial_pseudocycle/aps_seam_spectrum_20260808_events.jsonl),
  [`checkpoint`](../../../../../../working_data/adversarial_pseudocycle/aps_seam_spectrum_20260808_checkpoint.json),
  [`log`](../../../../../../working_data/adversarial_pseudocycle/aps_seam_spectrum_20260808.log)

### Research Significance

Any theory calibrated only to $\boldsymbol\delta^\star$ is too narrow. The
finite legal image already contains a varied unit-charge seam language, while
the adjacent $(17,11)$ row exhibits a nontrivial charge floor despite nearly
ubiquitous full order. Candidate obstruction mechanics should therefore
explain row-dependent charge availability or legal padding, not merely
maximal torsion.

### Boundary

This is not an unbounded unit-charge family, an effective primitive-seam
classification, or evidence that the $(17,11)$ floor persists. Internal zero
subsums were not removed. The result is empirical because it is an exhaustive
finite structural census, not an analytic all-row statement.

## APS-E2. One-Cell Coupled-Mismatch Jump Spectrum Through $u=14$

**Status: Empirical — exhaustive on the stated finite domain.**

**Result Statement.** Join stored legal parents $L,L'$ from the first five
APS-E1 rows when their profiles differ by one cell, and put

```math
\Delta_{\mathrm{edge}}
:=\Delta\mathbf q(L')-\Delta\mathbf q(L).
```

The exhaustive graph satisfies

```math
N_V=47{,}089,
\qquad
N_E=215{,}110,
\qquad
\operatorname{range}|\operatorname{supp}\Delta_{\mathrm{edge}}|
=
\begin{cases}
0\text{--}5,&(u,z)=(5,3),\\
4\text{--}8,&(u,z)=(8,5),\\
2\text{--}11,&(u,z)=(11,7),\\
2\text{--}13,&(u,z)=(13,8),\\
1\text{--}14,&(u,z)=(14,9).
\end{cases}
\tag{APS-E2}
```

This is an exact finite graph statement, not edge injectivity, a uniform local
jump theorem, or an asymptotic obstruction.

### Question And Domain

On the exact parent vertices from the first five rows of APS-E1, join two
parents when their bridge profiles differ by adding one cell at exactly one
non-root phase. The domain contains all `47,089` stored vertices and all
`215,110` such edges among them.

### Method

`tools/analyze_aps_mismatch_adjacency.py` constructs the exact parent lookup
for each row, exhausts every positive one-cell neighbor, and computes the
coordinatewise jump in the canonical coupled mismatch map. The detached
reproduction command is recorded in
[`run_aps_mismatch_adjacency_20260808_u14.sh`](../../../../../../working_data/adversarial_pseudocycle/run_aps_mismatch_adjacency_20260808_u14.sh).

### Finding

| $(u,z)$ | vertices | edges | jump-support range | median jump support | full-support edges |
|---|---:|---:|---:|---:|---:|
| $(5,3)$ | 6 | 6 | 0--5 | 4 | 2 |
| $(8,5)$ | 98 | 227 | 4--8 | 7 | 104 |
| $(11,7)$ | 1,767 | 6,234 | 2--11 | 10 | 1,675 |
| $(13,8)$ | 9,689 | 40,691 | 2--13 | 12 | 4,298 |
| $(14,9)$ | 35,529 | 167,952 | 1--14 | 12 | 42,483 |

One $(5,3)$ edge has zero mismatch jump: adjacent distinct parents can map to
the same $\Delta\mathbf q$. One $(14,9)$ edge has jump support one. At the
other extreme, full-support jumps are abundant; at $(13,8)$ only `4` of
`40,691` edges have jump support at most four.

### Artifacts

- row table:
  [`aps_mismatch_adjacency_20260808_u14_rows.csv`](../../../../../../working_data/adversarial_pseudocycle/aps_mismatch_adjacency_20260808_u14_rows.csv),
  SHA-256 `ac49e50c9f269f353e0d00ba4d1d1d317bce94b566b537c8e45078ecbf372362`
- edge witnesses:
  [`aps_mismatch_adjacency_20260808_u14_candidates.csv`](../../../../../../working_data/adversarial_pseudocycle/aps_mismatch_adjacency_20260808_u14_candidates.csv),
  SHA-256 `2b7152dc3c511ec3e98318ecf1d9cb6adb50ea4802974472994ab16188eee1bd`
- exact histograms:
  [`aps_mismatch_adjacency_20260808_u14_histograms.csv`](../../../../../../working_data/adversarial_pseudocycle/aps_mismatch_adjacency_20260808_u14_histograms.csv)
- events, checkpoint, and log:
  [`events`](../../../../../../working_data/adversarial_pseudocycle/aps_mismatch_adjacency_20260808_u14_events.jsonl),
  [`checkpoint`](../../../../../../working_data/adversarial_pseudocycle/aps_mismatch_adjacency_20260808_u14_checkpoint.json),
  [`log`](../../../../../../working_data/adversarial_pseudocycle/aps_mismatch_adjacency_20260808_u14.log)

### Research Significance

The coupled mismatch map is neither injective on legal one-cell edges nor
uniformly small-support on this finite domain. A discrete-degree or winding
argument must cross quantizer-cell discontinuities that can be flat,
ultra-local, or row-wide; edge injectivity, support monotonicity, and a
four-phase local jump rule are already unavailable in this representation.

### Boundary

The finite graph does not exclude a degree invariant using richer boundary
data, oriented cell crossings, or a different topology. It contains only the
five completed rows through $u=14$, does not exclude a larger row-uniform
support bound, and is not an asymptotic jump theorem.
