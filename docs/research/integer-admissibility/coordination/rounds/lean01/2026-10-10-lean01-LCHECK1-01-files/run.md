# LCHECK1 candidate validation and local replay handoff

Lane: `lean01/LCHECK1/01`. Candidate artifacts only; no production module,
package configuration, crosswalk or accepted source is modified by this delivery.

## Artifact mapping

| Delivered artifact | Intended use/destination |
|---|---|
| `tools/check_acceptance.py` | Standalone candidate evidence planner/checker; LCR1 decides any repository integration. |
| `tests/test_check_acceptance.py` | Focused Python evidence-accounting tests beside the candidate tool. |
| `CollatzCandidates/Validation/WordsFixtures.lean` | Candidate package-relative module `CollatzCandidates/Validation/WordsFixtures.lean`; compose with exact Words r2. |
| `CollatzCandidates/Validation/ProfileFixtures.lean` | Actual Profiles/Quotient/Endpoint consumer fixtures; compose with the exact dependency table below and record the pending Words correction. |
| `run.md` | Preregistered scope, exact workflow, outcomes and pending review/host checks. |

## Prerecorded scope and environment

Remote route: Linux x86_64, Python 3.12.14, no accessible prepared Mac worktree
and no Lean/Lake executable on PATH. This records the environment for source and
software-metadata checks only. It does not claim an alternative Lean execution
environment or inherit the Mac allowance. No mathematical search, numerical
probe, installation, dependency update, paid model or external compute is run.

Bounded software checks: Python syntax and the single stdlib unittest file
`tests/test_check_acceptance.py`, at most 30 seconds per foreground command.
Tests use small synthetic metadata/temporary Git fixtures and recorded fake
command receipts; they never invoke Lean, Lake or the bounded runner. Synthetic
success is a test of evidence rejection/handling, not formal coverage.

Commands, run from this artifact directory:

```sh
python3 -m py_compile tools/check_acceptance.py
python3 -m unittest discover -s tests -p test_check_acceptance.py -v
```

`WordsFixtures` was authored against Words r2 at
`80216a2640d5183ed1136231342f23c7b6c42f6b` and adds
`Mathlib.Data.Int.Basic` for its signed scalar examples. `ProfileFixtures`
imports only `CollatzCandidates.Endpoint` and uses the actual imported
profile, mass, common-content and endpoint APIs. Its exact reviewed inputs are:

| Dependency | Git blob |
|---|---|
| Words r2 | `f2d07fd4baa8c4f7acb49f2dfde7f375f88ee478` |
| Profiles r1 | `87e70baed4560194c52d49721c6543741245cac3` |
| Quotient r1 | `ff8a695b8ea557c8c0341b09fcb43d475bcadaa4` |
| Endpoint r1 | `e70f2df17436b828dcab348aadcb9ecfa5e4000d` |

[LCHECK1/05](../2026-10-10-lean01-LCHECK1-05-rev.md) identifies the three
bare `pow_add` references in Words r2 that its owner should qualify as
`Nat.pow_add`. This is a pinned-source API finding, not an observed compiler
run. The correction and its new revision remain pending; do not silently
substitute corrected bytes into the recorded dependency composition.
LCR1 owns narrow cache/import-list adjustments and exact dependency composition.

## What the candidate checker does

`tools/check_acceptance.py` has three stages, with no automatic Lean execution:

1. **prepare** runs the existing structural metadata checker, selects every
   accepted crosswalk entry plus any explicitly named proposed entries, records
   clean tracked input bytes and declared pins, and writes an exact request,
   generated plain Lean probe and bounded command argument arrays.
2. **capture**, after the successful build and **before the audit**, requires
   the exact build runner receipt and records the complete project proof-artifact
   inventory, including any `.olean.server` and `.olean.private` parts.
3. **check**, after audit and replay, requires successful exact command receipts,
   audit after the capture, replay after the completed audit, and the same complete
   artifact inventory. The reported accepted-root closure must account for that
   inventory and exactly match verbose replay. Symlink aliases, orphan proof
   artifacts, missing module-system parts and stale sidecars on plain modules fail.
   The result retains the acceptance-tool digest and hashes/paths of the request,
   snapshot, all three runner receipts and both audit/replay logs. Independent
   external gates remain explicitly pending.

The probe imports only `Lean` and `Collatz`. It never adds an adopted declaration's
module separately to make it appear reachable. It checks existence before axiom
collection and compares actual origin modules with the crosswalk. It rejects
candidate imports, incomplete module data, ambiguous first-import origins and
every axiom outside `propext`, `Classical.choice`, `Quot.sound`.
It audits all logical constants in accepted project modules, even those outside
the Collatz namespace. This deliberately also rejects unused private holes as
proposed accepted-package hygiene. Conditional theorem parameters remain allowed.

The generated probe is intentionally a plain non-`module` file, so the pinned
Lean module loader includes private transitive imports. Its namespace is
`CollatzCandidates.Validation`; it does not import a candidate audit library.
The API design was checked against Lean v4.34.1 source, not executed here.

The first adoption need not be predeclared accepted. LCR1 can stage the promoted
`Collatz` bytes and a crosswalk entry still marked `candidate`, with completed
proof candidate/revision, then pass `--proposed DECLARATION`. The tool never
changes adoption status. An empty selected set explicitly fails as zero research
coverage. The existing empty scaffold can remain structurally valid.

## Prepared-host command route

LCR1 alone stages/reviews promotion bytes and accepted-root/crosswalk/configuration
changes. Run acceptance in a stable assigned integration worktree without
concurrent edits. The coordinator root remains
`USER_HOME/Desktop/Projects/collatz`; do not substitute a per-worktree root
for shared command-slot accounting.

Example preparation, after exact staged code and metadata are committed:

```sh
python3 tools/check_acceptance.py prepare \
  --repo /PATH/TO/INTEGRATION_WORKTREE \
  --coordinator-root USER_HOME/Desktop/Projects/collatz \
  --out /PATH/TO/IGNORED/NEW_EVIDENCE_DIRECTORY \
  --lake USER_HOME/.elan/bin/lake \
  --python USER_HOME/Desktop/Projects/collatz/.venv/bin/python \
  --role integrator \
  --proposed Collatz.ACTUAL_DECLARATION
```

The illustrative declaration/path placeholders must be replaced by reviewed
actual values. The resulting `request.json` contains the exact **argument arrays**
for build, audit and replay. Execute them serially through the generated bounded
runner commands; retain complete streamed stdout/stderr logs and the runner's
own JSON receipt paths. Never strip the runner or increase resource limits.

After the planned build completes, run `capture` with `--request`, the actual
`--build-receipt` and a new `--snapshot` output path. Then execute the planned
audit command, followed by the planned replay command. Finally run `check` with
those same three paths, `--audit-receipt`, `--audit-log`, `--replay-receipt`,
`--replay-log` and a new `--result` output path. Retain complete logs. `--help`
gives exact flags. Do not overwrite old request/evidence files or convert nonzero
command exit, slot-busy, timeout, RSS failure or supervisor failure to success.

The candidate fixture check on the prepared LCHECK1 worktree is:

```sh
USER_HOME/Desktop/Projects/collatz/.venv/bin/python \
  USER_HOME/Desktop/Projects/collatz/tools/run_lean_command.py \
  --root USER_HOME/Desktop/Projects/collatz \
  --workdir USER_HOME/Desktop/Projects/collatz/lean/.worktrees/LCHECK1/lean \
  --role researcher -- USER_HOME/.elan/bin/lake \
  build +CollatzCandidates.Validation.WordsFixtures \
    +CollatzCandidates.Validation.ProfileFixtures
```

Compose the reviewed dependencies and both fixtures into that worktree first,
recording the separately reviewed Words correction. Building the empty candidate
root is not this check. The existing allowance permits repeated bounded checks
after concrete fixes; no new execution route or larger limits are requested.

For candidate fixture replay, retain the same bounded runner/root/workdir and
use the inner command below. The explicit sibling prefixes avoid mistaking a
Words-only or root-only replay for fixture coverage:

```sh
USER_HOME/.elan/bin/lake env leanchecker -v \
  CollatzCandidates.Words CollatzCandidates.Profiles \
  CollatzCandidates.Quotient CollatzCandidates.Endpoint \
  CollatzCandidates.Validation.WordsFixtures \
  CollatzCandidates.Validation.ProfileFixtures
```

This inner command is not authorization to bypass the runner. Keep the complete
verbose module manifest, successful receipt, exact dependency/fixture revisions
and reviewed axiom evidence. Candidate replay does not adopt these modules.
Both commands and the actual fixture axiom audit remain unexecuted here.

The new profile fixtures prove a concrete legal nonzero height, reconstruct
`[1,1,3]`, check its mass 4 and baseline 23, and derive failure of the positive
endpoint through `positiveProfileEndpointIff`. The same word on its exact
gap-gcd-2 scale has zero quotient height and baseline 19; its ordinary height
at index 2 is still 1. A separate actual profile invokes `profileGcdContent`
for common content 5 while its determinant 295 does not divide its numerator
665. The unit-modulus fixture invokes `profileEndpointIff` at the explicit
root 1 and explicitly checks that it lies outside C1's strict strip.

These are small adversarial consumer checks, not exhaustive proof, a raw-cycle
construction, or a replacement for independent exact-revision review.

## Evidence limits and review route

The tool does not authenticate arbitrary supplied logs against a hostile author.
It assumes LCR1 supplies the runner's actual locally captured outputs and preserves
the isolated worktree during the sequence. Before/after hashes cannot detect a
transient artifact replacement followed by restoration; preserve isolation across
all stages. The recorded source and artifact hashes are evidence bindings, not
signatures authenticating command execution. It does not execute or clean builds,
verify effective toolchain/cache/dependency identity, or establish that historical
semantic reviews cover changed imported definitions. These are explicitly pending
external gates in every result, not implicit successes. Declared pins, run revision,
recorded Lean/source/review revisions and source freshness are never conflated.

Ordinary `leanchecker -v Collatz` replays project modules using trusted imported
dependencies. It is the pinned Lean checker, not an independent semantic reviewer
or full Mathlib revalidation. No `--fresh` or full cache expansion is commissioned.

LWORD1 is the assigned independent tool/fixture reviewer. Internal read-only design
and code challenges helped prepare this candidate and cannot alone clear that
gate. LCR1 reproduces all accepted-revision checks and owns final adoption.

## Outcomes

On the recorded Linux/Python environment, the final candidate passed **45
stdlib unittest methods in 0.827 seconds**, exit code zero, under this bound:

```sh
timeout 25s python3 -B tests/test_check_acceptance.py
```

Exact tested tool SHA-256:
`c7644f34f9d64b6657f539510ca95d303b27f62eb45bc3eb74e84f1739e8d261`.
Exact test-suite SHA-256:
`78038854d75c3a3bdf327aaada473d3ad723264e3ef7ad1756c22ec97e6a882d`.

The suite was authored by a separate internal helper within the LCHECK1 lineage.
It found malformed top-level JSON report handling in the first candidate; that
defect is fixed and has a regression test. Independent internal code/API review
also found and resolved post-audit artifact capture, incomplete final evidence
binding, and rejection of ordinary Lake `.olean*.hash` sidecars. The exact final
tool above received no remaining blocking finding within its stated boundary.
Design-assisted internal review does not satisfy LWORD1's independent gate.

Passing cases include a complete **synthetic** Git/receipt workflow. Rejection
cases cover zero research coverage, missing/wrong-origin declarations, dropped
adopted entries, candidate imports, disallowed private-helper axioms, incomplete
module counts, malformed/stale/failed/wrong-command receipts, resource mismatch,
root-only or extra-module replay, substituted `--fresh`, artifact replacement,
late capture after an old audit, missing proof parts and symlink escapes.
Standard Lake hash metadata is excluded from proof artifacts. The final result's
seven evidence hashes and tool digest are checked. These are software evidence
tests, not synthetic substitutes for Lean execution or mathematical correctness.

Current actual Lean build, axiom and replay disposition: **not run;
prepared-host validation pending**. The acceptance tool, generated probe and
fixtures are candidates. LWORD1 reviews these exact artifacts; LCR1 reproduces
the actual compiled/imported/replayed result and owns adoption.

The later `ProfileFixtures.lean` addition does not change the tested Python
tool or suite above. Its exact Git blob is
`4a0d2d9ca93be87054fbb4c2cf47420b0a772109`; SHA-256 is
`eb27bb1f469499422f73849c21435096b61400dde90086831f642c786d9d38f6`.
An internal LCHECK1 reviewer other than its author checked the actual imported
API calls, hypotheses, natural-number computations and scope labels. That static
check reports no concrete fixture defect and does not clear LWORD1's gate or
establish elaboration. No additional Python test claim is made for this Lean
addition.
