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
  [`data/singleton_knight_census_summary_20260716.csv`](../../../../../../data/singleton_knight_census_summary_20260716.csv);
- run summary:
  `working_data/constrained_rho_families/singleton_knight_census_n1000_20260716_summary.md`;
- raw rows, empty hit ledger, metadata, and logs: same directory and filename
  prefix `singleton_knight_census_n1000_20260716`;
- launch script:
  `working_data/run_singleton_knight_census_20260716.zsh`.

**Boundary.** This is bounded evidence and a regression panel, not the finite
certificate used by CRF-R45. Complete singleton closure instead uses the explicit
$n=3423$ asymptotic onset and the much larger standalone cycle-length theorem
CB-R8 below that onset.

## E1 — Two-Knight-interval complementary-resultant census through $n=60$

**Status: exact exhaustive finite census; no uniform inference.**

**Domain.** Every row satisfying

```math
n\le60,
\qquad
D=2^n-3^u>0,
\qquad
z\le u<2z,
\qquad
\gcd(n,u)=1,
\qquad
z\ge4,
```

and every CRF-R51 cap $J\subseteq\{1,\ldots,z-1\}$ having exactly two maximal
Knight intervals.  This is `141` rows and

```math
\sum_{(n,u)}\binom z4
=738{,}963
```

exact cap polynomials.

**Method.** For each $Q_J$, `tools/probe_two_knight_resultants.py` computes

```math
R_2=\operatorname{Res}(Q_J,X^u-2),
\qquad
R_3=\operatorname{Res}(Q_J,X^n-3),
```

the complementary gcd, the exact Knight residue $Q_J(\gamma)\bmod D$, and
the two distinct intersections

```math
\gcd(D,R_2,R_3),
\qquad
\gcd(D,Q_J(\gamma)).
```

All operations use exact integer arithmetic.  Focused tests verify the row
predicate, complete interval count, CRF-R51 polynomial construction, Knight
evaluation, and the reported row-$(12,7)$ maximum.

**Result.** No cap violates the sufficient size inequality:

```math
\boxed{
\gcd(R_2,R_3)<D
\quad\text{in all }738{,}963\text{ cases}.}
```

The largest ratio is

```math
\frac{11}{1909}=0.005762179151388\ldots
```

at $(n,u)=(12,7)$ for

```math
Q(X)=X^4-X^3+X^2-X+1.
```

The census also distinguishes two kinds of overcount.  Raw complementary
gcds exceed the exact Knight gcd in `26,925` cases, often through factors
coprime to $D$.  More importantly, `73` caps satisfy

```math
\gcd(D,R_2,R_3)
>
\gcd(D,Q_J(\gamma)),
```

with off-diagonal switching factors in
`{5, 11, 17, 25, 41, 73, 109, 157, 277}`.  Thus complementary resultants do
not recover the exact Knight fiber, even after intersection with $D$.  No
case has $D\mid R_2$, $D\mid R_3$, and
$Q_J(\gamma)\not\equiv0\pmod D$; the switched component is always too small
to supply the full row modulus on this finite domain.

**Artifacts and reproduction.**

- row summaries:
  `working_data/constrained_rho_families/two_knight_resultants_n60_20260718.csv`;
- exact switched-component witnesses:
  `working_data/constrained_rho_families/two_knight_resultants_n60_20260718_witnesses.jsonl`;
- summary and progress:
  `working_data/constrained_rho_families/two_knight_resultants_n60_20260718.md`
  and `two_knight_resultants_n60_20260718.json` in the same directory;
- tool/test: `tools/probe_two_knight_resultants.py` and
  `tests/test_probe_two_knight_resultants.py`;
- reproduction:
  `screen -dmS two_knight_resultants_n60_20260718 /bin/zsh working_data/run_two_knight_resultants_n60_20260718.zsh`.

**Boundary.** This supports, but does not prove, the complementary-resultant
inequality for legal two-interval caps and therefore also supports the weaker
uniform nondivisibility target $D\nmid\gcd(R_2,R_3)$.  The `73` witnesses
disprove an equality or same-root interpretation of the complementary gcd.

The downstream prime-power refinement PLC-E1 further finds
$D\nmid R_2(Q_J)$ and $D\nmid R_3(Q_J)$ separately for every cap in this same
finite domain.  Its local tables, method, and tighter boundary are recorded in
[`../prime-local-coordination/prime-local-coordination-emp-results.md`](../../prime-local-coordination/results/prime-local-coordination-emp-results.md).
