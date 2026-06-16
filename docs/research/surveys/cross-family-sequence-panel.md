# Cross-Family Sequence Panel

## Purpose

This note records the first panel artifact for the broadened sequence-structure
survey.  The panel is deliberately word-level: every family contributes parity
words with provenance, and the shared summary keeps row, block, weighted-floor,
and residue fields beside one another before another narrow theorem target is
chosen.

The first builder is:

- `tools/sequence_structure_panel.py`

It currently joins:

- promoted rational controls, including the ordinary `11010` bridge word;
- the same `11010` parity word as a generalized `3x+5` integral bridge;
- AB / upper-mechanical fixed-row controls;
- random fixed-row ordinary Collatz words;
- exact primitive small-row necklaces;
- low-offset generalized `mx+d` row-guided hits;
- reconstructed integer near-return words from retained survey reports.

## Starter Commands

The small default panel avoids large scans:

```bash
uv run python tools/sequence_structure_panel.py
```

The first integer-facing panel should add retained above-seed reports rather
than rerun the long scans:

```bash
uv run python tools/sequence_structure_panel.py \
  --ab-row 65,41 \
  --ab-row 149,94 \
  --sample-row 65,41 \
  --sample-row 149,94 \
  --samples-per-row 100 \
  --near-return-case '65,41=tmp/integer_near_cycles/profile_row_65_41_20bit_ab.md' \
  --near-return-case '149,94=tmp/integer_near_cycles/profile_row_149_94_30bit_ab.md' \
  --generalized-row 5:7,3 \
  --cohort-only \
  --top 2
```

The report files under `tmp/integer_near_cycles/` are retained working outputs,
not a committed research dataset.  The panel reconstructs full words from the
printed seed rows with the same row-target near-return rule used by the survey.

## Shared Fields

The compact terminal table currently records:

| lens | fields |
|---|---|
| identity | family, source, map parameters, truncated parity word |
| row | $(n,u)$ and denominator factor or bit-size label |
| block | local-minimum count, extra-zero count, run-pair alphabet |
| floor | minimum rational cycle coordinate, AB-floor ratio, weighted loss |
| residue | absorbed denominator gcd and remaining denominator |
| trajectory | near-return score and relative endpoint gap when present |

The builder now prints a cohort summary before the word-level drill-down.  Use
`--cohort-only` for larger random-sample runs where the cohort medians are the
research object and individual sampled words would drown out the comparison.

The first builder leaves richer columns such as full run-pair profiles, exact
cyclic numerator vectors, primewise residue statistics, and Hercher reciprocal
loads for follow-up tools or exports when a comparison actually needs them.

## Initial Reading

The panel already separates several roles that were easy to blur:

1. Rational controls demonstrate that parity-word closure over
   $Q_{\text{odd}}$ is ambient geometry, not integer admissibility.
2. The ordinary `11010` word and its generalized `3x+5` bridge version make the
   offset/divisibility distinction visible on one word.
3. Exact small rows show a full local block/floor ordering cheaply.
4. The first reconstructed integer near-return witnesses sit beside same-row AB
   controls with visible extra-zero and run-pair differences rather than only a
   scalar AB ratio.
5. The `m=5`, `(7,3)` generalized hit row supplies positive closures in a nearby
   system instead of only ordinary `3x+1` non-hits.

That is enough to justify the panel as the next comparison surface, but not yet
enough to promote a single statistic.  The next pass should compare cohorts,
not only hand-picked rows:

- integer near-return survivors versus random fixed-row words on rows
  $(65,41)$ and $(149,94)$;
- exact ordinary rows small enough to enumerate;
- all low-offset hits in the small `m=5` rows `(5,2)` and `(7,3)`;
- the factor-rich scaled generalized row `(14,6)` only after the small baseline
  is in hand.

The first `100`-sample cohort run on rows $(65,41)$ and $(149,94)$ gives a
clearer provisional read:

- integer near-return witnesses sit well above random fixed-row medians in
  AB-floor ratio and below them in weighted-loss bits;
- they remain far below the AB control, so they are not simply mechanical-word
  copies;
- their log-walk range is narrower than the random median on both rows;
- they do not show denominator absorption in these retained top witnesses, so
  the sequence-structure lead still has to pass through a separate finite
  residue filter.

## Analytic Residue Handoff

The panel fields make the next analytic pilot concrete.  After one structured
ordinary word family is selected from the panel, choose one prime-power factor
$p^a\mid D$ and compare

```math
\rho_k(b)\pmod{p^a}
```

for that family against same-row fixed-weight controls.  The first statistic
should be finite and explicit: zero-hit rate, absorbed denominator factors, and
nontrivial Fourier coefficients of the residue pushforward.  Torus or broader
adelic language should explain that finite comparison rather than precede it.

The first exact fixed-row probe for that handoff is now
`tools/probe_residue_families.py`; its initial calibration is recorded in
`../torus-analytic/analytic-residue-bridge.md`.

## Generalized Factor Handoff

The panel now has a companion profiler for the generalized-cycle side:

- `tools/profile_generalized_factor_absorption.py`

The panel is still the right broad comparison surface.  It shows ordinary
integer near-return witnesses, random fixed-row controls, exact small rows, and
nearby `mx+d` cycle hits in one block/floor/residue table.  The generalized
factor profiler is narrower: it enumerates one fixed `mx+d` row, computes
rooted $\rho_m(b)$, records

```math
d_{\min}(b;m)
  =
  \frac{D_m(n,u)}
       {\gcd(D_m(n,u),\rho_m(b))},
```

and then checks which low $d_{\min}$ words actually realize parity-correct
positive cycles.

The first combined command for the cross-family surface with the factor-rich
row included is:

```bash
uv run python tools/sequence_structure_panel.py \
  --ab-row 65,41 \
  --sample-row 65,41 \
  --samples-per-row 25 \
  --exact-row 8,5 \
  --generalized-row 5:7,3 \
  --generalized-row 5:14,6 \
  --max-offset 101 \
  --top 8 \
  --cohort-only
```

The retained working output is
`tmp/cross_family_sequence_panel_with_m5_14_6_20260524.md`.

This run usefully separates roles:

- the sequence panel places `5x+d` witnesses beside ordinary row controls;
- the factor profiler decides whether the `5x+d` witnesses arise from
  recognizable denominator-factor absorption;
- the ordinary integer near-cycle obstruction remains outside the generalized
  row closure mechanism.
