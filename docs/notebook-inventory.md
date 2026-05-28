# Notebook Inventory

Generated with:

```bash
uv run python tools/notebook_inventory.py
```

This is a read-only migration report.  It does not execute notebooks and should
be used for triage before moving, stripping, or rewriting notebook artifacts.

## Summary

- Notebook count: 77
- Structurally readable as notebook JSON: 77
- Stale imports detected by the inventory tool: none
- Missing notebook cell ids: 1274 cells.  This is a future normalization task;
  notebooks were not rewritten in this pass.

## Suggested Status Counts

| Suggested status | Count |
|---|---:|
| active-review | 29 |
| archive | 3 |
| extract-tests | 23 |
| review-for-extraction | 21 |
| review-remove-or-archive | 1 |

## Top Imports

| Import root | Count |
|---|---:|
| collatz | 267 |
| bokeh | 76 |
| numpy | 44 |
| math | 42 |
| scipy | 38 |
| collections | 29 |
| random | 28 |
| sympy | 26 |
| matplotlib | 20 |
| fractions | 19 |
| gmpy2 | 16 |
| pandas | 11 |
| itertools | 10 |
| IPython | 9 |
| sys | 9 |

## Largest Notebooks

| Path | Code lines | Cells | Outputs | Suggested status |
|---|---:|---:|---:|---|
| `notebooks/nb cycles/ab_minimax_explore.ipynb` | 1896 | 195 | 89 | review-for-extraction |
| `notebooks/nb cycles/OLD_ab_minimax_explore.ipynb` | 1292 | 111 | 14 | review-for-extraction |
| `notebooks/nb cycles/cycle_bound_proof_gaps.ipynb` | 1180 | 31 | 0 | review-for-extraction |
| `notebooks/nb cycles/matrix_cycle_explore.ipynb` | 1110 | 47 | 21 | extract-tests |
| `notebooks/rationals.ipynb` | 956 | 124 | 94 | extract-tests |
| `notebooks/nb cycles/cycle_length_bound.ipynb` | 717 | 29 | 12 | review-for-extraction |
| `notebooks/nb cycles/sparse_cycle.ipynb` | 598 | 59 | 32 | extract-tests |
| `notebooks/Collatz1.ipynb` | 593 | 99 | 69 | review-for-extraction |
| `notebooks/nb lattices/lattice_explore.ipynb` | 540 | 37 | 10 | review-for-extraction |
| `notebooks/nb partition layers/partition layers1.ipynb` | 527 | 105 | 74 | extract-tests |
| `notebooks/nb testing/Testlab.ipynb` | 525 | 39 | 21 | review-for-extraction |
| `notebooks/rationals{1-2}.ipynb` | 423 | 63 | 46 | extract-tests |
| `notebooks/nb sequence parity/sequence_parity1.ipynb` | 415 | 104 | 8 | extract-tests |
| `notebooks/nb sequence parity/sequence_numbers_ipad2.ipynb` | 412 | 108 | 21 | review-for-extraction |
| `notebooks/nb symbolic cosets/PCS affine ordering.ipynb` | 400 | 134 | 100 | extract-tests |
| `notebooks/nb sequence parity/sequence_parity.ipynb` | 393 | 100 | 8 | review-for-extraction |
| `notebooks/nb general/forward_matrix.ipynb` | 369 | 17 | 13 | extract-tests |
| `notebooks/nb ab graphs and trees/abtree_explore.ipynb` | 366 | 32 | 12 | review-for-extraction |
| `notebooks/nb partition layers/partition layers2.ipynb` | 360 | 82 | 53 | extract-tests |
| `notebooks/nb sequence parity/sequence_numbers.ipynb` | 358 | 96 | 17 | review-for-extraction |
| `notebooks/nb symbolic cosets/cycles from symbolic.ipynb` | 354 | 78 | 57 | review-for-extraction |
| `notebooks/nb symbolic cosets/symbolic transforms.ipynb` | 353 | 77 | 13 | extract-tests |
| `notebooks/Miscellaneous unrelated/woodcut.ipynb` | 349 | 19 | 11 | review-remove-or-archive |
| `notebooks/nb partition layers/partition layers4.ipynb` | 328 | 104 | 72 | review-for-extraction |
| `notebooks/nb parity ratios/parity_ratios1.ipynb` | 322 | 68 | 33 | review-for-extraction |
| `notebooks/nb rho functions/r_func2.ipynb` | 320 | 57 | 44 | extract-tests |
| `notebooks/unique binary sequences.ipynb` | 315 | 48 | 44 | review-for-extraction |
| `notebooks/nb cycles/ab_minimax_proof_first_attempt.ipynb` | 309 | 34 | 8 | review-for-extraction |
| `notebooks/nb testing/testing new PCS.ipynb` | 302 | 67 | 31 | extract-tests |

## Immediate Triage Notes

- The retained cycle notebooks are structurally readable, but several remain
  large and should be treated as research artifacts until reusable code and
  regression tests are extracted.
- `ab_minimax_explore.ipynb` is the largest active notebook and should not be
  further expanded; new proof or experiment work should go into focused docs,
  helper modules, or smaller notebooks.
- `notebooks/nb symbolic cosets/symbolic transforms ipad.ipynb` was retired
  after extracting its unique fixed-position parity-cylinder material to
  `notebooks/nb symbolic cosets/symbolic fixed cylinder conditions.ipynb`.
- `cycle_bound_proof_gaps.ipynb` and `cycle_length_bound.ipynb` are candidates
  for conversion into lightweight companion notebooks now that the formal docs
  exist.
- The `notebooks/nb parity ratios/` group now has purpose/status headers.
  `parity_ratios1.ipynb` is the primary large-dataset extraction source,
  `parity_ratios4.ipynb` is the compact positive baseline,
  `parity_ratios5.ipynb` is the negative-neighborhood variant, and
  `parity_ratios2.ipynb`, `parity_ratios3.ipynb`, and `rats_explore_ipad.ipynb`
  are archive candidates after checking for unique examples.
- `notebooks/Miscellaneous unrelated/woodcut.ipynb` is the only current
  `review-remove-or-archive` candidate.
- Notebook cleanup should preserve outputs only where they are intentionally
  part of the research record.
