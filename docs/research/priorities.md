# Research Priorities

Active research queue for Collatz and generalized Collatz exploration. This
document is separate from `TODO.md`, which tracks repository modernization,
workspace cleanup, documentation, and code structure.

Use this list for mathematical experiment sequencing. When a thread produces
stable formulas, helper code, or regression examples, port those artifacts back
into package modules, tests, or focused research notes.

## P1 Row-Guided Generalized Cycles

- [ ] Scan promising `(m,n,u)` rows where `|2^n-m^u|` is small or factor-rich.
- [ ] Compare `d_min(b;m)` hit rates against random-residue baselines.
- [ ] Use rare low-offset `mx+d` cycles to probe structured near misses.
- [ ] Record enough examples to decide which row families deserve deeper
  theoretical analysis.

Expected artifacts:

- structured tables or CSVs under `tmp/` until they are reviewed;
- reusable scanner improvements in `tools/` when behavior stabilizes;
- tested helper functions in `collatz/` only after their contracts are clear.

Related current tools:

- `tools/probe_generalized_cycle_rows.py`
- `tools/search_generalized_cycle_hits.py`
- `tools/classify_generalized_cycles.py`
- `tools/probe_cycle_obstructions.py`

## P1 Structured Hit Tables

- [ ] Build structured hit tables for rare generalized cycles.
- [ ] Include `m`, `(n,u)`, `D`, factorization, `rho`, `gcd(D,rho)`,
  `d_min`, parity word, coordinates, sign, height, and simple run/AB
  summaries.
- [ ] Keep random-baseline comparisons next to observed hit tables so apparent
  structure is not overread.

Expected artifacts:

- reviewed table schema in `docs/research/` or `tools/`;
- small reproducible smoke examples in tests if table-building logic becomes
  reusable package behavior.

## P2 `Q_odd` Denominator Persistence

- [ ] Revisit the `Q_odd` denominator-persistence thread after the
  row-guided generalized-cycle scanner has produced enough examples to compare.
- [ ] Separate elementary prime divisibility of `2^n - 3^u` from the
  Collatz-specific question of which factors survive in reduced rational
  cycle denominators.
- [ ] Look for reusable examples from rational notebooks before extending the
  search.
- [ ] Track the broader rational boundedness question separately: whether every
  $x \in Q_{\text{odd}}$ has a bounded or eventually periodic accelerated
  orbit.

Related notes:

- `docs/notebook-theme-map.md`
- `docs/research/cycles.md`
- `docs/research/speculative-geometry-idea-space.md`

## P2 AB Minimax and Cycle-Bound Follow-Up

- [ ] Revisit the AB minimax/cycle-bound program using the newer cyclic
  quotient, `gcd(D,rho)`, and generalized `mx+d` near-miss data.
- [ ] Check whether AB-balanced words correlate with unusually small `d_min`
  or absorbed denominator factors.
- [ ] Fold `ab-minimax-cross-session-insights.md` into
  `ab-minimax-development-notes.md` where useful, especially the
  ballot-condition and BA-to-AB transfer observations.
- [ ] Keep theorem/proof edits in standalone research notes, not notebooks.

Related notes:

- `docs/research/ab-minimax-proof.md`
- `docs/research/ab-minimax-development-notes.md`
- `docs/research/cycle-length-bound-proof.md`
- `docs/research/cycle-length-bounds-reference.md`
