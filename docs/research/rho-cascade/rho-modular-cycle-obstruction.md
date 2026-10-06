# Rho Modular Divisibility And Tail Probes

This note records the 2026-06-08 review of the Claude-generated dynamic
programming probes around the already-developed cyclic numerator $\rho$
program.  It is not a new derivation of the $\rho$ formalism, the dyadic
cascade, or the torus correction identity.  Those facts are established in the
documents listed below.

What this note adds is narrower: which Claude-generated probes survived review,
which claims were corrected, and what exact small-row checks are worth keeping.
The useful pieces are:

- exact modular counting for the necessary condition $D \mid \rho$;
- exact fixed-row raw moments of $\rho$ from the right-to-left cascade;
- low-$\rho/D$ tail structure as a symbolic candidate-scale diagnostic;
- exhaustive small-row certificates that recover only trivial cycle repetitions.

One generated probe was removed: `tools/probe_xi_distribution.py`.  It measured
formal candidate $\Xi/R$ from rational cycle coordinates, but that was already
known to be an identity, not a live statistic.  The nontrivial
correction-budget measurements remain in the integer-window probes, especially
`probe_xi_descent_obstruction.py`, `probe_correction_budget_bounds.py`, and
`probe_candidate_correction_distribution.py`.

## Established Inputs

This review depends on the following existing sources:

- [../cycle-bounds/cycles.md](../cycle-bounds/cycles.md) establishes the cyclic numerator convention used by
  `collatz.cycles.cyclic_numerator`, the denominator $D=2^n-3^u$, and the
  candidate coordinate identity $x(b)=\rho(b)/D$.
- [rho-dyadic-affine-cascade.md](rho-dyadic-affine-cascade.md) establishes the
  shifted-$\rho$ dyadic affine cascade as numerator-side structure and separates
  that structure from later denominator/residue overlays.
- [rho-fixed-row-cascade-analysis.md](rho-fixed-row-cascade-analysis.md)
  contains the active fixed-row cascade/moment analysis.  The moment probe in
  this note is a small exact-DP implementation check, not a new theory of
  fixed-row moments.
- [../torus-analytic/torus-cycle-closure-equation.md](../torus-analytic/torus-cycle-closure-equation.md) establishes
  the torus closure equation and the distinction between actual trajectory
  $\Xi/R$ and formal candidate-cycle coordinates.
- `tests/test_correction_budget.py` records the package-level guard that
  `candidate_cycle_xi_ratio(word)` is identically `1` for
  positive-denominator formal candidate words.

With that background, the modular DP below probes only the necessary
divisibility overlay $D \mid \rho$.  The row certificate then checks the
stronger integer-coordinate condition for the candidates it enumerates.

## Rejected Xi Distribution Probe

The removed `tools/probe_xi_distribution.py` attempted to measure how close a
symbolic word comes to the torus threshold $\Xi=R$ using formal rational cycle
coordinates.  That repeats the already-established formal-candidate identity
from `candidate_cycle_xi_ratio`, so the probe has no value as a distributional
test.

This does not invalidate actual integer-window $\Xi/R$ probes.  Those evaluate
supplied trajectory windows, where the coordinate scale is not the formal
cycle-coordinate scale and $\Xi/R$ is a real obstruction signal.

## Exact Modular DP

Tool: [tools/probe_rho_modular_dp.py](../../tools/probe_rho_modular_dp.py)

This is a finite-state modularization of the numerator recurrence already used
in the $\rho$ cascade work.  The DP builds words from right to left.  If a
right-prefix already has `m` one bits, prepending a one at position `p` adds

```math
\Delta = 3^m2^p \pmod D.
```

The state is `(ones_seen, rho_mod_D) -> count`, so the runtime is
$O(nuD)$ and the output count for `(u, 0)` is exact.

Corrected 2026-06-08 check:

| row | D | words | exact candidates |
|---|---:|---:|---:|
| (6,3) | 37 | 20 | 2 |
| (8,5) | 13 | 56 | 0 |
| (10,5) | 781 | 252 | 2 |
| (11,6) | 1,319 | 462 | 0 |
| (12,6) | 3,367 | 924 | 2 |
| (13,8) | 1,631 | 1,287 | 0 |
| (16,9) | 45,853 | 11,440 | 0 |
| (16,10) | 6,487 | 8,008 | 0 |
| (19,11) | 347,141 | 75,582 | 0 |
| (21,13) | 502,829 | 203,490 | 0 |
| (24,15) | 2,428,309 | 1,307,504 | 0 |

The zero rows are interesting, but the scope should be stated carefully:
these are selected rows under the current DP size limits, not a theorem for all
near-critical rows.  The positive rows in this table are the expected
alternating-step repetitions of the trivial `1` cycle.

## Row Certificate

Tool: [tools/probe_row_certificate.py](../../tools/probe_row_certificate.py)

The certificate enumerates rows with $D>0$ and bounded `comb(n,u)`, checks
$D \mid \rho$, and then calls `integral_parity_correct_coordinates` on the
candidate words.

The saved run reported 22 candidates through `n <= 28`, all in rows `(2k,k)`.
Those are the two alternating words in each row and encode repetitions of the
known trivial cycle.  No nontrivial positive integer cycles were found in the
enumerated scope.

This probe is useful as a guardrail: it catches any DP or orientation mistake
that would miss the trivial family, and it keeps the divisibility count separate
from the stronger integer-coordinate condition.

## Rho Cascade Moments

Tool: [tools/probe_rho_cascade_moments.py](../../tools/probe_rho_cascade_moments.py)

The coordinates $F$ and $G$ are from
[rho-dyadic-affine-cascade.md](rho-dyadic-affine-cascade.md) and
[rho-fixed-row-cascade-analysis.md](rho-fixed-row-cascade-analysis.md).  This
tool is only an exact fixed-row raw-moment implementation check: it computes
integer sums $\sum_b \rho(b)^r$ for `r <= 4`, then derives the displayed row
statistics.

For the larger checked near-critical rows, the row-conditioned mean of `G` is
slightly negative:

| row | E[G] | SD[G] |
|---|---:|---:|
| (24,15) | -0.0025 | 0.0124 |
| (27,17) | -0.0022 | 0.0066 |
| (28,17) | -0.0013 | 0.0080 |

This is a descriptive fixed-row fact, not a comparison to a positive
"theoretical mean".  The tool now prints the zero-$\rho$ reference scale only as
a scale check.

## Low-Rho Tail Structure

Tool: [tools/probe_rho_tail_structure.py](../../tools/probe_rho_tail_structure.py)

This probe measures cumulative bands $\rho \le K D$ for
`K in {1, 2, 5, 10}` and compares their AB floor ratio to the whole row.
The interpretation uses the established candidate-coordinate identity
$x_0=\rho/D$ from `../cycle-bounds/cycles.md` and `../torus-analytic/torus-cycle-closure-equation.md`: low
$\rho/D$ means the formal candidate coordinate at the chosen root is near unit
scale.  It does not mean symbolic $\Xi/R$ is varying.

The review corrected one summary bug: `floor_lift` now compares the widest
reported low-$\rho$ band (`K=10`) to the all-word mean once, instead of
averaging cumulative bands with repeated weights.

The current qualitative read is still useful but tentative:

- some rows have visible low-$\rho/D$ mass;
- some near-critical rows have no mass even up to `10D` in the checked sample;
- the AB floor lift is not obviously positive in the closed rows.

This is a candidate-scale and row-classification diagnostic, not a standalone
cycle obstruction.

## Current Takeaways

The most meaningful next work is not another symbolic $\Xi/R$ distribution.
Better directions are:

1. prove or classify small modular zero rows such as `(8,5)` modulo `13`;
2. extend modular DP row coverage while logging exact size limits and
   counterexamples;
3. connect the low-$\rho/D$ closed/open split to row arithmetic or to the
   shifted-$\rho$ cascade;
4. join exact modular candidates, when they exist, to the row certificate and
   integer-window correction-budget probes.

Related documents:

- [rho-dyadic-affine-cascade.md](rho-dyadic-affine-cascade.md)
- [rho-fixed-row-cascade-analysis.md](rho-fixed-row-cascade-analysis.md)
- [../torus-analytic/torus-cycle-closure-equation.md](../torus-analytic/torus-cycle-closure-equation.md)
- [../integer-supply/integer-tree-cylinder-program.md](../integer-supply/integer-tree-cylinder-program.md)
