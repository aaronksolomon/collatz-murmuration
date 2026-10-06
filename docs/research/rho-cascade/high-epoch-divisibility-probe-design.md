# High-Epoch Divisibility Probe Design

Date: 2026-07-12  
Status: design note / implementation target

## Purpose

The current generalized fiber-divisibility probe is a low-epoch tool: it can
enumerate small rows, then sample ordinary fixed-row words represented as
Python tuples.  That is enough for rows through tens or hundreds of bits, but
not for the next intended scales:

- epoch A: $n\approx 10^4$;
- epoch B: $n\approx 10^6$;
- epoch C: $n\approx 10^{10}$ as an engineering stress horizon, not an
  immediate implementation target.

The goal is to test the same negative thesis at much larger row sizes:

```math
D\mid \rho(w)
\quad\text{and}\quad
\gcd(D,\rho(w))
```

do not concentrate on the near-AB, high-floor, or otherwise cycle-relevant
word classes strongly enough to become the main cycle obstruction.

At these epochs the probe must change representation.  Tuple words and
ordinary exact numerator construction are no longer viable.

## Core Constraints

For row $(n,u)$ and multiplier $m$,

```math
D=2^n-m^u,
\qquad
\rho(w)=\sum_{k=0}^{u-1}m^{u-1-k}2^{p_k},
```

where $p_k$ are the one-bit positions in increasing order.

The storage and compute constraints are severe:

| Epoch | $n$ | Full $D$ size | Full bit word | Feasibility |
|---|---:|---:|---:|---|
| A | $10^4$ | about 1.25 KB | about 1.25 KB | exact `mpz` feasible |
| B | $10^6$ | about 125 KB | about 125 KB | exact `mpz` practical, per-sample passes still nontrivial |
| C | $10^{10}$ | about 1.25 GB | about 1.25 GB | full exact objects are not routine probe objects |

Epoch C needs sketching, modular fingerprints, and structured samples.  A
single full $D$ is already a gigabyte-scale object; many exact gcd computations
against full $\rho$ are not a reasonable default.

## Representation Strategy

Use a three-tier word representation.

### Tier 1: Dense `mpz` Bitset

Use `gmpy2.mpz` as an integer bitset for $n\lesssim 10^6$ when the probe needs
fast bit operations, rotations, or compact archival of one sampled word.

Operations:

- `popcount(word)` for $u$ validation;
- `bit_test(word, i)` for local features;
- masked shifts only for moderate $n$;
- no tuple expansion.

This is appropriate for epoch A and selected epoch B samples, but not for
epoch C as the default storage format.

### Tier 2: Monotone Position Stream

Represent a word by an iterator over one-bit positions:

```math
0\le p_0<p_1<\cdots<p_{u-1}<n.
```

This is the natural input for $\rho$ recurrence and does not require storing
all bits.  It supports:

- exact combinadic sampling for random fixed-row words;
- near-AB perturbation streams;
- run/gap-biased samples;
- deterministic replay from seed and generator parameters.

For epochs B and C, this should be the primary representation.

### Tier 3: Gap / Perturbation Program

For structured high-epoch samples, store a compact program rather than the
expanded word:

- row $(n,u)$;
- generator family, such as `mechanical`, `exchange_shell`, `run_defect`,
  `block_jitter`, `integer_itinerary_suffix`;
- seed;
- parameter vector;
- small list of edits or defect intervals relative to AB/mechanical positions.

This is the only practical default for epoch C.  It also matches the research
question better than uniform random words: the bridge problem is about
near-mechanical and integer-compatible survivor classes, not generic words.

## Fast $\rho$ and GCD Strategy

### Exact Recurrence for Epoch A

For $n\approx 10^4$, compute full exact values with `gmpy2.mpz`:

```math
\rho
=
\sum_k m^{u-1-k}2^{p_k}.
```

Implementation should avoid repeated exponentiation.  A backward recurrence on
the position stream is enough:

```text
acc = 0
prev = n
for k from u-1 down to 0:
    acc = acc * 2^(prev - p_k)
    acc = acc + m^(u-1-k)
    prev = p_k
```

The exact recurrence should be benchmarked against the simpler modular
forward recurrence before locking the implementation.  The output includes
full `gcd(D,rho)`, `q0=D/gcd(D,rho)`, and log-scaled diagnostics.

### Modular Recurrence for Epoch B

For $n\approx 10^6$, full $D$ is practical but each pass over hundreds of thousands of
one-bits is expensive.  The default should compute only:

```math
\rho \bmod D,
\qquad
\gcd(D,\rho\bmod D).
```

The recurrence should maintain powers by gap jumps:

```math
\rho
\leftarrow
\rho + m^{u-1-k}2^{p_k}
\pmod D.
```

with one of two engines:

1. forward stream with rolling $m^{-1}\bmod D$ and gap-updated powers of $2$;
2. block engine that groups equal or small gaps and uses geometric sums.

The second engine matters because near-AB rows have only a few gap sizes.
For a run of positions with affine form $p_{k+j}=p_k+jr+\epsilon_j$, the
contribution can often be collapsed into a short geometric expression rather
than one term per one-bit.

### Fingerprint Engine for Epoch C

For $n\approx 10^{10}$, exact `D` and exact `gcd(D,rho)` are not the default.
Use a fingerprint panel:

```math
D_\ell = D \bmod M_\ell,
\qquad
\rho_\ell = \rho \bmod M_\ell,
```

for many pairwise-coprime 62-bit or 126-bit moduli $M_\ell$.  The panel tests:

- residue occupancy of $\rho\bmod M_\ell$;
- small-prime and medium-prime absorption;
- stability of gcd fingerprints against word class;
- deviation from independent uniform residue predictions.

Where a fingerprint suggests unusual absorption, promote that sample to a
heavier exact or semi-exact audit at smaller projected rows, or to a selected
partial-factor audit of $D$.

This is weaker than exact $D\mid \rho$, but it is the right high-epoch null
test: the claim under investigation is distributional, not a one-sample exact
certificate.

## Floating-Point Strategy

Use `gmpy2.mpfr` for high-precision log diagnostics, not ordinary floats.
Required quantities include:

```math
\log_2 D,\quad
\log_2 \rho,\quad
\log_2 q_0,\quad
\log_2 \gcd(D,\rho),\quad
\log_2(C/D).
```

Rules:

- never form `float(2**n)` or `float(m**u)`;
- compute $\log_2 D$ as

```math
\log_2 D
=
n+\log_2(1-m^u/2^n)
```

when $D>0$;
- use `mpfr` precision tied to row scale and cancellation risk;
- record precision and formula path in the checkpoint.

For near-critical rows, $D=2^n-m^u$ may be much smaller than $2^n$, so the
log calculation must use a stable `log1p`-style expression or exact bit length
when exact `mpz` is available.

## Sampling Strategy

High-epoch testing should not rely on one generic sampler.  Each run should
record the sampler family and its parameters.

### Sampler Families

| Family | Purpose |
|---|---|
| `uniform_fixed_row` | null model baseline; exact fixed-$u$ random positions |
| `mechanical_ab` | AB reference word |
| `exchange_shell_h` | words at $h$ local exchanges from AB |
| `discrepancy_band` | controlled interval-discrepancy samples |
| `run_defect` | injected long zero-runs or one-runs |
| `integer_suffix` | forced high suffix from actual Collatz integer itinerary |
| `residue_targeted` | samples biased toward unusual small-modulus absorption |

### Epoch Defaults

Epoch A, $n\approx 10^4$:

- exact `mpz` denominator;
- exact `rho mod D`;
- exact gcd;
- dense and position-stream representations both allowed;
- sample all families above.

Epoch B, $n\approx 10^6$:

- exact `mpz` denominator only when memory budget allows;
- modular recurrence with block acceleration;
- exact gcd for promoted samples;
- default representation: position stream or perturbation program.

Epoch C, $n\approx 10^{10}$:

- no full bitset by default;
- no full $D$ by default;
- fingerprint panel over many moduli;
- structured samplers only, plus a small uniform baseline;
- exact audits only for tiny promoted panels or lower-row projections.

## Streaming Output Contract

Every high-epoch tester must follow the repository probe rules:

- launchable under `screen`;
- stdout heartbeat at least every few seconds;
- append-only row records;
- JSON checkpoint before each chunk begins and after each chunk completes;
- durable summary note under `working_data/rho_divisibility/`;
- enough generator metadata to replay any accepted sample.

Required CSV/JSONL fields:

| Field | Meaning |
|---|---|
| `run_id` | UTC run identifier |
| `epoch` | `A_1e4`, `B_1e6`, or `C_1e10` |
| `row_n`, `row_u`, `multiplier` | row and map |
| `sampler_family` | generator family |
| `sample_seed` | deterministic replay seed |
| `word_repr` | `mpz_bitset`, `positions`, or `program` |
| `word_payload_path` | optional external payload for large samples |
| `chunk_index`, `sample_index` | streaming coordinates |
| `modulus_panel_id` | fingerprint panel identifier |
| `rho_mod_D_status` | `exact`, `fingerprint`, `promoted_exact`, or `not_computed` |
| `gcd_status` | same status vocabulary |
| `absorbed_bits_est` | exact or estimated absorption |
| `q0_bits_est` | exact or estimated quotient size |
| `log_precision_bits` | `mpfr` precision used |
| `elapsed_seconds` | runtime timing |

For epoch C, JSONL is preferable to CSV because payloads and modulus-panel
results are nested.

## Proposed Module Layout

Promote reusable high-epoch logic into importable modules before building the
large CLI:

| Module | Responsibility |
|---|---|
| `collatz.word_streams` | fixed-row position streams, AB streams, perturbation programs |
| `collatz.rho_modular` | exact and modular $\rho$ engines |
| `collatz.high_epoch_math` | `mpz` / `mpfr` log helpers and denominator factories |
| `tools/probe_high_epoch_divisibility.py` | streaming CLI and checkpoint writer |
| `tests/test_probe_high_epoch_divisibility.py` | small replay and recurrence tests |

The existing `tools/probe_generalized_fiber_divisibility.py` should remain the
low-epoch tool.  The high-epoch tool should share output conventions, not
tuple-word internals.

## Implementation Plan

1. Add `collatz.high_epoch_math` with stable `mpz` denominator and `mpfr`
   log helpers.
2. Add position-stream samplers for uniform fixed-row and AB/mechanical words.
3. Implement exact epoch-A recurrence and test it against
   `cyclic_numerator()` on small rows.
4. Implement modular recurrence with rolling powers and test it against exact
   `rho % D`.
5. Add block/geometric acceleration for mechanical and exchange-shell words.
6. Build the streaming CLI with JSONL output and checkpoints.
7. Run smoke probes at $n=10^4$ before attempting $n=10^6$.
8. Define a fixed modulus-panel registry for epoch C and validate replay.

## Open Design Questions

- Should epoch-B profiling stay at exactly $n=10^6$, or use a ladder such as
  $10^5,3\cdot10^5,10^6$ to expose scaling before longer detached runs?
- Which near-mechanical sampler should be primary: exchange shell,
  discrepancy band, or perturbation program generated from local-ladder
  defects?
- Should epoch C use only fixed external moduli, or include random per-run
  moduli with recorded seeds?
- Which samples deserve promotion from fingerprint status to exact or
  semi-exact audit?

## Immediate Next Step

Build the epoch-A exact/modular recurrence harness at $n\approx 10^4$.  That
will validate the representation boundary, output schema, and replay metadata
before committing to epoch-B block acceleration or epoch-C fingerprint panels.

## Implementation Note: 2026-07-12 Epoch-B Smoke

The first implementation adds:

- `collatz.word_streams` for balanced, uniform fixed-row, and exchange-shell
  position samples;
- `collatz.high_epoch_math` for exact `gmpy2.mpz` denominators and `mpfr` log
  helpers;
- `collatz.rho_modular` for full small-row $\rho$ and exact
  $\rho\bmod D` / `gcd(D,\rho)` from position streams;
- `tools/probe_high_epoch_divisibility.py` for JSONL streaming probes.

Epoch A at $n=10^4$ runs quickly with balanced, uniform, and exchange-shell
samples, including full-$\rho$ bit-size metadata.

The first direct epoch-B smoke at $n=10^6$, row $(1000000,630929)$, using a
single balanced sample and the naive rolling modular recurrence was stopped
after roughly 90 seconds before producing a record.  This is useful profiling:
the exact `mpz` denominator is feasible, but the per-one-bit modular recurrence
is too slow and too silent for production epoch-B runs.

Before broad epoch-B sampling, implement at least one of:

1. a compressed Beatty / balanced-word summation engine;
2. block-geometric summation over equal-gap runs, with measured compression;
3. an internal heartbeat/checkpoint callback inside the rho loop;
4. a modulus-panel mode for preliminary epoch-B distribution checks before
   full-denominator gcd promotion.

Until then, treat `B_1e6` support in the CLI as a correctness scaffold, not a
production sampler.
