# CE-01 independent theory audit 01

Date: 2026-09-21. Status: authorized; prepared for launch.

## Question and fixed input

Independently audit CE-a–CE-d from the connected-GPT CE-01 return against a
dependency-closed selection of the authoritative RR and TRA sources. Check
definitions, quantifiers, algebra, inequalities, endpoint attainment, legal
descendant claims, exact response congruences, edge cases, and every asserted
dependency. Do not perform computation or propose a replacement research
program.

The exact submitted input is
[`2026-09-21-CE01-audit-01.md`](../prompts/2026-09-21-CE01-audit-01.md).
It contains CE-a–CE-d and full authoritative sections RR-C.1–C.6, RR-R14,
RR-R18, RR-R22, RR-R24, RR-R33, TRA-HC, TRA-S113, TRA-S116, TRA-S127 and
TRA-S128. CE-e is already locally audited and is included only through the
promoted S128 consequence needed to assess CE-d's final scope.

## Model, limits, and dispositions

- One `tnh-gen` invocation using `gpt-5.5`, reasoning `medium`, maximum 12,000
  output tokens. The installed `tnh-gen` 0.4.2 registry does not yet recognize
  the suggested GPT-5.6 Sol/Terra/Luna identifiers.
- Existing effective spend ceiling: USD 1.50. No numerical search, tools, or
  follow-up model call is authorized by this preregistration.
- Detached `screen` execution with a live status JSONL, output file, combined
  log, wrapper heartbeat, exit code, and manifest under
  `working_data/descent-completion/ce01-audit-01/`.
- **Pass:** preserve the per-claim dependency map and send CE-a–CE-d to local
  source reconciliation/promotion.
- **Repairable:** preserve the first invalid step and minimum corrected claim;
  Codex checks the repair locally and routes material changes to GPT.
- **Fail/unverifiable:** preserve the counterexample, missing premise, or exact
  proof debt; do not promote the affected claim. Unaffected claims proceed.
- **Tool/model failure:** preserve status/logs and diagnose the workflow; do not
  treat absence of a review as mathematical evidence.

## Execution addendum — bounded recovery

Attempt 01 used the registered `gpt-5.5` model at medium reasoning and reached
the provider successfully, but exhausted the 12,000 completion-token allowance
without emitting answer text. `tnh-gen` terminated with
`EMPTY_CONTENT_WITH_TOKENS`; this is a tool/model outcome and supplies no
mathematical review.

One recovery invocation keeps the same input, model and reasoning level while
raising the completion allowance to 32,000 tokens. The effective total spend
ceiling remains USD 1.50. The recovery uses a new local run directory and may
not overwrite attempt 01. No further retry follows another empty response.

**Approval status:** proposed, not launched. Automatic approval review rejected
the expanded recovery because the maintainer had explicitly selected the
12,000-token run but had not explicitly approved a second paid transmission at
32,000 completion tokens. The recovery requires that explicit approval.

## Maintainer-approved model-max recovery

The maintainer identified the fixed completion ceiling as the known failure
mode and explicitly authorized an unconstrained trial using the newly registered
GPT-5.6 family. The recovery therefore uses `gpt-5.6-sol`, reasoning `medium`,
and `--no-max-tokens-limit`; the registry resolves this to the model's 128,000
maximum safe output tokens.

For Sol, `tnh-gen`'s conservative preflight prices the entire possible output,
so the existing USD 1.50 setting would block model-max mode before transmission.
A run-local USD 3.00 preflight ceiling permits the registry's approximately
USD 2.61 worst-case estimate for this 51,759-character packet. This is a safety
allowance, not a requested output length or expected charge. The input and task
are unchanged. This is the only model-max recovery; no automatic retry follows.

## Outcome

The model-max GPT-5.6 Sol recovery completed successfully in 151 seconds and
returned an 18,156-character review. It passed CE-c and labeled CE-a, CE-b and
CE-d unverifiable because it reported several RR-C.6 definitions as absent,
although those definitions occur verbatim in the submitted packet. Local source
reconciliation and the tracked coordination receipt resolve that discrepancy;
only CE-c is promoted before GPT reviews the remaining dependency verdict.
