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

## Final preregistration for changed check 1 — both fixtures and corrected tool

The conditional expansion above is now exercised **before submission**.
LARCH1's exact inspected successor
`1bd6c8fec0f35d805623a569fc6a5d125d3c484d` repairs only the Quotient
power-add proof and appends two Endpoint adapters. Its immutable schema-2
report `lean/check-results/LARCH1/1bd6c8fec0f35d805623a569fc6a5d125d3c484d/38108550005-1.json`,
blob `8334011af27f6cbf186dda7169ebb03c2b28c65f`, records PASS for all
three named modules. Root LCHECK1 inspected the actual delta and report;
an internal read-only challenge agreed on the restricted static semantics.

The actual manifest is blob `dc9b07d9c8539f1963b6dfd9fae8e5d8b88e990c`,
SHA-256 `dac1cc8789c85fb6696baed9ccb281620e9c8e398c6e6e85f9282be648f1099c`. It lists all four
owned source files and exactly these targets: `python-tests`,
`CollatzCandidates.Validation.ProfileFixtures`, and
`CollatzCandidates.Validation.WordsFixtures`. This supersedes the earlier
narrow target proposal without spending a check on that proposal.

Exact dependencies:

| Provider commit | File | Git blob |
|---|---|---|
| LWORD1 `7c93334ad2c8ab926b6e430e961df32cfd9ed12e` | `lean/CollatzCandidates/Words.lean` | `3965b27834696b40329dee8c08c3d524cc6b2844` |
| LARCH1 `1bd6c8fec0f35d805623a569fc6a5d125d3c484d` | `lean/CollatzCandidates/Profiles.lean` | `044b2508d040844e0784366e71e0e46b9eb9d4ca` |
| same exact LARCH1 commit | `lean/CollatzCandidates/Quotient.lean` | `514123de25abc7a00d7388af338ea7f7c69fdc55` |
| same exact LARCH1 commit | `lean/CollatzCandidates/Endpoint.lean` | `47e59c70624d216a82056a8049fb4989c241be97` |

Owned tested/submitted bytes:

| File | Git blob | SHA-256 |
|---|---|---|
| `tools/check_acceptance.py` | `7f629be1dd664b2c8b9438ac9669562bd29a9a4f` | `847dd56ebc8d535d76235780a7d3e669f5d123d67e59999f5fb1b0148b2e8b43` |
| `tests/test_check_acceptance.py` | `63086cc6ca66ba06913de3e94a7679a0fec6df17` | `0e05da259749d883091e0df2cc8cf81b5347e22323144f1e670329e7e8cd09a3` |
| `lean/CollatzCandidates/Validation/WordsFixtures.lean` | `d34e00acaf14bd5c390d2837021750974bcae5af` | `3f6028f1567a5bb882966e68f8779c2fda2b34134fe758277475a9f62fde041e` |
| `lean/CollatzCandidates/Validation/ProfileFixtures.lean` | `4a0d2d9ca93be87054fbb4c2cf47420b0a772109` | `eb27bb1f469499422f73849c21435096b61400dde90086831f642c786d9d38f6` |

The two fixture files are byte-identical to the bootstrap. Only the tool,
tests and manifest change on `lean01/lcheck1`, based on
`5175ea4541a10d29fb503ea31b35c87245e31d41`.

Actual local command:

```text
timeout 30s python3 -B /workspace/scratch/05d2ec914610/candidate-lcheck1/tests/test_check_acceptance.py
```

Result: **52 test methods PASS, 0.832 seconds, exit 0**. Seven new metadata
methods and 17 additional synthetic workflow mutations exercise request-plan
validation. Matching receipt and snapshot hashes are refreshed in the
mutation cases, so rejection cannot be credited merely to a stale request
digest. Both `capture` and `check` reject altered command/pin plans.
The suite ran no Lean/Lake, actual bounded runner, or hosted command.

The correction reconstructs both complete command dictionaries with the same
constructor used by `prepare`, validates request schema/identity/role/time/
absolute paths, and rereads actual toolchain and Mathlib manifest pins before
receipt processing. LCR1's selected absolute executables and coordinator root
remain external trusted inputs. Internal LCHECK1 code challenge found no
remaining blocker in this narrow correction; **LWORD1's independent delta
review remains pending**.

Changed cloud checks used before this submission: **0 of 3**.
Success requires explicit successful named owned fixture targets in the exact
new source/manifest report. The passing provider report does not establish
either owned fixture. Append the actual source commit and result after push;
no new LCHECK1 hosted outcome is claimed here.

## Changed check 1 — actual submitted revision and PASS

Submission on `lean01/lcheck1`:
`448dd561ede955d495e8b12d613a5d530352ffea`, parent
`5175ea4541a10d29fb503ea31b35c87245e31d41`. The exact three-path
delta is the corrected tool, tests and manifest. All five candidate/manifest
files were fetched after the non-force branch update and matched the recorded
contents and Git blobs. No fixture bytes changed.

Preregistration was published first on main at
`987d3ade44147d197eff4dbaf9727d65ac1a925f`. That exact main commit
is also the infrastructure commit named by the resulting hosted report.

Run: [38109016088, attempt 1](https://github.com/aaronksolomon/Collatz_Project/actions/runs/38109016088).
Immutable report:
[38109016088-1.json](https://github.com/aaronksolomon/Collatz_Project/blob/main/lean/check-results/LCHECK1/448dd561ede955d495e8b12d613a5d530352ffea/38109016088-1.json),
Git blob `dedbb8ad5b48a1856e2043c1244d144241a5a892`.
Schema 2; status **`passed`**; evidence kind
`candidate-compiler-feedback`; diagnostics not truncated.
Started 2026-10-11 03:38:28.622005 UTC; finished
2026-10-11 03:41:01.386216 UTC.

LCHECK1 compared the full manifest plan, exact source commit, manifest blob
and SHA-256, all four owned file blobs/SHA-256s, all peer commit/file
blobs/SHA-256s, explicit targets, runtime pins and resource limits with the
preregistered composition. They match. Every recorded command exits 0.

| Actual stage | Result | Outer duration | Runner duration / peak group RSS |
|---|---|---:|---|
| Counted stdlib Python discovery for `test_check_acceptance.py` | 52 tests PASS; suite time 4.139 s | 6.525 s | 6.19 s / 28.3 MiB |
| Lean runtime version | Lean 4.34.1, exit 0 | 63.467 s | Complete in immutable report |
| Exact requested Mathlib cache roots | Exit 0 | 30.488 s | Complete in immutable report |
| `lake build +CollatzCandidates.Words` | PASS | 1.903 s | 1.81 s / 1,832.7 MiB |
| `lake build +CollatzCandidates.Profiles +CollatzCandidates.Quotient +CollatzCandidates.Endpoint` | All three dependencies PASS | 7.860 s | 7.82 s / 2,584.4 MiB |
| `lake build +CollatzCandidates.Validation.ProfileFixtures +CollatzCandidates.Validation.WordsFixtures` | Both owned fixtures PASS | 3.149 s | 3.10 s / 2,545.8 MiB |

The trusted cloud helper runs the counted Python harness first through the
bounded runner. The report records `Discovered 52 candidate Python tests`,
all test names with successful results, and `Ran 52 tests in 4.139s / OK`.
Its later compiler output explicitly records successful builds of both
owned fixture modules. Neither a Python-only pass nor dependency replay
has been substituted for those target results.

The bootstrap Quotient dependency failure and unattempted fixtures remain
historical facts. This new exact composition clears both owned fixture
compilation obligations. Its fixed Words fixtures use actual shared
definitions; its profile fixtures exercise the actual legal reconstruction
and endpoint APIs, including the nonflat/divisor-versus-exact-gap examples,
automatic-content-versus-full-divisibility distinction, and the trivial
endpoint outside the strict source strip.

No concrete own-code or fixture failure remains. **Changed checks used:
1 of 3.** Do not spend the remaining allowance on redundant reruns or warning
cleanup. The unused checks do not authorize a peer edit or bypass any
independent review gate.

This hosted run does not execute the acceptance tool against an integrated
accepted root, generate its actual Lean audit, or run `leanchecker`.
The Python workflow evidence is synthetic software testing; the fixture
builds are actual Lean compilation. The tool still produces “acceptance
pending,” and LWORD1's independent correction review and LCR1's integrated
closure/axiom/provenance/replay/adoption checks remain required.
