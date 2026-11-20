# Independent fixed-data review — ONYX small-source uptake

**Disposition: ACCEPT the supplied native small-source witness and its exact
alignment diagnostics.** Apply the singleton conclusion conditionally on
the separately accepted AGATE4 A2.4 theorem. Discovery belongs to ONYX4.

This review inspected ONYX's work and saved data, without reading or importing
its producer code. It replays one specified window. It does not independently
re-prove AGATE4's accepted component theorem.

## Sources and execution

- [ONYX4/02 Entry 4](../2026-11-19-sr04-ONYX4-02-work.md), Git blob
  `c3946c4553710b8b76c487bc0889d7931935a508`.
- [Saved witness data](../2026-11-19-sr04-ONYX4-02-files/delay-witnesses.json),
  Git blob `80b0225940949a2a9568ae34bbfbc42c981048dd`, record key `11750041759`.
  The read-only cached bytes matched this Git blob exactly.
- Fourth discriminator in [run.md](run.md), published before execution at
  commit `a423324e8e731c27ed15d738c6376d892e58b971`; run-file blob
  `6c38a8381329e7a95ed958eba0732b7932e31a9d`.
- Independent checker: [verify_small_source_uptake.py](verify_small_source_uptake.py).
  Complete evidence: [small-source-uptake.json](small-source-uptake.json).
  Flushed start/final trace: [small-source-uptake-progress.jsonl](small-source-uptake-progress.jsonl).

The run passed **35 named checks**, matched all **486 saved states** and
**485 parity bits**, and performed exactly **485 native transitions**.
Elapsed time was `0.004945872999996936` seconds, within the 30-second and
128-MiB limits. No other trajectory, generating prefix, adjacent window,
or component was enumerated.

## Independently verified object

| Quantity | Verified value |
|---|---:|
| Entrance `x` | 11750041759 |
| Endpoint `y=T^485(x)` | 11738036600 |
| Signed miss `y-x` | -12005159 |
| Odd inputs | 306 |
| First descent below the entrance | Step 121 |
| Unique minimum over all 486 states | 445753855 at step 439 |
| Canonical clock, maximizing `306*j-485*a_j` over `0<=j<485` | 439, unique |
| Odd inputs before the canonical clock | 274 |
| Remaining length and odd count | 46 steps, 32 odds |
| Entrance condition | `2<x<B=78533882356` |
| State floor | Every state exceeds `M=2256663` |
| Initial parity bits | `111` |

The checker reconstructed the word's affine numerator independently during
the same replay and matched the endpoint identity and ONYX's saved integer.
It verified the own-root fixed-point equation, full correction product,
canonical-root numerator, signed miss, and all saved exact gap/correction
fractions relevant to this record.

Writing

```math
D=2^{485}-3^{306},\qquad
\rho=2^{485}(11738036600)-3^{306}(11750041759),
```

the exact diagnostics are

```math
\xi_W=\frac\rho D,\qquad
\frac{\xi_W}{x}=\frac\rho{D(11750041759)},\qquad
\delta_{\rm align}
=\frac{2^{485}(12005159)}{D(11750041759)}.
```

Exact comparisons give `0<xi_W<x` and `0<delta_align<1`. Decimal logarithms
were computed at precision 120 for description, separately from all decisions:

| Diagnostic | Approximate value |
|---|---:|
| Root/source ratio | 0.00000469310522888659538170 |
| Relative root gap | 0.99999530689477111340461830 |
| Alignment precision | 0.00000677073552798433687435 bits |
| Row precision | 9.93478888679498246186209353 bits |

This is genuine positive alignment precision above the row baseline. Its
absolute amount remains small. No `Q` or first-descent-at-485 filter was used.

## Local class: an attained singleton

Use precisely the accepted A2.4 graph: full native isolated-odd slides at
the original cut, with entrances in `(2,2^100)` and survival. A component
touching `x<=B` has only the carry variables `k0,k1` available. Its gaps obey

```math
z_{-1}=s-2k_0-6k_1,\qquad
z_0=r_0+2k_0,\qquad z_1=r_1+6k_1,
```

with all quantities nonnegative. The verified initial `111` makes all three
displayed gaps zero. Hence `r0=r1=k0=k1=0` and then `s=0`. No other carry
choice is possible. Only the normal word remains, and the source cap is
below its native modulus `2^485`, so that word has only one representative
in the graph. The supplied vertex therefore occupies a **singleton class**.

This deduction needs the A2.4 small-source component hypothesis; it does
not assert that every word beginning `111` is globally isolated. It requires
no `delta<=1` hypothesis. Its scope is the fixed-cut isolated-odd-slide
graph, rather than arbitrary coordinated edits, phase changes, single-zero
moves, or uncapped lifts.

The witness does not supply a nontrivial merger pair or demonstrate sharpness
of the component-diameter bound. The superseded `delta-1/3000` calculation
was not performed.

## Scientific uptake

The earlier open small-source occupancy statement is resolved: the full
485/306 population with `2<x<=B` is nonempty. The attained path also gives
a late actual minimum with a joined prefix, remaining signature and endpoint.
Its minimum stays far above `M`, so it supplies no first-`M` low cut and does
not contradict the preceding specified-cut exclusions.

For the intended sector `delta<=alpha=1/(1024g)`, this witness does not
establish occupancy. Indeed its verified odd-source floor permits direct
application of the inherited certificate inequality

```math
\frac yx=\theta C\le\theta A^{306}<\frac{1023}{1024},
\qquad A=1+\frac1{3M},
```

so `delta>alpha`. This uses the already accepted floor-product comparison,
not the large-source premise `x>B`, which this witness does not satisfy.
Attainment within that declared near-alignment sector, the global minimum
gap, and prevalence remain unresolved by this review.

The adopted contribution is therefore **actual small-source occupancy,
tiny genuine alignment, and an immobile local class**. Broader ONYX panels,
other saved witnesses, family claims, and general canonical-carrier proofs
are outside this one-path numerical review.
