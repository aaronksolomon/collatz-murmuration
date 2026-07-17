# Constrained Word–$\rho$ Families — Empirical Results

Date: 2026-07-16  
Status: active promoted empirical-results file

Only durable computational findings that shape this program belong here.
Routine probes remain in `working_data/` and the active work ledger.

## E0 — Coprime singleton Knight census through $n=1000$

**Status: exact finite census; no asymptotic inference.**

**Domain.** Every row satisfying

```math
n\le1000,\qquad
D=2^n-3^u>0,\qquad
z\le u<2z,\qquad
\gcd(n,u)=1,
```

and every legal singleton remainder
$\delta\in\{1,\ldots,z-1\}$.

**Method.** `tools/probe_singleton_knight_census.py` computes the exact
Bézout unit $\gamma=2^q3^{-k}\pmod D$ and exhaustively tests

```math
\gamma^{\delta+1}-\gamma+1\pmod D
```

with exact integer arithmetic. Focused tests independently verify the Bézout
power identities, row predicate, incremental powers, and streamed artifact
counts.

**Result.**

```math
39{,}826\text{ rows},\qquad
11{,}501{,}261\text{ legal phases},\qquad
\boxed{0\text{ congruence hits}}.
```

**Artifacts and reproduction.**

- compact reviewed row:
  [`data/singleton_knight_census_summary_20260716.csv`](../../../../data/singleton_knight_census_summary_20260716.csv);
- run summary:
  `working_data/constrained_rho_families/singleton_knight_census_n1000_20260716_summary.md`;
- raw rows, empty hit ledger, metadata, and logs: same directory and filename
  prefix `singleton_knight_census_n1000_20260716`;
- launch script:
  `working_data/run_singleton_knight_census_20260716.zsh`.

**Boundary.** This is bounded evidence and a regression panel, not the finite
certificate used by R45. Complete singleton closure instead uses the explicit
$n=3423$ asymptotic onset and the much larger standalone cycle-length theorem
CB-R8 below that onset.
