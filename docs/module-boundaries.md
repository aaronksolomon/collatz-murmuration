# Package Module Boundaries

This note records the intended shape of the importable `collatz` package during
the modernization. It is an engineering map, not a mathematical source of
truth.

## Stable Core Modules

These modules should stay importable in the default `uv sync --dev` environment
and should avoid notebook, plotting, rich-display, and browser dependencies.

| Module | Owns | Should not own |
|---|---|---|
| `collatz.maps` | Accelerated Collatz maps, inverse map branches, generalized residue-class maps, generic iterate generation. | Notebook aliases, plotting, coset/tree display. |
| `collatz.math_utils` | Small numeric utilities, parity predicates, division helpers, base conversion, factorization helpers. | Collatz-specific sequence orchestration or display. |
| `collatz.coll_sequence` | Parity sequence helpers, binary sequence conversion, sequence ratio helpers. | Map definitions, notebook plotting, heavy exploratory search. |
| `collatz.cycles` | Exact parity-vector cycle formulas, affine composition, denominators, numerators, AB/block helpers. | DataFrame presentation, notebook tables, plotting. |
| `collatz.cycle_bounds` | Reusable cycle-length and lower-bound calculations. | Notebook-specific reporting and figure generation. |
| `collatz.bridge_analysis`, `collatz.cycle_analysis`, `collatz.hercher_analysis` | Tested research-analysis helpers that return structured Python objects or DataFrames. | Interactive notebook display or plotting side effects. |

## Transition Modules

These modules are useful but still mix concerns. Future cleanup should split
stable behavior out before deleting compatibility paths.

| Module | Current role | Cleanup direction |
|---|---|---|
| `collatz.coll_functions` | Legacy notebook convenience namespace. It now re-exports core map helpers from `collatz.maps` and still contains older sequence, rational, binary-print, and plotting-adjacent helpers. | Continue extracting stable helpers into focused modules. Keep `coll2` and `collseq2` only as compatibility aliases while notebooks migrate to `accelerated_collatz_step` and `accelerated_collatz_sequence`. |
| `collatz.coset` | Power-coset data objects, symbolic transforms, JSON persistence, and notebook display. | Split pure coset data/transforms from symbolic helpers, persistence, and display. Add smoke tests before moving behavior. |
| `collatz.ctree` | Tree construction and traversal around inverse accelerated maps, plus rich/IPython display helpers. | Keep tree data construction testable without display extras. Consider moving rich/IPython rendering behind a display module. |
| `collatz.abtree` | Legacy AB graph/tree experiment using `networkx` and `matplotlib`. | Treat as visualization/experiment code unless stable graph construction is extracted and tested. |
| `collatz.display_utils` | Notebook table/HTML helpers and compatibility access to old cycle plot helpers. | Keep IPython and plotting imports lazy. Prefer explicit imports from `collatz.plot_utils` for new notebooks. |
| `collatz.plot_utils` | Matplotlib/Bokeh plotting helpers. | Keep behind the `viz` extra. Avoid importing from core math modules. |

## Dependency Rules

- Default runtime dependencies should support tested computational modules.
- Notebook display dependencies belong in the `display` extra.
- Plotting, browser, image, and graph visualization dependencies belong in the
  `viz` extra.
- Optional math/search dependencies such as `gmpy2`, `scipy`,
  `sortedcontainers`, and `z3-solver` belong in the `math` extra unless a
  default-tested module needs them.
- Importable modules may expose optional functionality, but optional imports
  should happen inside the function or method that needs them and should raise a
  clear `ImportError`.

## Near-Term Split Sequence

1. Add smoke/regression tests for stable coset transforms.
2. Split `collatz.coset` into pure data/transforms, symbolic transforms,
   persistence helpers, and display helpers.
3. Continue draining `collatz.coll_functions` into focused sequence and
   formatting modules while preserving notebook aliases.
4. Move tree/graph display helpers behind explicit display/viz entry points.
5. Update notebooks by group using `docs/notebook-import-modernization.md`.
