# Lean coordination workflow evaluation

Date: 2026-10-19, America/Los_Angeles. Status: evaluation and proposed
operating transition; no resource-policy or mathematical-scope change is adopted
by this note. Evidence cutoff: fetched `main` at
`679908585` and the 25 hosted candidate-workflow runs visible at this cutoff.

## Decision in view

The [one-agent compiler trial](../coordination/rounds/lean01/2026-10-10-lean01-LCR1-04-int.md)
and [five-agent cloud trial](../coordination/rounds/lean01/2026-10-10-lean01-LCR1-05-int.md)
were explicitly bounded evaluations. The three changed-check allowance was a
coordination checkpoint for that trial, not a Lean soundness condition or a
property of the mathematical pilot. The earlier [coordination pilot evaluation](2026-09-22-coord-pilot-eval.md)
tested agent-owned work/evidence publication; LEAN01 now tests a distinct
compiler-feedback and formal-adoption loop.

**Assessment:** use the present cloud route as the supported candidate-check
mechanism for this repository. It has real passing and failing compiler feedback,
immutable source-bound reports, independent review, and one scoped adoption.
It is not yet a hands-off scaled formalization service: aggregate spend is not
enforced, reviewer/integrator capacity is manual, and the full endpoint consumer
has not cleared acceptance. Replace repeated ad hoc check renewals only after a
standing aggregate budget and monitoring policy are chosen.

## Evidence at this cutoff

| Observation | Evidence and limit |
|---|---|
| Feedback transport | 25 visible `Lean candidate cloud check` runs have 25 corresponding immutable JSON reports under `lean/check-results/`. The 21 `candidate`-mode reports comprise 10 `passed`, 9 `failed`, 1 `dependency_failed`, and 1 `not_ready`. The other four are the initial Words and transport trial modes. This establishes publication for the observed runs, not future service reliability. |
| Time | The 21 candidate reports' own `started_at`–`finished_at` intervals total 41.7 minutes; median 126 seconds, maximum 153 seconds. These intervals exclude some workflow setup and the separate publisher and are **not billed Actions minutes**. No cost ledger or measured monetary spend is claimed. |
| Useful failures | Compiler errors, missing inputs and a pinned peer failure were distinguished and preserved. The report identifies source commit, manifest, actual targets, peer pins, command results and diagnostics. [LCR1/05](../coordination/rounds/lean01/2026-10-10-lean01-LCR1-05-int.md) records all five initial branch outcomes and authenticated publisher behavior. |
| Adoption | [LCR1/07](../coordination/rounds/lean01/2026-10-18-lean01-LCR1-07-int.md) adopted 27 selected Words/Incoming declarations after independent promoted-byte review, a complete 80-declaration axiom inventory, accepted-root build and replay, with [hosted Lean CI](https://github.com/aaronksolomon/Collatz_Project/actions/runs/39193596853) passing. This demonstrates one complete acceptance path, not the remaining endpoint theorem. |
| Ongoing proof work | The latest LARCH1 [42-name candidate report](../../../../lean/check-results/LARCH1/1f50c0e6f62e6fdbca875c3594bb314d4f1f010a/39358932163-1.json) passed with allowed axioms; its newer 44-name physical-cut consumer is preregistered, not checked. LCYCLE1 [work/08](../coordination/rounds/lean01/2026-10-19-lean01-LCYCLE1-08-work.md) supplies source-only all-edge and strict-strip proofs, while its final Rooting repair remains uncompiled. Neither is adopted. |
| Resource envelope | The [LEAN01 board](../coordination/rounds/lean01/lean01-role-status.md) records the historical 3/3, first renewed 3/3 and latest 2-check-per-agent checkpoint for LCYCLE1/LARCH1. The hosted workflow enforces one concurrent job per branch, one Lean thread, 600 seconds/4 GiB per command and 25 minutes per job. The cumulative check count is a human coordination rule, not a CI-enforced quota. |

The run/report count was checked against the hosted workflow list and `main`'s
`lean/check-results/` tree at the cutoff. Report intervals were calculated from
the JSON timestamps, excluding fixture modes. Outcomes are compiler feedback;
independent source semantics, complete transitive axioms, accepted import
closure, checker replay and Codex adoption remain separate gates.

## What scaled, and what did not

The strongest design is the trust boundary: researcher-owned candidate branches
do not run their own package configuration in the trusted build; a read-only
compiler job copies only declared source and exact peer revisions. A separate
publisher authenticates the run and creates immutable feedback on `main`.
Passing candidate code cannot silently enter the accepted root. The 27-name
adoption exercised the complete downstream route, including correction of an
incorrect prose description of the observed `Classical.choice` axioms. The raw
inventory made that mistake recoverable without recasting compilation as proof
of statement fidelity.

The principal operational friction is now the **fixed three-check tranche**.
Both proof authors used it, returned with useful source-only successors, and
needed maintainer intervention before testing a narrow repair. That was
appropriate during setup evaluation, but repeated stop/resume cycles add
coordination work without improving per-run containment. The board also carries
historical checkpoint paragraphs and agent-owned last-return rows; readers must
distinguish those from the latest authority. Actual report counts are not yet
automatically reconciled with the allowance. A branch push can trigger CI even
when an agent has miscounted; the workflow protects one run, not aggregate use.

The remaining endpoint difficulty is mathematical and integration work, not
evidence that cloud feedback failed. LARCH1's candidate compiler PASS and
LCYCLE1's source-only new results have different trust states. Directly
promoting either would bypass the successful review/acceptance design.

## Proposed transition to a standing workflow

1. **Retain the proven boundaries.** Keep owned candidate branches, explicit
   manifests and 40-character peer pins, immutable reports, read-only compile
   credentials, separate publisher, local source review, full accepted-root
   build/axiom/replay and independent semantic review. Do not broaden the
   mathematical pilot or add a new service as part of operations scaling.
2. **Measure actual consumption.** Add a small read-only usage summary derived
   from hosted run metadata plus immutable reports: run/report correlation,
   per-agent changed checks, wall time including setup/publisher, failures by
   stage, and missing/stale peer pins. Retain the raw report as authority. A
   weekly snapshot gives the maintainer and LCR1 a real basis for a budget;
   no fabricated dollar estimate is needed.
3. **Replace per-resume tranches with a standing rolling budget.** Decide a
   team-wide weekly Actions-minute ceiling and per-agent fair-share warning
   after measuring complete job time. Keep the existing hard per-run bounds.
   Warn before the ceiling and stop *new changed checks* at it; source work and
   independent review continue. Reserve explicit approval for dependency
   upgrades, services, paid models, large searches or sustained overruns.
   Avoid an automatic unlimited branch-push loop; whether to enforce the
   rolling ceiling in CI or through an authenticated dispatch gate needs a
   separate implementation review.
4. **Use event-based integration.** At a newly passing exact proof delta,
   request independent semantic review once, then have LCR1 assess promotion
   against source freshness and accepted-root checks. Reuse unchanged reviews
   and pins. A failed compiler check returns diagnostics to its owner; it does
   not require a five-agent synchronization or status-only round.
5. **Keep one current operations pointer.** The board should point to the
   latest active budget and exact frontier while preserving historical
   checkpoint receipts. Researcher status rows remain their own last reports,
   not telemetry. A short generated usage view can report current counts
   without editing those rows or duplicating the proof ledger.

## Adoption gate for the operating transition

Make the standing budget decision after the current two-check LCYCLE1/LARCH1
checkpoint produces its actual results. Before changing the contract or CI,
confirm: every run has a correlated report or an explained missing-report
incident; full hosted-job time is measured; the budget is tolerable to the
maintainer; the usage view agrees with branch/report history; and the accepted
root still passes after any new adoption. A complete endpoint adoption is **not**
needed to make candidate checking routine, but it is needed before describing
the two-consumer mathematical pilot as complete or exporting this workflow as
generally validated across research programmes.

The next decision is the aggregate recurring resource envelope and whether
enforcement should be advisory first or automatic. Until then, the current
[board checkpoint](../coordination/rounds/lean01/lean01-role-status.md) controls
changed checks; this evaluation grants none and does not resume a researcher.

## Subsequent decision — 2026-10-20

The maintainer chose a standing Phase II allowance for meaningful in-scope
candidate iteration, retaining the existing hard per-run limits and review
gates without an aggregate rolling cap at this stage. The authorized operating
contract, exact baseline, independent review request and usage-escalation conditions are in
[LCR1/08](../coordination/rounds/lean01/2026-10-20-lean01-LCR1-08-int.md).
The earlier rolling-budget recommendation remains the evaluation's historical
proposal, not the active policy.
