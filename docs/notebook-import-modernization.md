# Notebook Import Modernization

Working plan for cleaning notebook imports without breaking active research
artifacts. This complements `notebook-theme-map.md`: the theme map says what a
notebook is for; this note says how imports should migrate as package modules
stabilize.

## Current Pattern

The notebooks still depend heavily on legacy convenience modules:

- `collatz.coll_functions` appears throughout older notebooks.
- `collatz.plot_utils` and `collatz.display_utils` are common in plotting and
  table-heavy notebooks.
- `collatz.coset`, `collatz.ctree`, and `collatz.coll_sequence` are used in
  specific notebook groups.

This is expected during migration. Do not bulk-rewrite imports until the target
module has stable tested behavior.

## Stable Replacements Now

Use these replacements in notebooks that are already being touched for other
reasons:

| Old import | Preferred import | Notes |
|---|---|---|
| `from collatz.coll_functions import collatz_function` | `from collatz.maps import collatz_function` | Pure map helper with tests. |
| `from collatz.coll_functions import generate_iterates` | `from collatz.maps import generate_iterates` | Pure iteration helper with tests. |
| `from collatz.coll_functions import inv_collatz_map` | `from collatz.maps import inv_collatz_map` | Used by `Ctree`; now decoupled from `coll_functions`. |
| `from collatz.coll_functions import general_coll_map` | `from collatz.maps import general_coll_map` | General residue-class map helper. |
| `from collatz.coll_functions import coll2` | `from collatz.maps import accelerated_collatz_step` | Clearer name for the old accelerated step. |
| `from collatz.coll_functions import collseq2` | `from collatz.maps import accelerated_collatz_sequence` | Clearer name for accelerated-step sequences. |

`collatz.coll_functions` still re-exports these names for backward
compatibility with old notebooks.

## Not Ready For Bulk Rewrite

Leave these imports alone until the corresponding module boundary is stable:

- `collseq`, `collf*`, and related odd-only sequence helpers still live in
  `collatz.coll_functions`.
- Plotting imports should wait until `collatz.plot_utils` has lazy optional
  dependencies and clearer public helpers.
- Display/table imports should wait until `collatz.display_utils` is separated
  from plotting dependencies.
- Coset notebooks should wait until `collatz.coset` is split into pure data,
  symbolic transforms, persistence, and display helpers.

## Migration Rules

- Rewrite imports only in notebooks already being reviewed, annotated, or
  converted.
- Prefer one notebook group at a time: cycles, parity ratios, sequence parity,
  symbolic cosets, trees, or partition layers.
- Preserve outputs unless the notebook is explicitly in an output-cleanup pass.
  New explainer notebooks may omit reproducible figure outputs at creation;
  older explainer guidance is not authorization to strip existing outputs.
- Convert copied helper functions into package code with tests before replacing
  notebook cells.
- Keep notebook setup cells short: imports, data paths, and one or two local
  constants only.

## Suggested Order

1. Update active cycle notebooks to use `collatz.maps` where they only need
   `collatz_function`, `generate_iterates`, `inv_collatz_map`, or
   `general_coll_map`.
2. Update parity-ratio and sequence-parity notebooks from `coll2` /
   `collseq2` to `accelerated_collatz_step` / `accelerated_collatz_sequence`.
3. Lazy-load plotting and display dependencies, then update notebook plotting
   imports to the stable public helper names.
4. Split coset internals, then update symbolic-coset and partition-layer
   notebooks.
