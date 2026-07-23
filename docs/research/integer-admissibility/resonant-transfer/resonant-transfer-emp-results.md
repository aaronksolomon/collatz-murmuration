# Resonant Transfer Empirical Results

Date: 2026-07-22  
Status: reviewed finite evidence; no uniform legal-rigidity theorem claimed

This file follows the empirical-results requirements of
[`results-file-standard.md`](../../results-file-standard.md).  It contains
only durable findings that materially constrain future Resonant Transfer
theory.  Exact finite certificates promoted as mathematical results remain in
[`resonant-transfer-results.md`](./resonant-transfer-results.md); in
particular, the first exact height-two legal-loss wall crossing is RT-R11 and
is not duplicated here.

## RT-E1 — Finite interval-hull exclusion hierarchy

**Status: Empirical — exhaustive on the stated finite population.**

**Question and definitions.**  For each CBR-E2 repayment circuit, form every
proper cyclic RT-R10 interval residual, combine the resulting endpoint lower
bounds through radius $R$, and let $R_{\min}$ be the first radius at which the
exact weighted lower gap is positive.  A base-positive circuit has
$R_{\min}=0$.

**Domain.**  The input is exactly the completed 5,874-record CBR-E2 structural
population.  It contains 5,852 base-positive records and all 22 recorded
negative-base-gap records, including the two $(65,41)$ signed-first-lift
survivors.  This is not an exhaustive language of all legal bridges.

**Method.**  `tools/probe_rt_interval_hull.py` uses exact integer interval
elimination and exact algebraic sign certification at $\alpha=2^{1/u}$.
Every maximizing interval witness and simultaneous endpoint bound is retained.
The detached reproduction command is:

```text
screen -dmS ia_rt_interval_hull_20260722 /bin/zsh working_data/resonant_transfer/run_rt_interval_hull_20260722.zsh
```

**Finding.**  All 22 negative-base-gap records are excluded.  The complete
radius distribution on the input population is

```math
\#\{R_{\min}=0\}=5{,}852,\quad
\#\{R_{\min}=1\}=17,\quad
\#\{R_{\min}=2\}=2,\quad
\#\{R_{\min}=4\}=2,\quad
\#\{R_{\min}=6\}=1.
```

The $(65,41)$ records 2770 and 2841 have $R_{\min}=4$ and $R_{\min}=6$,
respectively.  Their final certified lower gaps are
$0.0688118534\ldots$ and $0.2356300100\ldots$.

**Research significance.**  Fixed-radius motif matching is too narrow even on
the current residual: the two most difficult records require different
depths.  The monotone interval hull is therefore the relevant finite object
for a window-descent or local-potential theorem.

**Artifacts.**

- [summary](../../../../working_data/resonant_transfer/rt_interval_hull_20260722_summary.md)
- [classifications](../../../../working_data/resonant_transfer/rt_interval_hull_20260722_records.csv)
- [certificates](../../../../working_data/resonant_transfer/rt_interval_hull_20260722_certificates.jsonl)
- [metadata](../../../../working_data/resonant_transfer/rt_interval_hull_20260722_metadata.json)
- [log](../../../../working_data/resonant_transfer/rt_interval_hull_20260722.log)

**Boundary.**  This entry supplies no row-uniform radius, no pin-perfect
classification, and no exclusion outside the 5,874-record population.

## RT-E2 — Short-decoder stratification of the first legal sheet language

**Status: Empirical — exhaustive on the stated finite/template domains.**

**Question and definitions.**  Apply the RT-R9 no-wrap decoder to a legal
noncoprime source language.  Record the first failed condition among centered
code-sum divisibility, carry range, cyclic integration, and constant
intercept; independently compare acceptance with the direct RT-R6 cofactor
class.

**Domain.**  The source inventory contains 7,392 exact legal tuples:

- all 6,614 ordered $d=2$ pairs from the height-two languages on $(5,3)$,
  $(8,5)$, and $(13,8)$;
- all eight $d=3$ tuples over the $(5,3)$ language;
- all 217 tame $d=5$ repeated-background and single-replacement sources over
  $(8,5)$; and
- all 553 corresponding wild $d=13$ sources.

The last two families are exhaustive only within their declared templates.

**Method.**  `tools/probe_rt_legal_source_inventory.py` constructs each source
with exact integer sheet, cylinder, obstruction, augmentation, and block-loss
data.  `tools/probe_rt_short_carry_decoder.py` then applies RT-R9.13--RT-R9.15
in exact integer arithmetic.  The detached reproduction commands are recorded
in the linked summaries.

**Finding.**  Every source satisfies $4C_H^{\mathrm{sh}}<D_0$, and decoder
acceptance agrees with the direct cofactor class on all 7,392 records.  The
first-stage counts are

| Decoder outcome | Sources |
|---|---:|
| centered-difference sum failure | 3,944 |
| carry-range failure | 3,332 |
| nonconstant intercept | 10 |
| constant intercept | 106 |

All 106 acceptances are repeated constant-block tuples.  The 10 deepest
heterogeneous near-hits are exhaustive $d=2$ pairs over $(13,8)$ with
$C_H^{\mathrm{sh}}=1$.  Their intercept oscillations are 17,941 in six
orientations and 11,417 in four.

RT-R13 later closes all ten cases uniformly: every one has decoded carry
$c=\pm1$, whereas every legal constant seam requires $c\in4\mathbb Z$.

The companion bounded carry/lift-image classification also finds exactly 106
closed walks, all constant proper powers.  Its 7,392 reduced-class groups are
singleton fibers, so that particular lift-image screen cannot test
representative multiplicity.

**Research significance.**  The decoder is computationally faithful to the
RT-R6 cofactor obstruction, and the finite residual reaches the intercept
condition rather than failing only at congruence.  At the same time, the
singleton-fiber diagnosis identifies why that first language could not test
the central representative-lift question.

**Artifacts.**

- [source summary](../../../../working_data/resonant_transfer/rt_legal_source_inventory_20260722_summary.md)
- [source records](../../../../working_data/resonant_transfer/rt_legal_source_inventory_20260722_records.jsonl)
- [decoder summary](../../../../working_data/resonant_transfer/rt_short_carry_decoder_20260722_summary.md)
- [decoder records](../../../../working_data/resonant_transfer/rt_short_carry_decoder_20260722_records.csv)
- [decoder failures](../../../../working_data/resonant_transfer/rt_short_carry_decoder_20260722_failures.jsonl)
- [carry/lift summary](../../../../working_data/resonant_transfer/rt_legal_carry_graph_20260722_summary.md)
- [lift groups](../../../../working_data/resonant_transfer/rt_legal_carry_graph_20260722_lift_groups.jsonl)
- [inventory log](../../../../working_data/resonant_transfer/rt_legal_source_inventory_20260722.log)
- [decoder log](../../../../working_data/resonant_transfer/rt_short_carry_decoder_20260722.log)

**Boundary.**  Absence of a heterogeneous closure is established only on the
displayed exhaustive/template language.  Singleton lift fibers are a
limitation of that language, not evidence for general lift-image rigidity.

## RT-E3 — Upper-convergent motif-transport calibration

**Status: Empirical — sampled.**

**Question and definitions.**  Test whether the local signatures extracted
from the two $(65,41)$ first-lift survivors remain selective on the next upper
convergent $(485,306)$, and whether exact fully decorated motif keys are
realized there.

**Domain.**  The run uses 10,000 seeded, unique, primitive, exact-height-two
legal bridges on $(485,306)$ with random seed `20260722`.  Of these, 3,913
are excluded by R5 and 6,087 have positive repayment response.

**Method.**  `tools/probe_rt_c6_motif_transport.py` constructs exact
contracted circuits, matches mechanically transported signatures, checks
complete RT-C1 keys, and applies the literal RT-R7 descent.  Reproduction:

```text
screen -dmS ia_rt_c6_transport_20260722 /bin/zsh working_data/resonant_transfer/run_rt_c6_motif_transport_20260722.zsh
```

**Finding.**  Every one of the 6,087 positive-response circuits matches the
coarse transported signature, producing 218,799 embeddings.  The coarse
signature is therefore nonselective on this conditioned sample.  Exactly 976
embeddings reproduce a complete RT-C1 key; all lie in signature family `13`
and descend from source labels `(2770,6)`, `(2770,8)`, `(2770,11)`, and
`(2841,26)`.  No sampled circuit is pin-perfect.

All 6,087 literal descents stop at depth zero with a negative initial cap.
Because the input was already selected to have nonintegral positive response,
this is a selection tautology rather than descent-depth evidence.

**Research significance.**  The result rejects the coarse motif quotient as a
useful guide for volume enlargement while showing that one fully decorated
motif family genuinely transports to the next upper convergent.

**Artifacts.**

- [summary](../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_summary.md)
- [attempts](../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_attempts.csv)
- [matched bridges](../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_bridges.jsonl)
- [embedding certificates](../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_embeddings.jsonl)
- [metadata](../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_metadata.json)
- [log](../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722.log)

**Boundary.**  Sampling establishes neither non-realizability nor a uniform
pin radius.  The zero-depth outcomes do not support rapid descent.

## RT-E4 — Injective common-suffix collision pilots

**Status: Empirical — exhaustive on the stated finite prefix languages.**

**Question and definitions.**  Search for two distinct legal prefixes having
the same endpoint height and scaled partial defect modulo $2^M D_0$.
Appending one common zero suffix would turn such a pair into distinct complete
legal representatives of one reduced class.

**Domain.**  Both searches use reduced row $(65,41)$:

| Height cap | Prefix length | Complete legal prefixes |
|---:|---:|---:|
| 1 | 26 | 944,784 |
| 2 | 21 | 1,534,626 |

**Method.**  `tools/probe_rt_reduced_class_collisions.py` streams every legal
prefix and hashes its exact endpoint/residue state.  Both runs use exact
integer arithmetic and retain any collision certificate immediately.
Reproduction commands are recorded in the linked summaries.

**Finding.**  Every state is distinct in both languages.  Thus there are zero
certified pairs under this sufficient common-suffix construction.

**Research significance.**  The negative result rules out straightforward
volume enlargement of the common-suffix strategy.  A useful representative
collision search must allow different suffix completions or work directly
with complete reduced-code fibers.

**Artifacts.**

- [height-one summary](../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h1_20260722_summary.md)
- [height-one metadata](../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h1_20260722_metadata.json)
- [height-one collisions](../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h1_20260722_collisions.jsonl)
- [height-two summary](../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h2_20260722_summary.md)
- [height-two metadata](../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h2_20260722_metadata.json)
- [height-two collisions](../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h2_20260722_collisions.jsonl)
- [height-one log](../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h1_20260722.log)
- [height-two log](../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h2_20260722.log)

**Boundary.**  The state equality is sufficient but not necessary for two
complete bridges to share a reduced class.  The result does not establish
injectivity of the complete reduced-code map.

## RT-E5 — Complete reduced-code fiber contrast

**Status: Empirical — exhaustive on the stated finite languages and cycle
length.**

**Question and definitions.**  Enumerate complete endpoint-zero height-two
languages, group their bridges by

```math
\chi_{\mathrm{sh}}(K)
=
[\mathsf U^{-1}\Delta_0(K)]_{D_0},
```

apply the RT-R9 decoder to every unordered code pair with centered distance at
most $2C_2^{\mathrm{sh}}$, and search the exact affine-potential recurrence
for primitive heterogeneous cycles through length 13.

**Domain.**  The three languages are exactly

```math
K_0=K_{u_0}=0,\qquad
0\le K_s\le2,\qquad
K_{s+1}\le K_s+\epsilon_s
```

on $(n_0,u_0)=(27,17)$, $(29,18)$, $(31,19)$, and $(34,21)$.  Their
short-carry bounds are 3, 2, 2, and 2, respectively, and every row satisfies
the no-wrap inequality.  Every legal bridge is enumerated; no sampling is
used.

**Method.**  `tools/probe_rt_reduced_code_fibers.py` uses a legality-aware
depth-first generator rather than scanning all raw interior words.  It
computes losses, codes, cylinder pairs, carries, potentials, and intercepts in
exact integer arithmetic.  For a fixed intercept $q$, the cycle search uses

```math
\delta_j=q+D_0r_j+\mathsf Uc_j,
\qquad
r_{j+1}=r_j+c_j,
\qquad
|c_j|\le C_2^{\mathrm{sh}},
```

and exhausts every primitive return to $r=0$ through length 13.  The three
reproduction commands are recorded in the consolidated summary.

**Finding.**  Every displayed loss is distinct.  The code statistics are:

| Reduced row | Legal bridges | Distinct codes | Non-singleton fibers | Decoder-reaching pairs |
|---|---:|---:|---:|---:|
| $(27,17)$ | 74,709 | 74,522 | 187 | 3,593 |
| $(29,18)$ | 209,034 | 209,034 | 0 | 432 |
| $(31,19)$ | 567,693 | 567,693 | 0 | 184 |
| $(34,21)$ | 2,455,272 | 2,455,272 | 0 | 956 |

At $(27,17)$ every non-singleton fiber has size two.  Its same-fiber loss
differences are $kD_0$, where

```math
k\in\{-16,-12,-8,-4,8,12,16,20,24,28\}.
```

Every decoder-reaching pair on all three rows has nonconstant intercept.  The
exact potential searches find no primitive heterogeneous closure of length
$2\le d\le13$.

**Research significance.**  The $(27,17)$ language is the first completed RT
source language with multiple legal decorated representatives of one reduced
class.  The three larger languages are nevertheless code-injective, so
multiplicity is not controlled by raw language size.  The contrast points
toward reduced-denominator and legal-spectrum structure, while the
$(27,17)$ fibers provide an actual legal lift image for future carry-graph
work.

RT-R13 subsequently places all four rows strictly below the exact
height-two four-quantum closure wall. These remain exact reduced-code
spectrum findings, but none of the fibers can support a heterogeneous
cofactor closure.

**Artifacts.**

- [consolidated summary](../../../../working_data/resonant_transfer/rt_reduced_code_fibers_20260722_summary.md)
- [$(27,17)$ fibers](../../../../working_data/resonant_transfer/rt_reduced_code_fibers_27_17_20260722_fibers.jsonl)
- [$(27,17)$ metadata](../../../../working_data/resonant_transfer/rt_reduced_code_fibers_27_17_20260722_metadata.json)
- [$(29,18)$ metadata](../../../../working_data/resonant_transfer/rt_reduced_code_fibers_29_18_20260722_metadata.json)
- [$(31,19)$ metadata](../../../../working_data/resonant_transfer/rt_reduced_code_fibers_31_19_20260722_metadata.json)
- [$(34,21)$ metadata](../../../../working_data/resonant_transfer/rt_reduced_code_fibers_34_21_20260722_metadata.json)

**Boundary.**  The absence result applies only to height two on the four
displayed rows and to primitive cycles of length at most 13.  It does not
establish that $(27,17)$ is the first row with a non-singleton fiber, that
larger fibers cannot occur, or that no longer heterogeneous cycle closes.

## RT-E6 — Local fiber-equation transfer to $(46,29)$

**Status: Empirical — exhaustive on the stated finite window language.**

**Question and definitions.**  The 187 $(27,17)$ fibers in RT-E5 differ only
inside contiguous windows of lengths 13, 14, or 15.  Test whether a pair of
legal $(46,29)$ bridges can satisfy

```math
\Delta_0(K')-\Delta_0(K)=kD_0
```

while agreeing outside a window at one of those three support lengths.

**Domain.**  The pass uses every interval of length 13, 14, or 15 on the
height-two reduced row $(46,29)$ and every pair of exterior boundary heights
that admits a common legal prefix and suffix.  This gives 45 windows and 333
globally completable boundary cases.

**Method.**  `tools/probe_rt_local_fiber_windows.py` enumerates every legal
internal height word at fixed boundary heights and hashes its exact local loss
numerator modulo $4D_0$.  A residue collision is reconstructed with one common
legal exterior and verified against the full bridge equation.  The method
first reproduces all 187 known $(27,17)$ fibers and their exact quotient set.
Reproduction:

```text
screen -dmS rt_local_fibers_46_29 /bin/zsh working_data/resonant_transfer/run_rt_local_fiber_windows_46_29_20260722.zsh
```

**Finding.**  The $(46,29)$ pass examines 16,300,071 legal segment paths.  It
finds zero local residue collisions modulo $4D_0$, hence zero reconstructed
full fibers at support lengths 13--15.

**Research significance.**  The complete $(27,17)$ fiber mechanism does not
transport to the next near-resonant row at its observed support scale.  This
rules out a fixed length-15 local-replacement explanation and moves the open
fiber question toward either growing support, disconnected support, or a
row-specific spectral identity.

RT-R13 subsequently places $(46,29)$ below the exact height-two
four-quantum closure wall. The local noncollision remains an exact fiber
fact, but further enlargement of this mechanism is no longer relevant to
height-two closure.

**Artifacts.**

- [summary](../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722_summary.md)
- [window census](../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722_windows.csv)
- [fiber certificates](../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722_fibers.jsonl)
- [metadata](../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722_metadata.json)
- [log](../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722.log)

**Boundary.**  The result does not test replacement windows longer than 15,
two or more disconnected difference windows, or arbitrary pairs among the
831,061,215 complete height-two bridges on $(46,29)$.
