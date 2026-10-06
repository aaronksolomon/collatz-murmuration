# Hard-Band Trajectory Scale Experiments

Date: 2026-06-19

Purpose: collect trajectory-scale observations and experiment ideas that grew
out of the Lemma 5 hard-band discussion.

This note is intentionally separate from the proof ledger.  The current proof
program should continue to push AB, Green, triangular-address, and
one-cone/phase machinery.  The trajectory observations below are diagnostic
unless a genuinely new route connects them to the AB framework without relying
on a broad stopping-time theorem.

## Caveat

Do not import a stopping-time claim into the integer-admissibility proof chain
without a new proof-facing mechanism.  The useful takeaway is scale intuition:
tested hard-band starts behave like very small starts relative to the row
lengths demanded by the asymptotic proof.  Turning that into a theorem appears
to be a separate hard problem.

## Hard-Band Convention

The current diagnostic hard band uses $\varepsilon=C_{\mathrm{AB}}/n$ with
$C_{\mathrm{AB}}=10$ and

```math
0\le {\mathcal B\over m_A}\le 3\varepsilon
= {30\over n},
```

where

```math
\mathcal B=(1+\varepsilon)m_A-M.
```

Equivalently,

```math
M\in
\left[
\left\lceil \left(1-\frac{20}{n}\right)m_A\right\rceil,\,
\left\lfloor \left(1+\frac{10}{n}\right)m_A\right\rfloor
\right].
```

This is a contiguous integer interval before parity, suffix, low-prefix, or
cycle constraints are imposed.

## Exact Bands Computed

Exact AB-floor setup was feasible through row `(301994,190537)` using the
min-only AB recurrence.  Larger rows likely need a specialized or compiled
setup if exact intervals are required.

| row $(n,u)$ | hard band | width | top bits |
|---:|---:|---:|---:|
| `(485,306)` | `[69087, 73543]` | `4457` | `17` |
| `(24727,15601)` | `[206011624, 206261768]` | `250145` | `28` |
| `(125743,79335)` | `[5204512447, 5205754345]` | `1241899` | `33` |
| `(301994,190537)` | `[710173412337, 710243965438]` | `70553102` | `40` |

The calibration

```math
\mathrm{width}\cdot(n\log_3 2-u)\approx 4.142
```

is stable across these lower-convergent rows.

## Estimated Giant Lower-Convergent Bands

Using the above calibration, the next lower-convergent hard bands are still
small in bit height:

| row $(n,u)$ | estimated band scale | estimated width | top bits |
|---:|---:|---:|---:|
| `(17087915,10781274)` | around `2.11e14` | `3.71e8` | `48` |
| `(102225496,64497107)` | around `1.89e15` | `5.56e8` | `51` |

For generic non-convergent giant rows the hard band can be much smaller.  For
example, at the trajectory-push length `n=2585497` with
`u=floor(n log_3 2)`, the estimated hard band is only around `3.6e5`, with
width about `4` integers.

## Trajectory Pushes

Literal `2^32` is not interesting: it halves to `1` in `32` accelerated steps.
The row `(125743,79335)` hard band is a better `2^32`-scale test because it
lies near `5.2e9`.

Representative hard-band start:

```text
start = 5204663297
accelerated steps to 1 = 470
odd accelerated steps = 276
raw Collatz steps = 746
peak = 780567652322
peak bits = 40
```

The row target needs `125743` accelerated steps and `79335` odd steps.  The
hard-band start reaches `1` in hundreds of accelerated steps, then only the
`10` cycle remains.  The best observed filled odd count in the exact
`(125743,79335)` hard band was `62913`, leaving gap `16422`.

Larger selected starts are also easy to trace in pure Python when streaming
statistics:

| start | bits | accelerated steps to `1` | raw steps | peak bits |
|---:|---:|---:|---:|---:|
| `10^15` | `50` | `188` | `275` | `50` |
| `10^16+1` | `54` | `337` | `516` | `54` |
| `10^18+39` | `60` | `250` | `370` | `62` |
| `10^20+12345` | `67` | `298` | `444` | `68` |
| `2^64-1` | `64` | `554` | `863` | `102` |

Deliberately favorable long-delay family:

```text
start = 2^300000 - 1 ~= 10^90309
accelerated steps to 1 = 2585497
odd accelerated steps = 1441988
odd density = 0.557721784
raw Collatz steps = 4027485
peak bits = 475489
peak step = 300000
runtime in pure Python = about 121 seconds
```

For a near-critical row of the same length, the needed odd count is

```text
n log_3 2 ~= 1631267
```

so this favorable trajectory is short by about `189279` odd steps, or
`0.0732n`.

## Estimated Giant Hard-Band Samples

Sampling estimated hard bands for the next lower convergents gave the same
basic picture.

For row `(17087915,10781274)`, sampled starts around `2.11e14`:

```text
sample count = 1000
max pre-1 accelerated steps = 414
max pre-1 odd steps = 231
best filled odd count = 8543982
target odd count = 10781274
gap = 2237292 ~= 0.130928n
```

For row `(102225496,64497107)`, sampled starts around `1.89e15`:

```text
sample count = 1000
max pre-1 accelerated steps = 444
max pre-1 odd steps = 248
best filled odd count = 51112774
target odd count = 64497107
gap = 13384333 ~= 0.130929n
```

The gap is essentially

```math
\log_3 2-\frac12,
```

because the sampled starts quickly reach `1` and thereafter contribute the
`10` cycle density `1/2`.

## Interpretation

The observed scale gap is dramatic:

- hard-band starts in tested and estimated large rows have only `17` to `51`
  bits;
- the row lengths are hundreds of thousands to hundreds of millions;
- sampled hard-band starts descend to `1` in hundreds of accelerated steps;
- after descent, their filled odd density is essentially `1/2`, far below the
  required `log_3 2`.

This supports the intuition that actual hard-band integers are nowhere near
the row behavior required by the asymptotic AB proof.  It does not by itself
provide a proof mechanism.

## Experiment Queue

These are useful diagnostic experiments, not proof dependencies.

1. **Exact full hard-band scan for `(301994,190537)`.**
   The band has `70553102` starts and projected runtime is roughly
   `30-40` minutes in pure Python.  Record max stopping time, max pre-1 odd
   count, max filled odd count, peak bits, and any row hits.

2. **Sharded giant-band sampling.**
   For estimated lower-convergent bands near `2.11e14` and `1.89e15`, run
   larger random and stratified samples.  Record whether any start has an
   unusually long pre-1 segment or odd surplus.

3. **Exceptional odd-surplus search.**
   Instead of searching for exact row hits, search for starts in the hard band
   maximizing

   ```math
   \#\{i<n:T^i(x)\text{ odd}\}-n/2.
   ```

   This is a better falsification target for the heuristic than exact row
   matching.

4. **Trajectory-envelope summaries.**
   For representative hard-band starts, save sparse traces of `(step, value,
   bit length, odd count)` to `working_data/`.  These can produce quick plots
   of descent, peak, and odd-density relaxation.

5. **AB-only continuation.**
   Keep the main proof effort on AB-conditioned phase separation:
   low triangular address, centered AB envelope, hard-band scale, and signed
   kernel cancellation.  Use the trajectory experiments only to guide which
   impossible-looking behavior should be reflected in AB coordinates.

