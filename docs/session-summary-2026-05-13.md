# Session Summary: 2026-05-13

This note summarizes the modernization and research work completed in the current Codex session before and after the repository was reorganized to:

```text
USER_HOME/Desktop/Projects/collatz
```

The old path was:

```text
USER_HOME/Desktop/Projects/Collatz_Project
```

Future runs should use the new path.

## Repository Direction

- The project is now being treated as a simple `uv` managed Python research project.
- The package layout was simplified to a root package:

```text
collatz/
tests/
docs/
notebooks/
tools/
```

- The old `collatz_pkg` naming was removed from the active package structure.
- The project is single-contributor and uses a direct-to-main workflow.
- No release process or PR process is currently needed.
- PDFs should remain local because of copyright concerns.
- Notebooks are research artifacts; stable reusable logic should move into importable modules with tests.

## Current Repository State

After the user reorganized the repo, the current working directory is:

```text
USER_HOME/Desktop/Projects/collatz
```

At the time this summary was written, `main` was tracking `origin/main`, but the worktree had existing modified notebook/code files and one untracked test file. These should be treated as user work unless reviewed carefully.

Known dirty files included:

```text
collatz/coll_functions.py
collatz/display_utils.py
notebooks/...
tests/test_coll_utils_file_helpers.py
```

Do not revert these automatically.

## Commits Pushed During This Session

The following recent commits were created and pushed to `main` before the repo move:

```text
1954f77 test: extract cycle helpers from notebooks
4f52983 docs: document cycle minimax notes
7c60107 docs: add cycle letter corrections and math argument
b4cbf42 docs: outline AB minimax proof strategy
ac215aa docs: add rho experiments for AB minimax proof
538f463 chore: simplify uv package layout
```

## Code Extracted From Notebooks

A new cycle helper module was added:

```text
collatz/cycles.py
```

It contains typed helpers for cycle affine forms, numerator and denominator formulas, AB pattern construction, and reverse residue calculations.

Important functions/classes added include:

```text
CycleAffine
affine_for_parity_vector
cyclic_denominator
cyclic_denominator_from_counts
denominator_binomial_terms
denominator_via_binomial_expansion
cyclic_numerator
cyclic_numerator_terms
cycle_value
is_integral_cycle_candidate
ab_counts
ab_pattern_to_parity
uniform_ab_parity_vector
max_odd_steps_below_denominator_zero
reverse_residue_terms
reverse_residue_sum
```

Tests were added in:

```text
tests/test_cycles.py
```

Coverage includes affine parity maps, denominator formulas, numerator terms, binomial expansion, AB construction, generalized `(m,k)` behavior, reverse residue terms, and invalid input handling.

Before the repo move, the full suite passed:

```text
37 passed
```

The focused ruff check also passed for:

```text
tests
tools
collatz/cycles.py
```

## Notebook Documentation Work

Cycle-related notebooks received clearer top-level markdown headers and explanatory notes.

Documented notebooks included:

```text
notebooks/nb cycles/matrix_cycle_explore.ipynb
notebooks/nb cycles/reverse_noncyclic_rational.ipynb
notebooks/nb cycles/sparse_cycle.ipynb
notebooks/nb cycles/symbolic_determinants.ipynb
notebooks/nb symbolic cosets/cycles from symbolic.ipynb
```

The most important notebook for minimax tracking appears to be:

```text
notebooks/nb cycles/sparse_cycle.ipynb
```

That notebook contains the pandas-style tracking table around `build_table(...)`, including numerical evidence for the AB minimax pattern. Documentation was added around:

- the minimax table construction,
- canonical parity sequence brute force checks,
- the fact that `x1` is not necessarily the true minimum coordinate in a cycle.

Notebook outputs were not stripped.

## Research Docs Added

Several research notes were added under:

```text
docs/research/
```

Important files:

```text
docs/research/cycle-bounds/cycles.md
docs/research/cycle-linear-system-letter.md
docs/research/cycle-linear-system-letter-corrections.md
docs/research/cycle-linear-system-math.md
docs/research/ab-minimax-proof-strategy.md
```

The letter docs preserve and clean up the explanatory email draft and its corrections.

The proof strategy doc records the main AB minimax direction and points to notebook targets where the numerical and symbolic work appears.

## Main Mathematical Frame

For a parity vector

```text
b = (b_0, ..., b_{n-1}), b_i in {0,1}
```

with

```text
u = sum_i b_i
```

the composed accelerated Collatz map has the form:

```text
C_b(x) = (3^u x + rho(b)) / 2^n
```

The numerator term is:

```text
rho(b) = sum_{i=0}^{n-1} b_i 2^i 3^{sum_{j=i+1}^{n-1} b_j}
```

The cycle candidate for that parity vector is:

```text
x = rho(b) / (2^n - 3^u)
```

The denominator depends only on `(n,u)`, not on the order of the parity bits.

## Cyclic Rho-Min Formulation

For an actual cycle, cyclic rotations of `b` matter. Define:

```text
rho_k(b) = rho(rot_k(b))
x_k(b) = rho_k(b) / (2^n - 3^u)
```

For fixed `(n,u)`, the denominator is constant across all rotations. Thus the smallest cycle coordinate is controlled by the cyclic rho vector:

```text
min_k x_k(b)
```

When `2^n - 3^u > 0`, this is equivalent to:

```text
min_k rho(rot_k(b)) / (2^n - 3^u)
```

So the proposed crux can be framed as a binary necklace optimization:

```text
b_AB in argmax_b min_k rho(rot_k(b))
```

The proof goal is to show constructively that the AB pattern maximizes the smallest coordinate, or at least gives a universal upper bound strong enough to extend known computational lower bounds for possible integer cycles.

## AB Minimax Proof Strategy

The likely proof direction is:

- Reduce cycle values to the cyclic rho vector.
- Fix `(n,u)` so the denominator is constant.
- Compare parity words by their cyclic rho minima.
- Show the balanced AB word maximizes the smallest cyclic rho value.
- Prove that deviations from the AB pattern lower at least one rotated rho value.
- Use that upper bound on the smallest coordinate to rule out cycle lengths whose minimum value would be below known verified convergence bounds.

Useful programmatic directions recorded:

- Compare AB against all one-bit flips.
- Compare AB against `u`-preserving swaps.
- Study local block moves over `{A,B}`.
- Build small pattern catalogues for short binary words.
- Derive symbolic delta formulas for rho under flips, swaps, and rotations.
- Add helpers such as `rho_vector`, flip tables, block move tables, and exhaustive small reports.

## Notebook Targets For Proof Work

Important notebook references identified:

```text
notebooks/nb cycles/sparse_cycle.ipynb
notebooks/unique binary sequences.ipynb
notebooks/nb cycles/matrix_cycle_explore.ipynb
notebooks/nb rho functions/r_func2.ipynb
notebooks/nb rho functions/r_func_old.ipynb
```

Important cells and concepts:

- `sparse_cycle.ipynb`: `calc_ab_count`, `uniform_cyclic_distribution`, `build_table`, brute-force max-min checks.
- `unique binary sequences.ipynb`: AB word construction, including a length-10000 example with 6309 ones.
- `matrix_cycle_explore.ipynb`: exploratory symbolic and numerical cycle work.
- `r_func2.ipynb` and `r_func_old.ipynb`: rho-function work that is more recent than the cyclic notebook context, including formulas like `r_min_f(u)=3^u-2^u` and `r_max_f(n,u)=r_min_f(u)*2^(n-u)`.

## Important Pending Cleanup

The math doc still needs a precision pass:

```text
docs/research/cycle-linear-system-math.md
```

The user noted that cyclic notes used `r(b)` while the later rho-function work uses `rho`. The doc should be updated to:

- use `rho(b)` consistently,
- mention that cyclic notes used `r(b)` for the same numerator/residual object,
- add the explicit rho sum formula,
- add the cyclic rho vector formulation,
- state the AB minimax target in rho notation.

The proof strategy doc could also use a short named section:

```text
Cyclic Rho-Min Formulation
```

## Suggested Next Steps

- Review the current dirty worktree after the repo move and decide what belongs on main.
- Update `cycle-linear-system-math.md` with rho notation and cyclic rho-min precision.
- Add tested code helpers for `rho`, `rho_vector`, cyclic rotations, and AB comparison tables.
- Convert the most important cycle notebook checks into pytest tests.
- Keep cleaning cycle notebooks after reusable code has tests.
