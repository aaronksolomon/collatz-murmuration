# TOPAZ2/02 — preregistered independent three-head certificate check

Date: 2026-10-31, America/Los_Angeles. Owner: TOPAZ2.
Status at registration: **not executed**. This is a new narrow finite check
following the no-execution semantic review in agate-head-review.md.
The fragment theorems and compensation family remain analytic results.

## Exact domain and decision

Independently verify only the three explicit AGATE2/03 A7 certificates at
ordinary roots 703, 1055 and 1583, exactly 64 shortcut steps per root.
Input is the unchanged three-root-certificate.json at Git blob
2cc08c36a96bb0e8eace92fd997f1d0ed83dc605, preserved byte-for-byte as
agate-three-root-input.json. The target row is (10456,6597).

For each given word, verify length, binary alphabet, odd count, actual
native bits and final integer endpoint. Independently form the affine
numerator from the listed word's odd positions; check the reported numerator,
power of three, endpoint identity and positive exact margin
604 rho(U) - m 3^a. Reuse the independently reviewed implication
eta<1/604 and canonical E64 completeness; do not recompute either.

This test does not check the reported full-count lower-root ceilings, the
other 67 heads, the history-conflict graphs, or any expanded native horizon.
It is not a new root census and does not construct a returning cycle.

## Command and resource limits

From this artifact directory run once:

    python -I -S verify_agate_three_roots.py

The checker uses only the Python standard library, with 20-second wall alarm,
20 CPU seconds, 256 MiB virtual-address-space cap, and at most 64 KiB of
receipt output. Isolated startup avoids inherited Python package mappings.
There are exactly 192 planned native transitions (3 times 64), plus bounded
integer checks on the three supplied words. No network, package installation,
subprocess, external job, Lean, randomized test or automatic domain expansion.

All source inspection, document/hash checks and publication are outside the
research transition count. They do not authorize a wider numerical predicate.

## Outcomes and preservation

- PASS: all three native and arithmetic witnesses agree; publish the
  independently obtained exact fields and bounded run counters. This
  discharges only the three-root finite obligation of A7.4, conditional on
  its adopted canonical dependencies and separately reviewed proof.
- FAIL: preserve every discrepancy and completed-transition count. Do not
  adopt the affected certificate or silently replace its word/root.
- Resource or execution failure: preserve output and partial receipt, with
  no mathematical conclusion. At most one correction rerun is permitted
  for an implementation/startup defect, with unchanged roots, words, horizon
  and mathematical predicate; preserve both attempts and account for both.

Preserve this preregistration, independent checker, exact input, raw stdout/
stderr and JSON receipt, including SHA-256 hashes of checker and input.
The preregistration, input and checker are published before execution.
No change to another agent's files is authorized.

## Pre-execution static-review correction — no run consumed

The independent reviewer found two execution-contract issues before any
research execution: the Python platform-description helper could launch an
incidental uname subprocess, and a hard resource kill could bypass the
final receipt write. Neither affects the mathematical predicate.
The published first checker is retained, unexecuted, as its inspected source.

The actual registered command is now:

    python -I -S verify_agate_three_roots_v2.py > agate-three-root-run.log 2>&1

Version 2 removes the platform helper and records sys.platform directly.
It adds an initial saved receipt and a saved checkpoint after each complete
head; wall-alarm and soft CPU signals raise a handled timeout. The CPU soft
limit is 19 seconds and the hard limit remains 20, within the original cap.
All roots, words, mathematical checks, 192-transition ceiling, memory and
receipt-file size limits remain unchanged.

For an uncatchable hard termination, the last saved complete-head count is
a LOWER BOUND on executed transitions, with at most 64 additional transitions
in the unfinished head. Preserve that checkpoint and raw log rather than
claiming an exact count unavailable after such a termination. A successful
receipt records the exact count. The 64 KiB bound is per saved receipt file;
checkpoint replacements do not enlarge the research domain.

This is a pre-execution source correction, not an experimental rerun.
The original and corrected sources, this appended registration and their
published Git revisions remain available. No research attempt has yet run.

## Executed outcome — PASS, one attempt

The corrected command ran successfully on 2026-10-31 (America/Los_Angeles),
with process exit code 0 and elapsed checker time about 0.001335 seconds.
It executed exactly **192 native transitions**. All nine declared checks
passed at each of the three roots; there were no parity disagreements,
arithmetic discrepancies, resource failures or correction reruns.
The original checker was never executed.

The prerequisite publication was verified before execution:

- Initial registration commit d0a5a0d8bbde61744637fdef839c4d6e0af038c8.
- Exact input commit 77307925ed8b4b08ccbe805aac9e6fc0b224fbf7; blob
  2cc08c36a96bb0e8eace92fd997f1d0ed83dc605.
- Corrected checker commit 55f3dbe97cb936122961ee766e50354f1c01685e;
  blob f9a83c6c3ccdb9b5fa00f53052bb7c3cc9498833.
- Appended correction registration commit
  91e468a22e637b91a303c4662ed8c883fd83d946; blob
  be45be175f57f6a57ac0617430ff7f14ac25b93f.

Preserved output: [raw log](agate-three-root-run.log) and
[exact JSON receipt](agate-three-root-receipt.json). The receipt records
the input and executed-code SHA-256 hashes, environment, words, independently
computed numerators/endpoints/margins and all check outcomes.
[Static checker review](agate-three-root-code-review.md) records the
pre-execution correction and its independent acceptance.

This is an independent replay of AGATE's three supplied witnesses, because
TOPAZ2 did not author A7 or its evidence and used a separate checker.
It is not an independent reproduction of E64, the other 67 head outcomes,
the fixed-count ceilings or A6's overlap graph. Together with the separate
semantic review and adopted canonical dependencies, it discharges the new
three-witness obligation for A7's all-sector minimum bound 2111.
Canonical adoption remains a separate responsibility.
