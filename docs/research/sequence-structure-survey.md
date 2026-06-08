# Sequence Structure Survey

## Purpose

This note frames the broader exploration target after the first AB-facing
weighted-survivor program was tested and parked.

The immediate question is no longer:

```math
\text{Does high AB-relative floor force a small AB / mechanical survivor class?}
```

The first focused tests in `near-neutral-trajectories.md` say "not with the
current weighted-loss and minimum-root early-mass filters."  Exact small rows
already regain nearby non-AB low-loss survivors, and larger sampled AB-band
survivors do not collapse to the distinguished upper mechanical AB word.

The broader target is:

```math
\text{Which coordinates reveal real compression, rigidity, or recurrence in
Collatz sequence families?}
```

That target should include integer trajectories, hypothetical integer-cycle
block data, rational cycles in $Q_{\text{odd}}$, and nearby generalized maps.
The goal is to identify structure before declaring the next narrow bound path.

## Status Of The AB Work

The AB theorem remains a durable result.  It solves the unrestricted
fixed-row rational minimax problem in the relevant strip and identifies the
balanced AB / mechanical parity word as the floor maximizer.

That result should now be used as:

- a rational extremal baseline;
- a boundary case in the local-minimum block picture;
- a source of tested cyclic-floor and weighted-profile diagnostics;
- a comparison object for integer and generalized-map samples.

It should not currently be treated as the lead route to a stronger
integer-cycle bound.  The recent negative checks add to the older Hercher
comparison:

1. Hercher-style bounds retain positive-integer order, local-minimum blocks,
   congruence information, and verified-range consequences that the broad
   rational fixed-row problem forgets.
2. Marginal run statistics, centered range, and first-pass weighted recovery
   filters do not reduce the rational survivor space to a small arithmetic
   target.
3. Leaving AB does not necessarily destroy near-critical organization; new
   balanced block alphabets can appear after one forbids the first AB layer.

The AB line is therefore parked as an active bound-improvement program unless a
new integer-admissibility principle or a much sharper survivor constraint
appears.

## Latest AB-Neighborhood Refinement

The later AB-neighborhood pass narrowed the negative result.  The issue is not
that weighted coordinates are useless; it is that they do not collapse the
survivor class by themselves.

Inside small weight-preserving Hamming shells around AB, some rows have
structured positive residuals for $\operatorname{floor}(b)L_k(b)-L_k(AB)$.
Those residual-positive words are low weighted-loss, low AB-prefix-deficit
survivors.  They retain most of the AB floor and improve selected early
candidate-correction shares.

The attempted simple classifiers failed:

- raw Hamming distance is too coarse;
- direct rooted transport is not sufficient;
- local arc profile alone is meaningful but under-compresses the family.

The best compact coordinate found so far is global: low-$\rho$ rank
displacement relative to AB.  The current local-global model is:

```text
residual-positive move
  = low-loss AB-neighborhood survivor
  + favorable low-rho displacement pattern
  + local arc profile explaining how the displacement is created.
```

This parks the naive Lemma-D weighted-move route as a direct theorem attempt.
It remains useful as a diagnostic for the integer-tree cylinder program,
because it identifies what a dangerous symbolic low-loss completion must
preserve and which low-$\rho$ coordinates it must move.

## Coordinate Systems To Compare

The next search should compare several coordinate systems on the same objects.
No single one is currently privileged.

### Local-minimum blocks

Write a cyclic word as

```math
1^{k_1}0^{\ell_1}
1^{k_2}0^{\ell_2}
\cdots
1^{k_m}0^{\ell_m}.
```

Track:

- local-minimum count $m$;
- block profiles $(k_i,\ell_i)$;
- odd rising-run and even descent-run distributions;
- extra-zero count $L-m$;
- local block ratios $k_i/(k_i+\ell_i)$;
- whether block alphabets are small, balanced, repeated, or hierarchical.

This is the closest project coordinate system to the Simons--de Weger and
Hercher m-cycle line.

### Row and Diophantine data

Track:

- length / odd count row $(n,u)$;
- sign and size of $D(n,u)=2^n-3^u$;
- upper or lower near-approximant status for $\log_2 3$;
- fixed-row return closeness in integer trajectories;
- supply: how often real integer windows realize a promising row.

The near-return survey says row quality predicts where long near-closing windows
should be looked for, but row quality alone does not select a useful parity
word.

### Rational floor and weighted profiles

Track:

- $\min_k x_k(b)$ or same-row AB-floor ratio;
- reciprocal-prefix weight and weighted loss;
- AB-timed mass recovery where AB exists;
- all-root exposure or rerooting sensitivity;
- centered log-walk range only as a coarse shadow of the weighted functional.

These quantities are still valuable diagnostics.  They should no longer be
used alone as evidence that a theorem-ready survivor language exists.

### Integer admissibility and residues

Track when feasible:

- the cyclic divisibility condition $D\mid\rho_k(b)$;
- $\gcd(D,\rho)$ or local prime-factor absorption;
- block-root congruences and parity compatibility;
- Hercher-style reciprocal block sums or executable necessary estimates;
- modular residue distributions for structured families rather than only
  unrestricted row samples.

This is where a cycle exclusion would ultimately have to bite.

### Rational and generalized contrasts

Use $Q_{\text{odd}}$ and generalized `mx+d` rows to ask what is generic once
integer admissibility is relaxed:

- which block languages occur as rational cycles automatically;
- which denominator factors survive reduction;
- which low-offset generalized cycles close after changing the multiplier or
  additive term;
- which organizing features persist outside the positive-integer Collatz class.

These contrasts may show that a pattern is merely rational symbolic geometry,
or may isolate an invariant whose integer failure is meaningful.

## Hercher / Simons Question

The m-cycle literature gives a strong asymmetry to keep explicit:

```math
\text{integer class}
\quad\text{retains constraints that}\quad
Q_{\text{odd}}\ \text{releases}.
```

Simons--de Weger and Hercher obtain force from local-minimum blocks together
with integer admissibility, verified-range lower thresholds, reciprocal sums,
and residue or congruence restrictions.  In $Q_{\text{odd}}$, every parity word
already has a rational cycle coordinate, so many of those exclusion pressures
do not exist.

The open question is therefore deliberately modest:

> Does the broader rational class expose a block coordinate, extremal
> inequality, residue statistic, or contrast family that can be carried back
> into the integer m-cycle setting and strengthen an admissibility bound?

Possible useful answers would be:

- a rational extremal envelope stated directly in block coordinates used by
  m-cycle arguments;
- a negative control showing that a candidate statistic is powerless without
  integer congruence data;
- a residue-distribution experiment on rational block families that identifies
  an integer-hostile family before a Hercher-style computation;
- a generalized-map example that separates symbolic block balancing from the
  special `3x+1` integer obstruction.

It may also turn out that the rational class supplies only counterexamples to
overly broad conjectures.  That is still useful: it prevents integer theorems
from being searched for in a setting where their hypotheses have been erased.

## Proposed Survey Panel

The first comparative panel should stay modest and reproducible.

### Candidate families

Use several families side by side:

1. integer trajectory windows from the existing near-return reports;
2. random fixed-row rational necklaces on the same rows;
3. AB and non-AB balanced-block controls on near-critical rows;
4. low-offset generalized `mx+d` cycle hits and near misses where available;
5. exact small-row necklaces for rows cheap enough to enumerate.

Do not pool these as one probability sample.  They answer different questions.

### Shared table

For each candidate, keep one row with:

| family | data |
|---|---|
| identity | source, row, word or block profile |
| row | $(n,u)$, sign of $D$, size of $D/2^n$ |
| block | $m$, $L-m$, run-pair profile, small block alphabet summary |
| floor | cyclic floor, same-row reference ratio where meaningful |
| weighted | reciprocal loss, recovery / rerooting summaries |
| residue | $\gcd(D,\rho)$, absorbed factors, integrality hit flag |
| trajectory | endpoint return score and window rule when realized in $\mathbb Z$ |

The first survey need not fill every residue or trajectory field for every
family.  Missingness should be explicit rather than patched with incompatible
proxies.

### First questions

Use the panel to ask:

1. Which block summaries separate integer trajectory windows from ambient
   rational fixed-row words?
2. Which near-critical rows repeatedly rebuild small balanced block alphabets
   after AB is perturbed?
3. Does a rational fixed-row floor statistic correlate with any integer-facing
   residue or block-admissibility statistic strongly enough to matter?
4. Are actual generalized-map closures closer to rational high-floor families,
   integer near-return families, or neither?
5. Which statistics fail in $Q_{\text{odd}}$ but become informative after
   local integer constraints are restored?

## Search Discipline

The broadened scope should remain falsifiable.

- Prefer cross-family comparison tables over another single-statistic frontier.
- Keep integer, rational, and generalized samples labeled separately.
- Record negative controls when a statistic is broad in $Q_{\text{odd}}$ but
  narrow only after integer constraints are imposed.
- Promote reusable diagnostics only after a comparison panel uses them.
- Narrow back to a proof target only when one coordinate system produces a
  restriction that survives these contrasts.

## Current Outcome

The first comparison cycle has mostly done its pruning job.

- The cross-family panel showed that rational $Q_{\text{odd}}$ coordinates,
  integer near-return windows, and generalized-map closures should not be pooled
  as one sample.  They expose different relaxations of the integer problem.
- High rational floor, weighted-loss quality, and cokernel absorption did not
  line up strongly enough to define a small integer-facing survivor class.
- Integer near returns are better explained first by row quality and trajectory
  supply than by rational fixed-point extremality.
- The `m=5`, `(14,6)` generalized comparison row shows a thin low-offset
  absorption subgraph, but prime-level absorption still looks close to a random
  residue baseline.
- Hercher / Simons-style leverage remains outside the relaxed rational model:
  it depends on positive integer order, local-minimum block constraints,
  verified thresholds, and congruence data that $Q_{\text{odd}}$ has already
  erased.

So the sequence survey has not produced a new cycle-length-bound target.  Its
main value is a clearer map of what failed: broad rational closure and direct
residue probing are too weak unless an additional integer-admissibility
principle is supplied.

## Immediate Artifacts

The first pass should produce:

1. a small tool or report table joining row, block, weighted, and residue
   summaries for already available candidate families;
2. a compact note on balanced-block hierarchies beyond AB if they reappear in
   that table;
3. a Hercher-facing memo only if a rational contrast suggests a concrete
   integer m-cycle admissibility test.
