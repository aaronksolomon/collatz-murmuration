# Symbolic Power-Coset Notebook Mining

## Purpose

This note records a focused pass over the `PowerCosetSymbolic` and symbolic
coset notebooks before restarting the Hercher local-minimum affine work.

The short conclusion is:

```text
symbolic power cosets are useful as exact parity-cylinder infrastructure,
not as the active Hercher proof engine.
```

They give a compact way to describe how a finite symbolic parity schedule
selects affine cosets and congruence conditions.  That is close to the
carry-back question in the current $Q_{\text{odd}}$ / Hercher bridge: a
rational fixed point exists for every parity word, but integer dynamics only
realizes starts in specific parity cylinders.

## Notebook Sources

- `notebooks/nb symbolic cosets/symbolic transforms.ipynb`
- `notebooks/nb symbolic cosets/symbolic fixed cylinder conditions.ipynb`
- `notebooks/nb symbolic cosets/PCS affine ordering.ipynb`
- `notebooks/nb symbolic cosets/PCS poly cond explore.ipynb`
- `notebooks/nb symbolic cosets/affine poly generation.ipynb`
- `notebooks/nb symbolic cosets/cycles from symbolic.ipynb`
- `notebooks/nb symbolic cosets/matrix based poly cond solving.ipynb`

Current package coverage is thin but present:

- `collatz.coset.PowerCoset`
- `collatz.coset.PowerCosetSymbolic`
- `collatz.coset.iterate_poly_symbolic`
- `tests/test_coset_transforms.py`
- `tests/test_coset_symbolic.py`

## What To Preserve

### Symbolic Parity-Cylinder Expansion

The `PowerCosetSymbolic` expansion records conditional coset branches of the
form

```text
(m, p, a(m,k)), [(condition expression, parity), ...]
```

For example, older cells around `cse[3][1]` and `cse[3][5]` show the full
branch list, affine constants, and parity conditions.  This is worth preserving
because it is the symbolic analogue of the integer parity-cylinder lift used
in `tools/profile_parity_cylinders.py` and `tools/profile_run_block_bridge.py`.

Preserve as tests:

- branch count after repeated symbolic affine transforms;
- exact affine constants for small depths and positions;
- condition lists after substituting concrete odd `(m,k)`;
- agreement with direct iteration for a small concrete `T_{m,k}` example.

### Iterate Polynomial Formula

Several notebooks use the formula

```math
T_{m,k}^w(x)
=
\frac{m^u x+k\tilde{\rho}_w}{2^w},
\qquad
\tilde{\rho}_w
=
\sum_{i=0}^{w-1} v_i m^{e_{w,i}}2^i.
```

This is already represented by `iterate_poly_symbolic`, but it should be
tested against `collatz.cycles.affine_for_parity_vector` for `m=3,k=1` and
against the generalized `multiplier` / `offset` path for small words.

This is the cleanest bridge from the symbolic-coset notebooks into the current
cycle arithmetic docs.

### Affine Ordering Tables

`PCS affine ordering.ipynb` contains Latin-square-like index matrices at
depths such as `5` and `6`, plus diagonal and reflected-diagonal regularities.
These tables appear to be ordering structure in the positions of symbolic
affine branches.

Preserve only as an annotated research observation for now.  Do not turn this
into an active proof route until it is connected to a concrete statistic:

- parity-cylinder distance from the rational fixed point;
- block-root residual fields;
- local-minimum coordinate ordering;
- a generalized-map control row.

### Generalized `T_{m,k}` Conditions

The polynomial-condition notebooks solve small branch equations such as

```math
k=\frac{3(16-m^3)}{m^2+2m+8}
```

and record concrete generalized cycles, including examples like `T(-5,85)`,
`T(7,41)`, and `T(3,1159)` from selected starting values.

These are useful as generalized-map controls, not as ordinary Collatz evidence.
Fold them into the generalized `mx+d` stream only after each example is
reproduced by a small deterministic helper or test.

The current generalized fiber-divisibility normalization is:

```math
T_{m,q}^b(x)
=
\frac{m^u x+q\rho_m(b)}{2^n},
\qquad
x
=
\frac{q\rho_m(b)}{2^n-m^u}.
```

For a fixed word and multiplier, the least positive offset fiber admitting the
cycle is therefore

```math
q_0(b;m)
=
\frac{|2^n-m^u|}
       {\gcd(|2^n-m^u|,\rho_m(b))}.
```

`tools/probe_generalized_fiber_divisibility.py` uses this as a compact
comparison panel across `m=3,5,7` rows.  The early read is negative for a
simple symbolic-ordering explanation: low $q_0$ fibers are sparse and only
weakly related to $\rho_{\min}$ height, effective block diffuseness, or simple
run statistics.  This makes the PCS tables useful mainly as exact affine
coordinate systems and provenance for generalized controls.

### Fixed-Cylinder Conditions

The retired iPad symbolic-transform notebook contained one useful thread that
was not otherwise cleanly represented: start from a concrete integer cylinder
position, derive its forced base parity, append a symbolic continuation, and
emit generalized `T_{m,k}` affine polynomials.  That material is now preserved
in `symbolic fixed cylinder conditions.ipynb`.

This should be developed into a possible future helper:

```text
fixed position + parity continuation
-> affine polynomial conditions
-> congruence constraints on m,k
```

This is adjacent to generalized `mx+d` row controls and to Hercher block
transition congruences, but it needs a clean typed interface before it belongs
in package code.

## What To Extend

### Minimal Symbolic-Coset Test Set

Add focused tests before any refactor of `collatz.coset`:

1. `PowerCosetSymbolic(3, p=0, a=0)` expanded three steps has the notebook's
   expected branch list.
2. `iterate_poly_symbolic(m,k,[1,0,1,0])(x)` equals
   `k*m/16 + k/4 + m^2*x/16`.
3. Substituting a concrete `(m,k)` into symbolic conditions agrees with direct
   generated iterates for the same starting cylinder.
4. The symbolic formula for `m=3,k=1` matches `affine_for_parity_vector`.

### Companion Doc Instead Of Larger Notebooks

Create a small companion note for symbolic cosets after the tests land.  It
should define:

- `PowerCoset`: exact power-modulus cylinder data;
- `PowerCosetSymbolic`: conditional symbolic cylinder branches;
- `iterate_poly_symbolic`: generalized affine iterate formula;
- how this relates to $Q_{\text{odd}}$ cycle coordinates and parity-cylinder
  carry-back.

The notebooks should remain provenance and examples.

### One Hercher-Facing Experiment

The only Hercher-facing extension that looks worth trying now is:

```text
run block profile
-> symbolic local-minimum block transitions
-> parity-cylinder congruence conditions at each block root
```

This is narrower than a broad symbolic-coset restart.  It asks whether the
symbolic machinery can emit the same integer-local constraints that the
local-minimum affine program needs: divisibility, parity, positivity, and
block-root realization.

## What To Annotate Or Archive

- Annotate `PCS affine ordering.ipynb` as an ordering-pattern notebook whose
  current value is parity-cylinder background.
- Annotate `PCS poly cond explore.ipynb` and `affine poly generation.ipynb` as
  generalized `T_{m,k}` condition notebooks.
- Keep `cycles from symbolic.ipynb` as provenance for $\tilde{\rho}$,
  denominator-gap, and gcd-search experiments, but do not extend its annealing
  cells unless a smaller reproducible target is defined.
- Archive `matrix based poly cond solving.ipynb` after any meaningful small
  example is copied into a deterministic note or test.  It is scratch-level.
- Treat `symbolic transforms.ipynb` as the retained legacy transform notebook.
  The unique fixed-position material from the iPad-era notebook has been moved
  to `symbolic fixed cylinder conditions.ipynb`; the duplicated iPad notebook
  was removed from the active repo.

## Connection To Active Streams

For `../hercher/hercher-local-minimum-affine-program.md`, symbolic cosets can help build
or verify local block transition congruences.  They should not delay the main
matrix/inequality implementation.

For `q-odd-status.md`, symbolic cosets give a language for the carry-back from
rational coordinates to integer cylinders.

For `generalized-cycle-row-guided-hits.md`, the polynomial-condition notebooks
provide small `T_{m,k}` examples and a possible solver for parameterized
low-offset closures.

For `../cycle-bounds/cyclic-matrix-lattice-program.md`, the symbolic branch tables are another
coordinate system for the same affine maps.  They are useful only if they
expose ordering or congruence data not visible from the current bit-level
matrix.

## Recommended Next Order

1. Add the minimal symbolic-coset tests above.
2. Split `collatz.coset` only after the tests pin current behavior.
3. Build the Hercher local-minimum affine system directly.
4. Use symbolic cosets only to verify or emit block-root congruence conditions
   once the local-minimum variables are explicit.
