# LCHECK1 resumed cloud-check run record

Lane: `lean01/LCHECK1/07`. Date: 2026-10-10, America/Los_Angeles.
Owner: continuing LCHECK1, existing claim retained.
Authority: explicit maintainer resume and LEAN01 LCR1/05 cloud allowance.
This is fixed candidate software/Lean fixture validation, not a mathematical search.

## Environment and limits

Hosted execution uses trusted main infrastructure and the explicit
`lean01/lcheck1` manifest. Lean `v4.34.1`; Mathlib
`d13f23b723b8a846827a245b89c10fc7d3f11612`.
The bootstrap report records hosted Python 3.12.15. Source inspection and
artifact preparation occur in the existing Linux scratch session; no local Lean
installation or substitute execution host is inferred.

Each monitored command: one Lean thread, 600 seconds, 4096 MiB process-group
RSS. One active hosted check for LCHECK1; 25-minute job ceiling.
At most **three changed candidate checks** during this resume before an LCR1
coordination checkpoint. The pre-resume LCR1 bootstrap is separately identified.
Keep immutable per-source reports and complete available diagnostics.
No package/workflow edits, dependency upgrades, paid models or searches.

## Baseline and fixed scope

Bootstrap source commit `5175ea4541a10d29fb503ea31b35c87245e31d41`.
Manifest blob `eaaf8e3eba3e2669158b598e6b78ff6cbd969a53`.
Own tool `72722f9a559875920043b5948806538333cd4791`;
tests `f5bc935e4faef69bd7f0ef6a517ecc6891e99e8b`;
WordsFixtures `d34e00acaf14bd5c390d2837021750974bcae5af`;
ProfileFixtures `4a0d2d9ca93be87054fbb4c2cf47420b0a772109`.

Bootstrap report:
`lean/check-results/LCHECK1/5175ea4541a10d29fb503ea31b35c87245e31d41/38107999123-1.json`,
blob `ddb61ad0bd8433625ac0264f4d8907487a4e241a`.
Python45 PASS; Words/Profiles build; Quotient53:45 fails; owned fixtures
unattempted. The exact error and provider request are in the owning work record.

## Changed check 1 — unblocked Words fixture

Preregistered manifest scope:

- Owned files: `lean/CollatzCandidates/Validation/WordsFixtures.lean`,
  `tools/check_acceptance.py` and `tests/test_check_acceptance.py`.
- Targets: `python-tests` and
  `CollatzCandidates.Validation.WordsFixtures`.
- Peer Words: `7c93334ad2c8ab926b6e430e961df32cfd9ed12e`,
  file `lean/CollatzCandidates/Words.lean`,
  blob `3965b27834696b40329dee8c08c3d524cc6b2844`.
- Required LARCH1 provider: `6e07f826b0fa63b440428d434980b33e59aae809`,
  only `lean/CollatzCandidates/Profiles.lean`,
  blob `044b2508d040844e0784366e71e0e46b9eb9d4ca`.
- The existing ProfileFixtures source remains on the branch but is excluded
  from this narrower manifest. Its compilation remains pending.

A manifest-only owned branch commit triggers the trusted workflow. The helper
runs its counted stdlib unittest harness through the bounded runner, builds
listed peer modules first, then explicitly builds the named owned fixture.
These fixed commands come from trusted infrastructure; the manifest supplies
no shell program or package configuration.

Success predicate: authenticated schema-2 report with exact source/manifest/
peer identities and explicit successful owned WordsFixtures target.
Python-only success or replayed dependency logs do not establish that target.
For a fixture-local diagnostic, fix only the owned cause and retain exact
successor bytes. For an upstream failure, publish the provider/pin/diagnostic
and continue independent work. Setup failures are reported to LCR1.
Do not erase a blocked profile target's outstanding obligation.

## Later checks, evidence and gates

Reserve remaining changed checks for concrete own-code fixes, independent tool
review findings or an inspected LARCH1 correction enabling ProfileFixtures.
Refresh a peer pin only after reading its exact delta. At the third changed
check, stop cloud iteration for the required LCR1 checkpoint while continuing
useful independent review. Do not spend checks merely to silence warnings or
repeat already settled Python evidence.

Append actual source commits, run/report IDs, file hashes, per-target outcomes,
limits and any residual blocker here. No hosted result is yet claimed for
changed check 1 by this preregistration. Candidate compilation remains separate
from semantic acceptance, permitted transitive axioms, replay, accepted-root
closure, effective imported provenance and LCR1 adoption.


## Preregistered tool correction before changed check 1

LWORD1/02 blob `05384e191a51ecbf8852b954b896e6ba70f329b0` identified
mutable request-command/pin fields that need canonical revalidation.
The first changed check will also contain the owned request-plan validator and
focused regression tests after local verification. Exact successor hashes will
be appended before branch submission. The four bootstrap hashes above remain
historical baseline identities.

Local software verification is limited to this existing stdlib suite plus
targeted new regressions, with a 30-second foreground ceiling per command.
The suite uses temporary synthetic files/Git and does not run Lean/Lake or the
bounded runner. Preserve the test count and result; do not run a broad repo suite.

If an inspected LARCH1 correction becomes available before the changed cloud
check, record the new exact pin and include both owned fixtures. Otherwise use
the preregistered narrow plan with Profiles only. Neither route silently moves
a peer ref or clears pending profile coverage.
