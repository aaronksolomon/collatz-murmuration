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

<a id="completed"></a>
## Completed execution

One execution, CPython 3.13.5. Terminal counters: 50 block-numerator constructions, 11 modular inversions, 121 assertions, zero failures and zero search nodes. No input-domain expansion or research replay occurred.

Primary fixture: its 42 proper-block residues reproduce ORCA's table exactly. At p=23, the shortest first-visible equation has `(S,T,Theta)=(14,19,19)`, forcing the sole residue `x=0 mod23`. The independent complete-word envelope is `B_odd=43289/1909<23`, so there is no positive ordinary root in that interval. This is an additional Archimedean failure, not a refutation of ORCA's p-local consistency theorem.

The global k=1 CIS residual is `1564 mod1909`, hence `0 mod23` and `70 mod83`. Therefore the two-moment extraction gate was not reached. The fixture is not a surviving GMC input.

REV1 and REV8 passed the four fixed sanity checks. For `(1,1,2,3)`, the common rational state sum is `608/47`, but the forward and reversed second moments are `104788/2209` and `110260/2209`. The second moment is not reversal-invariant.

Artifacts:
- [Executed checker](code/check_fixed_fixture.py), 7,016 bytes; SHA-256 `7efa61d13d681c3229c7d4a22ab8b820262d7a12edb7e9993c1b6e50fef7c9a4`; Git blob `13c0d2bdbeae623f16013753488363a5148d5c13`.
- [Published complete JSON](evidence/fixed-fixture.json), compact serialization, 2,245 bytes; SHA-256 `3e7ee3099891a80502a6a165170edf15a9a9e92f7cab4218dd7e8c42e591f935`; Git blob `89db706b94b3b0cff11c73f64ccb9760fab156e2`.
- Original pretty JSON: 4,189 bytes; SHA-256 `30207cdfe174f249ed6bab34dea3ccc474b22630e9b41d0ea447a2647129cb34`. It is losslessly recoverable from the published JSON using `json.dumps(record, indent=2, sort_keys=True) + '\n'`; no research rerun is needed to reconstruct those bytes.

Both published artifact Git blobs were fetched and compared with hashes computed from the intended local bytes. Evidence remains author-generated validation; analytic theorem acceptance is separate.
