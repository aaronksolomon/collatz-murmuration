# Plateau–Polynomial Atlas Work Ledger

Date opened: 2026-08-30

Status: active append-only ledger; PPA-1 exact baseline complete; later
phases gated

## Seed Context

The v5 manuscript proves that the support of the boundary polynomial equals
the plateau count of the Knight-ordered bridge profile and gives a finite
necessary inequality for integral realizability. That coordinate is exact
but not visible in the native parity word. The manuscript consequently leaves
open the typical plateau distribution, the sharpness of its mass and gap
losses, and comparison with native-order word complexity.

This workspace supplies the missing exact finite atlas. It separates three
populations throughout: ambient canonical legal bridges, words passing a
declared necessary condition, and members of an independently defined
carrier fiber. Only the first is enumerated by default. Canonical notation
follows the [IA symbol glossary](../ia-canonical-symbol-glossary.md), and the
active compute program is
[`PPA01-CDIR-01`](./compute-directions/PPA01-CDIR-01.md).

## Entry 1: Workspace And Scale Program Opened

**Status: accepted 2026-08-30; program design recorded; compute idle.**

The user accepted a new IA research workspace for plateau and boundary-
polynomial visibility and directed that its substantive program use the CDIR
compute-direction structure. The local strategy therefore remains a compact
pointer, while `PPA01-CDIR-01` owns the exact coordinates, phase gates,
controls, witnesses, and stops.

Repository inspection found an exact reusable legal-bridge atlas through
$n=18$. On the positive coprime domain $0<z<u$, $D=2^n-3^u>0$, the canonical
population is $N_{u,z}=\binom{n}{u}/n$. The cumulative scale assessment is:

| Cap | Eligible rows | Canonical profiles |
|---:|---:|---:|
| $n\le18$ | 13 | 5,853 |
| $n\le20$ | 16 | 23,091 |
| $n\le22$ | 19 | 72,187 |
| $n\le23$ | 22 | 216,245 |
| $n\le25$ | 25 | 706,559 |
| $n\le28$ | 31 | 4,646,114 |
| $n\le30$ | 36 | 16,635,209 |

A read-only local benchmark enumerated and converted all $706{,}559$
profiles through $n=25$ in approximately $14.3$ seconds, about $49{,}500$
profiles per second, without writing probe data. At that observed core rate,
the corresponding $n\le30$ conversions project to roughly $5.6$ minutes.
Output volume, not bridge conversion, is therefore the likely first scaling
constraint. A rough compact-record assumption of $200$–$400$ bytes per
profile implies about $141$–$283$ MB through $n=25$ and $3.3$–$6.7$ GB
through $n=30$; the rich PPA schema may be larger and must be measured on an
early shard. These are planning estimates, not preregistered resource
commitments.

The accepted staging is reproduction through $n=18$, a rich exact atlas
through $n=25$, review before $n\le28$, and a separate decision for the
$n=29,30$ rows. Carrier-fiber analysis begins on existing carrier panels
contained within $n\le18$, with $(15,8,7)$ as the detailed first row;
carrier recomputation is not bundled into the census.

No preregistration, implementation file, raw PPA dataset, results file,
manuscript change, or process launch was created in this entry.

## Entry 2: Scale Route Corrected And PPA-1 Authorized

**Status: accepted 2026-08-30; `PPA01-CDIR-02` active; first exact baseline
authorized.**

The explicit finite lower bound from the proof of manuscript Theorem 1.2 is
below $0.008$ throughout the proposed $n\le30$ coprime domain. Its first
restriction beyond the general nonzero-bridge floor $K\ge3$ occurs only near
$u=8{,}266$. Exhaustive extension from $n=25$ through $n=30$ therefore adds
word-space volume without entering the quantitative-bound regime.

The user accepted a corrected two-register program. Exact small rows remain
the geometry atlas: they expose plateau↔word relations and evaluate the
direct actual-boundary margin separately from the height-aware and
plateau-only envelopes. Quantitative-force work moves to stratified uniform
and low-$K$-conditioned samples at much larger $u$, beginning near the first
nontrivial transition and extending by reviewed scale bands.

`PPA01-CDIR-01` is frozen before its first probe. `PPA01-CDIR-02` withdraws
the active exhaustive $n=26$--$30$ route, retains the exact $n\le18$ baseline
and possible $n\le25$ structural atlas, and adds high-$u$ arithmetic-row,
uniform, and critical-tail registers.

The user authorized proceeding with the first exact data collection through
$n\le18$. This authorization covers its prerequisite implementation audit,
focused tests, preregistration, and detached launch. It does not authorize
PPA-2, a high-$u$ sample, or carrier recomputation.

## Entry 3: PPA-1 Exact Geometry Baseline Completed

**Status: completed exact finite probe outcome 2026-08-30; supporting
evidence only; no result promotion.**

The preregistered PPA-1 run completed all $13$ positive coprime rows through
$n=18$ in $0.583$ seconds. It visited exactly $5{,}853$ canonical profiles,
matching every rational-Catalan row population: $13$ mechanical controls and
$5{,}840$ nonzero bridges. All word inversions, direct/bridge numerator
checks, boundary-support identities, boundary inversions, pulled-gap sums,
height/mass bounds, and margin nestings passed. No endpoint-zero profile was
found. The independent pre-existing plateau-envelope implementation agreed
on all $5{,}840$ eligible nonzero profiles.

The three exact finite margins separated as follows:

| Margin disposition | Nonzero profiles |
|---|---:|
| $\Delta_Q\le0$, $\Delta_H\le0$, $\Delta_K\le0$ | 137 |
| $\Delta_Q\le0$, $\Delta_H\le0$, $\Delta_K>0$ | 21 |
| $\Delta_Q\le0$, $\Delta_H>0$, $\Delta_K>0$ | 56 |
| $\Delta_Q>0$, $\Delta_H>0$, $\Delta_K>0$ | 5,626 |

Thus the direct actual-boundary gate rejected $214/5{,}840$ nonzero bridges
($3.664\%$), the height-aware envelope rejected $158$ ($2.705\%$), and the
plateau-only envelope rejected $137$ ($2.346\%$). All direct rejections had
$K=3$ or $K=4$: respectively $137$ and $77$ profiles. Rejections occurred
on exactly seven rows, with counts

```math
\begin{array}{c|rrrrrrr}
(n,u)&(12,7)&(13,7)&(15,8)&(16,9)&(17,9)&(17,10)&(18,11)\\
\hline
\#\{\Delta_Q\le0\}&10&15&21&27&84&36&21.
\end{array}
```

On the designated $(15,8,7)$ row, all $21$ direct rejections were precisely
the $K=3$ profiles; each had six native cyclic one-runs. The full row still
retains all $429$ profiles and the complete $K$-versus-word-run contingency
in the raw atlas.

The operational manifest is
[`PPA-p1-01_summary.md`](../../../../working_data/plateau-polynomial-atlas/PPA-p1-01_summary.md).
Its raw profile, row, extrema, event, checkpoint, wrapper, and log artifacts
share prefix `working_data/plateau-polynomial-atlas/PPA-p1-01`. The profile
CSV SHA-256 is
`39bc2d16220c7a1774e2ca31ddef0bc04fbfe812ee11e0ca2dbf8fd66ba0ae39`.
Implementation is `tools/probe_ppa_atlas.py`; the five focused tests in
`tests/test_probe_ppa_atlas.py` passed, as did the targeted Ruff check.

This entry records an exact finite probe outcome. It does not infer an
asymptotic plateau distribution, integral realizability of any survivor, or
a carrier-fiber exclusion. PPA-2 and the high-$u$ phases remain unauthorized.

## Entry 4: Modular-Window Explorer Added

**Status: implementation completed 2026-08-31; reuses PPA-1 data; no new
probe outcome.**

An interactive Bokeh notebook now orders every canonical word on a selected
PPA-1 row by its binary integer value and aligns four exact coordinates:
$K(L)$, the support size of $\nabla L$, active length-$s$ windows, and active
windows whose signed defect sum cancels. Here $s=z^{-1}\pmod u$, and the
implementation audits

```math
K(L)=1+\#\{\text{active interior }s\text{-windows}\}
       -\#\{\text{cancelled active interior }s\text{-windows}\}.
```

The default row is $(n,u,z)=(12,7,5)$, with $s=3$ and $66$ canonical
profiles. The notebook exposes every exact row through $n=18$ from one
editable row tuple. It also provides linked scatter panels, exact hover
witnesses, row-conditioned correlations, and a low-$K$ witness table.

The notebook is
`notebooks/nb explainers/ppa-window-atlas.ipynb`. Pure arithmetic-window
logic is in `collatz/plateau_windows.py`, focused tests are in
`tests/test_plateau_windows.py`, and the required standalone Bokeh PNG
companion is `tools/generate_ppa_window_plots.py`. The notebook reads the
existing PPA-1 profile CSV and writes no data. No later PPA phase or carrier
recomputation is authorized by this implementation.
