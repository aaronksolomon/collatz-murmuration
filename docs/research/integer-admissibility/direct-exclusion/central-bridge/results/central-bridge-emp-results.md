# Central Bridge Empirical Results

Date: 2026-07-19

Status: canonical direction-shaping empirical-results surface

Only empirical findings durable enough to shape the IA program belong here.
Each promoted finding must state its exact finite or sampled domain, method,
integer-arithmetic model, raw artifact paths, reproducibility command, and
claim boundary.  Routine runs, evolving envelopes, and exploratory plots stay
in the active work ledger and the consolidated summaries under
`working_data/central_bridge_falsification/`.

## Finding Register

- [CBR-E1 — Exact adversarial deficit panels through $n=300$](#cbr-e1--exact-adversarial-deficit-panels-through-n300)
- [CBR-E2 — Targeted low-height repayment residual on sampled rows through $n=600$](#cbr-e2--targeted-low-height-repayment-residual-on-sampled-rows-through-n600)

## CBR-E1 — Exact Adversarial Deficit Panels Through $n=300$

**Status: Exact sampled empirical finding.**

Three exact-integer panels tested the RBN-R7 boundary divisor condition using

```math
G_D(Q)=\gcd\!\left(D,\operatorname{cont}[QW_2]_{X^u=2}\right),
\qquad
\mathfrak d_D(Q)=D/G_D(Q).
```

The exhaustive calibration contains every maximum-root nonzero legal bridge
in the coprime positive-$D$ IA strip through $n=22$: 72,168 records on 19
rows.  The sampled panels use seed `20260719`, deterministic singletons, and
seeded interval, sparse, tall, dense, and quantized-jump generators.  The
seven-anchor panel requested 500 stochastic bridges per class at
$n=40,60,80,120,160,220,300$ and retained 16,022 unique bridges.  The broad
grid requested 100 per class on the closest positive-$D$ coprime row at every
$40\le n\le300$ and retained 142,770 unique bridges.

Across all three panels, the independently computed Knight-evaluation and
repayment-content gcds agreed on every record.  No record had
$\mathfrak d_D=1$, and no record passed the separate full bridge
integer-admissibility test.  The broad grid had 7,492 nontrivial gcd records
(`5.2476%`) distributed across 168 of 261 rows and all six retained
morphologies.  Its best normalized record had

```math
(n,u,K,M)=(55,34,19,3),
\qquad
G_D=99{,}391,
\qquad
\frac{\log_2\mathfrak d_D}{\log_2D}=0.6931642521\ldots.
```

The anchor panel's 57 nontrivial gcd records occurred only at $n=40,80,300$;
the other four anchor rows had gcd one throughout.  Thus sparse cross-scale
anchor comparisons are confounded by row-specific denominator arithmetic.
The grid is the appropriate current sampled baseline for comparing bridge
morphologies.

**Arithmetic model.**  Bridge legality, boundary coefficients, cyclic
repayment product, contents, modular Knight evaluation, gcds, deficits, and
the separate full bridge congruence are computed with exact Python integers.
Only displayed logarithms and normalized ratios are floating renderings.

**Artifacts and reproduction.**  The consolidated factual report, exact
domains, raw CSVs, metadata, logs, scripts, and commands are linked from
[`admissibility_deficit_multi_run_summary.md`](../../../../../../working_data/central_bridge_falsification/admissibility_deficit_multi_run_summary.md).
The governing probe is `tools/probe_adversarial_admissibility_deficit.py`.

**Boundary.**  The exhaustive claim stops at $n=22$.  Every larger panel is a
deterministic seeded sample from the stated generators on the stated rows.
Zero hits do not prove nonexistence, the normalized ratio is not asserted to
have asymptotic meaning, and observed morphology counts do not define a
probability law.

### CBR-R5 residual reclassification

The 142,770-record broad grid was subsequently re-scored by the exact
necessary CBR-R5 profile inequality

```math
3^{m_{\max}}D
<2^{n+1}\lVert Q_L^\partial\rVert_1.
```

Exact arithmetic certifies 84,828 records as nonadmissible by violation of
this inequality and leaves 57,942 not excluded by it.  The coarser CBR-R5.5
$(K,M)$ envelope certifies 48,699.  There were no reconstruction or identity
failures.  The exact-profile counts by retained generator label are:

| class | records | CBR-R5 excluded |
|---|---:|---:|
| singleton | 16,399 | 16,399 |
| interval | 23,226 | 23,096 |
| sparse | 25,231 | 25,218 |
| dense | 26,100 | 17,772 |
| quantized | 26,099 | 2,343 |
| tall | 25,715 | 0 |

No record with $K\le5$ remains after the exact-profile test.  The
not-excluded population contains 2,623 records with $M\le2$, comprising
2,429 height-two and 194 height-one records.  These are finite classifications
of the sampled CBR-E1 population; `not excluded` does not mean admissible.

The exact derived rows, witnesses, metadata, detached log, and reproduction
command are linked from
[`cbr_r5_residual_grid_n40_n300_20260719_summary.md`](../../../../../../working_data/central_bridge/cbr_r5_residual_grid_n40_n300_20260719_summary.md).
The tested implementation is `tools/probe_cbr_r5_residual.py`.

## CBR-E2 — Targeted Low-Height Repayment Residual on Sampled Rows Through $n=600$

**Status: Exact sampled empirical finding.**

The panel directly generated legal bridges of exact height $M=1$ or $M=2$
on the closest positive-$D$ coprime row at every $40\le n\le300$.  It used
seed `20260719`, 100 requests per row from each of six declared sparse, dense,
sticky, and reset height-capped policies, and exact deduplication within each
row.  Of 156,600 attempts, 155,220 unique exact-height bridges remained.

The exact CBR-R5 source-profile condition first certified 142,330 records as
nonadmissible.  For the 12,890 not excluded by CBR-R5, the panel computed the
full exact repayment product and inverse-boundary vector.  CBR-R7 response
sign certified another 9,151 records: their response was not coefficientwise
positive and hence could not represent a least-period admissible low-height
bridge.  The remaining 3,739 records had coefficientwise positive response
and the exactly equivalent strict octave ordering.  The combined CBR-R5/CBR-R7
filters therefore certify 151,481 of 155,220 unique sampled bridges
(`97.59%`).

The positive-response residual contains 862 height-one and 2,877 height-two
records.  Exactly 260 have nontrivial
$G_D=\gcd(D,\operatorname{cont}[Q_L^\partial W_2])$, but none has $G_D=D$.
There are zero boundary-congruence hits, zero full bridge hits, zero gcd
identity failures, and zero positivity/octave-equivalence failures.  The best
normalized divisor deficit is $0.8571243752\ldots$ at
$(n,u,M,K,G_D)=(43,27,1,14,53)$.

**Arithmetic model.**  Bridge legality, exact height, primitivity, canonical
boundary coefficients, CBR-R5 inequalities, repayment products, inverse
boundary vectors, signs, modular Knight evaluation, contents, gcds, deficits,
and bridge congruences use exact Python integers.  Only displayed logarithms
and normalized ratios are floating renderings.  Full response products and
scaled inverse vectors are retained for every CBR-R5 survivor.

**Artifacts and reproduction.**  The raw CSV, exact response JSONL, metadata,
log, and detached command are linked from
[`cbr_r7_low_height_n40_n300_20260719_summary.md`](../../../../../../working_data/central_bridge/cbr_r7_low_height_n40_n300_20260719_summary.md).
The tested implementation is `tools/probe_cbr_r7_low_height.py`; the launch
script is
`working_data/central_bridge/run_cbr_r7_low_height_n40_n300_20260719.zsh`.

### Factor-conditioned larger-row expansion

A second panel screened the closest positive-$D$ coprime row at every
$301\le n\le600$ by the exact normalized portion of $D$ supported on primes
at most $10{,}000$.  It selected the top four rows in each fixed band of
width 50, then requested 1,000 bridges from each of the same six exact-height
generator classes on the resulting 24 rows, using seed `20260720`.

All 144,000 generated bridges were unique.  CBR-R5 excluded 138,300; CBR-R7
response sign excluded another 3,565; and 2,135 positive responses remained.
Of those, 2,111 occur at $(n,u)=(317,200)$, 23 at $(303,191)$, and one at
$(509,321)$.  Only four positive records have nontrivial $G_D$, all on the
first of those rows, and none has $G_D=D$.  The best normalized divisor
deficit is $0.9588589011\ldots$, with $G_D=6{,}791$.  There were zero
boundary-congruence hits, zero full bridge hits, and zero verification
failures.

The complete row screen, exact selection rule, raw outputs, detached log, and
reproduction links are consolidated with the first panel in
[`cbr_r7_low_height_multi_run_summary.md`](../../../../../../working_data/central_bridge/cbr_r7_low_height_multi_run_summary.md).
The larger-row implementation is
`tools/probe_cbr_r7_factor_conditioned.py`.

### Exact structural enrichment of the positive residual

An exact derived pass reconstructed the CBR-R9 contracted circuits and
CBR-R10 layer chords of all 5,874 positive records from the two panels.  It
contains 407,037 contracted edges and 240,973 layer intervals.  Of the edges,
88.47% have $m_i\le3$, 78.35% have both adjacent span lengths at most three,
and none has $m_i>10$.  There are 1,353 observed transition types after
retaining $(m_i,m_{i+1},\nu_i,\alpha_i,q_{s_{i+1}})$ and the exact height
transition.

Only 1,254 layer intervals (`0.5204%`) have
$\gcd(D,D_k^{\mathrm{ch}})>1$.  The 264 positive records with $G_D>1$
produce 265 distinct-prime checks: 113 are represented in the order spectrum
of an actual individual layer chord and 152, across 151 bridges, are not.
Consequently the proposed empirical single-chord localization of every shared
repayment prime is false.  In particular, none of the four $(317,200)$ shared
factors $2{,}593$ or $6{,}791$ is explained by an individual layer chord.

There were zero contraction, signed-closure, chord-resonance, or adjacent
octave-discrepancy verification failures.  Exact circuits, signed factors,
chords, shared-prime classifications, aggregate transition counts, metadata,
and the reproduction command are linked from
[`cbr_low_height_structure_20260720_summary.md`](../../../../../../working_data/central_bridge/cbr_low_height_structure_20260720_summary.md).
The tested implementation is `tools/probe_cbr_low_height_structure.py`.

### Exact multi-chord and prime-local decomposition

For each of the 265 shared-prime cases, a second exact derived pass evaluated
the actual weighted layer-chord contributions modulo $p$ and found a
minimum-cardinality subset cancelling the anchor $2^M$.  The minimum is one
chord in 228 cases, two in 30, three in five, and four in two.  Thus every
sampled cancellation has a witness using at most four actual weighted chords,
although this does not assert that the chosen subset is itself a legal
bridge.  Of the 152 cases not represented by an individually resonant chord,
115 still admit a one-contribution anchor cancellation; the two notions are
distinct.

The four $(317,200)$ cases require two or three chords.  The $p=6{,}791$ case
has minimum selected lengths $[2,6]$.  The three $p=2{,}593$ cases have
minimum selected lengths $[1,1]$, $[3,1]$, and $[1,1,4]$.

At the prime-local circuit level, 191 cases have
$v_p(G_D)=v_p(D)$ and 74 have partial depth.  The partial cases split as 18
with valuation pair $(1,2)$, 48 with $(1,3)$, and eight with $(2,3)$; every
one has homogeneous reduced recurrence and no zero reduced amplitude.  All
265 exact amplitude divisions and all reduced transition congruences verify.

The prime-case CSV, complete exact witnesses, metadata, empty failure stream,
log, and reproduction command are linked from
[`cbr_multi_chord_20260720_summary.md`](../../../../../../working_data/central_bridge/cbr_multi_chord_20260720_summary.md).
The tested implementation is `tools/probe_cbr_multi_chord.py`.

### Exact span–pin and unit-skeleton census

An exact derived pass combined both CBR-R14 pins on all 407,037 contracted
edges.  The least positive CRT amplitude is one on 29,640 edges (`7.2819%`),
at least two on 377,397 (`92.7181%`), and at least three on 344,952
(`84.7471%`).  The complete adjacent pin data produces 17,023 transition
types.  The three unit-amplitude motifs occur on 28,451 edges (`6.9898%`),
and no bridge has a cyclic unit-motif run longer than three.  There are zero
exact nonempty proper neutral contracted segments.

The pass evaluated the provisional universal span–pin target by reducing
each gap to an integer polynomial modulo $\alpha^u-2$ and certifying its sign
at the exact positive root.  Of 5,874 records, 5,844 gaps are positive and 30
are negative, with no zero or uncertain result.  The negative cases occur
only on $(46,29)$, $(65,41)$, and $(317,200)$, with counts 12, 17, and one.
This supplies exact counterexamples to the universal target as recorded in
CBR-C2.

Restoring every pin to its actual Knight exponent makes eight of the 30 gaps
positive.  The remaining 22 negative cases are all height two: nine on
$(46,29)$ and 13 on $(65,41)$.  The complete edge rows, transition aggregate,
certified intervals, witnesses, logs, and commands are linked from
[`cbr_span_pin_20260720_summary.md`](../../../../../../working_data/central_bridge/cbr_span_pin_20260720_summary.md)
and
[`cbr_span_pin_orientation_20260720_summary.md`](../../../../../../working_data/central_bridge/cbr_span_pin_orientation_20260720_summary.md).
The tested implementations are `tools/probe_cbr_span_pin.py` and
`tools/probe_cbr_span_pin_orientation.py`.

**Boundary.**  These are deterministic seeded samples from the six declared
generators, not enumerations or probability models.  The larger-row factor
screen is exact only through prime $10{,}000$ and is not a full factorization
of $D$.  A positive response, octave ordering, nontrivial gcd, or survival of
CBR-R5 is only a necessary condition and does not imply admissibility.
Nothing is claimed outside the stated rows or generated populations.
