# Supplied-parent target checker — engineering interface C0

Owner: [LOP8/04](../2026-10-02-cr10-LOP8-04-work.md).
This adapter is ready for fixed-input checks and independent replay against
OTTR10's primary implementation. It is not E1/R0, a search driver,
a new mathematical decoder, or authorization for a research population.

## Input and exact meaning

Supply one positive coprime row `n,u`, one full legal `parent_L` with both
zero endpoints, and 1–16 distinct named integer target masses. Optional
`core_child_L` specifies the complement of one required upper core on that
same parent. The present implementation caps physical length at 256. It cannot
materialize cycle-scale astronomical rows or accept an unspecified tail.

Each target uses the existing TRA decoder on the child numerator
$\rho(\mathrm{parent})+4T$. It then checks composition, exact numerator,
canonical legality, same-parent containment and replay of the removed cell
mass. Matching a residue alone is insufficient. For a required core, the
decoded child must also lie inside its specified complement.

The report distinguishes absent targets, exact proper filters, empty/full
removals, and a realized filter missing the required core. The joint flag means
all the named proper filters are realized on the supplied parent and contain
the supplied core. It imposes no additional relations between these filters.
Their union mass counts each physical cell once. The report includes the
parent's full determinant phase; zero phase is never inferred from neutrality.

Source implementation reused: `tools/probe_tra_dense.py::decode_lift` and its
existing parity decoder; `collatz/mcc.py` supplies profile/order/mass semantics.
Canonical authority remains OAC-R19 and the TRA reconstruction priors. No new
mathematical novelty or actual-return population is asserted.

## Reproducible known control

From the repository root, substituting a new output path (overwriting is refused):

```sh
PYTHONPATH=. .venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr10/2026-10-02-cr10-LOP8-04-files/code/target_check.py --input docs/research/integer-admissibility/coordination/rounds/cr10/2026-10-02-cr10-LOP8-04-files/known-pair.json --output /private/tmp/cr10-known-pair-check.json
```

The [input](known-pair.json) is the existing carry-five fixture from
`collatz.mcc_theory.neutral_pair_control`. Expected child word:
`110110111010111011101101000`; ten removed cells; mass 25,387,825;
parent and child phase 1,750,488. This is a nonzero-phase control.

[Focused tests](code/test_target_check.py) cover that known pair, exact union
accounting, required-core failure, empty/full removals, mass-range rejection,
dyadic alias and outside-parent rejection, schema validation and the row-size cap. They are
engineering regressions on fixed fixtures, not research execution or an
independent proof review. Run with `PYTHONPATH=. .venv/bin/python -m pytest`
and the test file path.

## Connection to a future E1 run

OTTR10 retains E1/R0 ownership. Before selecting inputs, distinguish:

1. Parameter admission under inherited row, criticality, quotient and return
   predicates. Prior-dominated inputs are controls, not fresh exclusions.
2. An explicit full parent or a sound declared family of completions. This
   checker only handles the former; a finite prefix is not a parent witness.
3. Exact target realization on that one parent. Failure identifies the first
   unsuccessful gate and its decoded candidate; success supplies exact children.
4. Additional actual-return/zero/minimality/population predicates, each separately
   proved or checked. This adapter does not certify those predicates.

Scale comparisons need a declared family and fixed or explicitly varying
criticality/depth/geometry. Rejecting all selected nonzero controls would only
describe those controls. A meaningful central search should discriminate a new
connector, a scalable escape, or a precise limitation of the observation model.

## Execution boundary

Only the named fixture regressions have been run. New inputs used as mathematical
evidence need the applicable preregistration. A central research batch additionally
needs its concrete authorized domain and a detached streaming driver; this CLI
alone is not that driver. No broad or paid computation has been dispatched.
