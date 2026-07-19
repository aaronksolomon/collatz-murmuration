# Prime-Local Coordination

Status: active IA exploration program  
Opened: 2026-07-18

This workspace searches for the simplest exact obstruction that coordinates
the distinguished arithmetic, bridge/Green, and carry/address representatives
of the resonant-extension class.  It is downstream of the class-level
unification RE-R1--RE-R6 and distinct from the resonant-extension audit:
resonant extension identifies the common object, while this program asks which
representative-level constraints cannot coexist on one legal candidate.

WU-R19--WU-R20 remove nonzero phase carry from the final positive-cycle branch
and identify its canonical quarter split as a reciprocal cylinder contact.
Accordingly, this workspace supplies the arithmetic endpoint of the current
Occam target: reduce every admissible nonzero bridge to a bounded-rank cap or
local circuit, then exclude it by the canonical R54 resultant $R_2$.
RBN-R3--RBN-R4 now supply the exact tame off-diagonal decomposition and the
clean modular factor-degree gate used by this arithmetic endpoint.

The first phase is deliberately narrow.  It keeps the exhaustive E1 family of
legal two-Knight-interval caps and changes the unit of observation from a row
maximum to one cap and one prime power $p^e\parallel D$.  No larger row range
is justified until that table distinguishes the simplest theorem candidates.

## Documents

- [`prime-local-coordination-directions.md`](./prime-local-coordination-directions.md)
  — governing objective, exact data model, theorem ladder, escalation gates,
  and stop criteria.
- [`prime-local-coordination-work.md`](./prime-local-coordination-work.md) —
  active append-only program and computation ledger.
- [`prime-local-coordination-emp-results.md`](./prime-local-coordination-emp-results.md)
  — exact finite prime-local refinement of the E1 two-Knight census.
- [`../reciprocal-band-norm/reciprocal-band-norm-results.md`](../reciprocal-band-norm/reciprocal-band-norm-results.md)
  — RBN-R3--RBN-R4 tame norm and factor-degree theorems, together with the
  reciprocal-band results used by the geometric handoff.
- [`../resonant-extension/resonant-extension-results.md`](../resonant-extension/resonant-extension-results.md)
  — imported class-level master theorem.
- [`../snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md`](../snapshots/ia-low-complexity-one-resultant-reframe-2026-07-18.md)
  — current cross-program proof path and audited PLC-E1 asymmetry.
- [`../constrained-rho-families/constrained-rho-families-results.md`](../constrained-rho-families/constrained-rho-families-results.md)
  and
  [`../constrained-rho-families/constrained-rho-families-emp-results.md`](../constrained-rho-families/constrained-rho-families-emp-results.md)
  — R47--R54 and the governing E1 finite evidence.

## First Tool

`tools/probe_two_knight_prime_local.py` builds three streaming artifacts:

1. one cap row testing direct and single/complementary-resultant predicates;
2. one row for every $(Q,p^e)$ with exact capped valuation depths;
3. a switch-only JSONL witness ledger retaining full exact resultants.

Routine runs and interpretations remain under
`working_data/prime_local_coordination/`.  Nothing enters a canonical results
or empirical-results file until the program has a stable theorem-relevant
finding at a reviewed finite scope.

## Scope Boundary

- Do not treat the different lenses as independent probabilistic filters.
- Do not collect Green/carry feature panels for the full cap population.
- Join additional representatives only to a theorem-defined arithmetic hard
  core.
- Do not extend $n>60$ while the canonical $R_2$ theorem and the geometric
  low-complexity reduction remain symbolic open debts.
