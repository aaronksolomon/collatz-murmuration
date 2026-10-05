# OTTR10/26 fixed-fixture validation — preregistration

Created 2026-10-04 (America/Los_Angeles; Git chronology).
Owner: continuing OTTR10. Authority: current explicit CR11 resume and shared bounded-local-check contract.
No search or new word selection is authorized by this record.

## Question and fixed inputs

Primary input: ORCA11/08 O8-P4, source blob `7ef1cc38da7780a4bde5ca89b7406d9e25a2f4bb`, exponent word `(3,1,1,1,3,2,1)`, D=1909=23*83.

1. Reconstruct the seven full numerators and the proper block table modulo 23.
2. Verify local integrality and all 42 proper-block units modulo 23.
3. Evaluate k=1 CIS modulo D and its two prime factors. Evaluate the first visible normalized k=1 equation at p=23, including S,T,Theta and its root.
4. Compare that pinned root with the exact positive full-word numerator envelope. Do not substitute the rational root for an integer candidate.
5. Gate the two-moment computation: if full k=1 CIS fails, record `not_reached`; do not manufacture downstream moments.

Fixed additional identity checks: `(2)`, `(1,1,2,2,2)`, `(1,1,2,3)` and the primary input. For each, compare REV1's rational prefix-slope sum to its reversed numerator; compare the exact forward/reversed state sums and second moments. These are sanity checks of published analytic identities, not evidence for an all-word theorem.

## Bounds and execution

Exactly four words, lengths at most 7; exactly one primary fixture. At most 100 full/proper block reconstructions, 100 modular inversions, and 200 scalar assertions. All integers below 4096 bits; output below 50 KiB. No parameter scan, random search, network calls, external service, installation or agent dispatch.

Environment: Python 3 standard library (`fractions`, `math`, `json`, `pathlib`, `sys`, `platform`).
Command: `python /mnt/data/ottr10_26/code/check_fixed_fixture.py /mnt/data/ottr10_26/evidence/fixed-fixture.json`.

Checkpoints: input reconstruction; REV1/REV8 identities; prime-local coefficient/window test; global CIS gate. On assertion or resource failure, stop and retain traceback/partial record; do not change the input domain to obtain a desired result.

Evidence to publish: exact source code, deterministic JSON record, terminal counts and outcome in this run receipt. An author run is not independent proof review. No replay of ORCA's broad calibration is requested or performed.
