# Hercher / Q-Odd Bridge Directions

## Purpose

This note distills a GPT-5.5-generated idea list into a corrected research
queue.  The common theme is to use $Q_{\text{odd}}$, the cyclic quotient
normal form, and generalized-cycle controls only as exact coordinate systems
for questions that remain tied to Hercher / Simons positive-integer block
structure.

The current discipline remains:

$Q_{\text{odd}}$ supplies coordinates and negative controls.  Hercher / Simons
supplies the integer-native block constraints.

So the target is not another broad rational search.  The target is to express
residual, divisibility, and realization geometry in the same rise/fall block
variables used by m-cycle arguments:

```math
b=1^{k_1}0^{\ell_1}\cdots 1^{k_m}0^{\ell_m}.
```

## Correction: Block Roots And Divisibility

The raw proposal suggested using block-root rotations to compute

```math
\gcd(D,\rho^{(1)},\ldots,\rho^{(m)})
```

as though this were a stronger partial divisibility condition.  That needs
care.  In the cyclic quotient formulation, rotation changes the rooted cyclic
numerator by a unit modulo the odd denominator in the ordinary setup.  Thus
the absorption size $\gcd(D,\rho)$ is rotation-invariant, and divisibility at
one root is equivalent to divisibility at every root.

Block roots are still useful, but for a different reason: they are the
Hercher-native roots.  They mark local minima and therefore expose the same
word in the coordinates where integer inequalities, reciprocal sums, and
residual realization should be measured.

The right use is:

- compare block-root **coordinates**, not as independent divisibility tests;
- compute residual and parity-cylinder fields at local-minimum roots;
- study how primewise cancellation in $\rho$ changes when viewed through block
  contributions and block-root phases.

## Current Bridge Infrastructure

The first bridge tool is:

- `tools/profile_run_block_bridge.py`

It composes the block maps $1^{k_i}0^{\ell_i}$ and verifies that their product
matches the bit-level affine cycle map

```math
x\mapsto\frac{3^u x+\rho(b)}{2^n}.
```

It also decomposes $\rho(b)$ into one contribution per rise/fall block and
reports parity-cylinder carry-back fields:

- fixed-point bit scale for $\rho/D$;
- nearest realizing cylinder start scale;
- cylinder gap;
- residual density

```math
\log_2\frac{|\rho(b)-D(n,u)x|}{2^n}.
```

The first result is already clarifying: high rational floor does not simply
collapse at larger local-minimum count, while sampled dangerous rows show that
integer parity cylinders usually realize the same word far from its rational
fixed point.

## Priority Directions

### 1. Block-Root Residual Panel

For each local-minimum root, rotate the word to that root and compute:

- $\rho^{(j)}$ and $\rho^{(j)}/D$;
- nearest parity-cylinder lift to $\rho^{(j)}/D$;
- residual density $|\rho^{(j)}-Dx|/2^n$;
- local block context $(k_j,\ell_j)$ and neighboring block data.

Question:

```text
Do Hercher-compatible block profiles systematically keep every local-minimum
root far from its integer parity cylinder?
```

This is the most direct continuation of the current residual-geometry thread.

### 2. Primewise Block-Term Cancellation

The run-block bridge writes

```math
\rho(b)=\sum_i \rho_i(b)
```

where each term is a block contribution.  For each prime-power factor
$p^a\mid D$, study the cancellation

```math
\sum_i \rho_i(b)\equiv 0\pmod{p^a}.
```

Useful fields:

- number of nonzero block terms modulo $p^a$;
- largest term share;
- whether cancellation is concentrated or global;
- whether nearby block-root phases destroy the cancellation;
- relation to max $k_i$, max $\ell_i$, and reciprocal-load proxies.

This is more informative than only recording $\gcd(D,\rho)$ because it asks
which blocks carry the modular cancellation.

### 3. Rational Hercher-Style Reciprocal Loads

For a rational cycle coordinate vector

```math
x_k(b)=\frac{\rho_k(b)}{D},
```

define block-root reciprocal loads over each rise block:

```math
T_i(b)=\sum_{t=0}^{k_i-1}\frac{1}{x_{i,t}(b)}.
```

In $Q_{\text{odd}}$ this is available for every word.  It is not an integer
admissibility theorem, but it can reveal whether high absorption, low residual,
or high rational floor correlates with Hercher-facing reciprocal pressure.

Compare:

- random fixed-row necklaces;
- prescribed block profiles;
- integer near-return windows;
- high-$\gcd(D,\rho)$ witnesses;
- low-residual cylinder witnesses.

### 4. Local-Minimum Matrix Comparison

Simons / Hercher use local-minimum variables rather than bit variables.  The
next algebraic bridge is to construct the explicit local-minimum affine system
from run pairs and compare its invariants with the bit-level cyclic quotient.

Concrete computations:

- build the $m$-variable transition matrix for local minima;
- compute determinant, Smith form, and selected minors;
- compare with $D$, $\rho$, block-root numerators, and block-term
  contributions;
- identify which invariants are genuinely new versus coordinate changes of
  the same cyclic quotient.

This is worth doing because the bit-level SNF says there is no hidden high-rank
bit-level lattice obstruction, while Hercher / Simons show that the block
matrix preserves integer inequalities that the rational model releases.

### 5. Negative-Control Panel For Candidate Statistics

For any proposed statistic $S$, compare it across:

- random fixed-row rational necklaces;
- prescribed block-profile necklaces;
- high absorption samples;
- low residual parity-cylinder samples;
- integer near-return windows;
- generalized `mx+d` closures.

Interpretation rule:

- If $S$ is already strong in broad $Q_{\text{odd}}$ samples, it is probably
  symbolic geometry rather than integer obstruction.
- If $S$ only sharpens after adding divisibility, parity-cylinder residuals, or
  local-minimum constraints, it is more promising.

### 6. Block-Profile Compression

Hercher forces many m-cycles, but not arbitrary block complexity.  Track block
language compression:

- number of distinct $(k_i,\ell_i)$ types;
- frequency vector of block types;
- adjacent block-pair recurrence;
- repeated motifs.

Then compare against:

```math
\gcd(D,\rho),\quad
\text{block-root residuals},\quad
\sum_i T_i,\quad
\text{primewise block cancellation}.
```

A possible useful pattern would be:

```text
low residual or high absorption requires repeated block motifs,
but Hercher reciprocal estimates penalize those motifs above the verified
threshold.
```

This is speculative, but it gives a concrete way to test whether integer-facing
constraints compress the block language.

### 7. Generalized `mx+d` Block Controls

For the same run-pair profile, compute

```math
D_m=2^n-m^u,\qquad
\rho_m(b),\qquad
\gcd(D_m,\rho_m).
```

Questions:

- Is `3x+1` unusually hostile compared with nearby odd multipliers?
- Do block families that absorb well for `m=5` or `m=7` fail for `m=3`?
- Does changing `d` close cycles that `d=1` cannot?

This continues the generalized-cycle work as a contrast laboratory, not as
direct evidence for ordinary Collatz cycles.

## Current Status

The quotient-facing directions in this note have now served mainly as negative
controls.  The defect-stratified panel and earlier floor/absorption/frontier
work sharpened the same conclusion: $D$, $\rho$, $\gcd(D,\rho)$, AB-nearness,
and coarse defect buckets do not currently expose a theorem-ready integer
admissibility class.

The active Hercher-facing direction is therefore no longer another residue or
absorption panel.  It is the local-minimum affine system with integer
inequalities and size-forcing constraints, recorded in
`hercher-local-minimum-affine-program.md`.

## Suggested Order

1. Add block-root residual rows to `tools/profile_run_block_bridge.py`.
2. Add primewise block-term cancellation for modest denominators.
3. Build the local-minimum matrix explicitly and compare determinant/SNF data
   with the cyclic quotient invariants.
4. Add rational reciprocal-load fields to the run-block bridge.
5. Run negative-control panels before treating any statistic as promising.

The best current squeeze is not a simple upper bound on $m$.  It is the
possibility that

```math
\text{many Hercher blocks}
\quad+\quad
\text{cyclic quotient absorption}
\quad+\quad
\text{small residual realization}
```

becomes overdetermined when all three are expressed in the same run-block
coordinate system.

A broader companion framing is recorded in
`integer-admissibility-defect-program.md`, which treats the descent defect
$L-m$ as the simplest axis for measuring distance from maximal rational
alternation.
