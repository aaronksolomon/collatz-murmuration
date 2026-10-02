# HERON10/06 — independent replay of the delivered E1 evidence

Preregistered 2026-10-02 13:39 -0700 (America/Los_Angeles), before mathematical execution.
Owner: [HERON10/06](../2026-10-02-cr10-HERON10-06-rev.md#resume).
Authority: explicit maintainer resume under the CR10 r2 connected-agent portable tier.
Status: not run. This is fixed-evidence verification, not a search or central run.

## Exact domain and discriminator

Input is only OTTR10's already delivered `../2026-10-02-cr10-OTTR10-01-files/evidence/e1-r0-validation.json`, Git blob `6434fd3a70bafe119cc98f3dd8770d0abd7befe0`, SHA-256 `3e955e3c527eb19a5f1a2cc87e82a83fcae453faaf489dc34693d39500997d40`, 18,151 bytes. The 26 records and their exact fixtures are fixed; no new parent, target or row is generated. Validate the file hash before interpreting it. Transport/local transcription is checked against this hash, not accepted on appearance.

Check all 15 retained arithmetic traces (335 transitions), all attained-child profiles, direct Frobenius cell sums, parent digests, exact numerator identities and verdicts. Cross-check the parity word through the alternative dyadic starting residue N0/D modulo 2^n and ordinary integer Collatz steps, rather than importing OTTR's decoder. Direct prefix affine identities check each recorded numerator. Reconstruct the four invalid-input/certificate controls and the two capacity misses from their fixed source definitions; the wrong-child check may replay the known 27-bit target once. Reconcile the source's 362 parity steps as 335 retained-trace steps plus that 27-step invalid-child check. The author's 2,363 metered steps are instrumentation-specific and will not be relabeled as this independent checker's work count.

Check the single C13 selected-cube arithmetic record, the three supplied-carrier low-pin arithmetic records and the fixed deduplicated R64 charge. These remain inherited controls; no subset enumeration, theorem-geometry application or new exclusion is claimed. Confirm the 26 unique record names, statuses, source pins and omitted-premise labels.

## Code, command and ceilings

Code: `code/replay_e1.py`; output: `evidence/replay-e1.json`. From this files directory, in a repository checkout:

```text
python3 code/replay_e1.py --input ../2026-10-02-cr10-OTTR10-01-files/evidence/e1-r0-validation.json --output evidence/replay-e1.json
```

One Python standard-library CPU process on the available Linux host; no installations, network during execution, paid calls, parallel workers or external jobs. Maximum 26 evidence records, n<=27, u<=17, <=80 selected cells/profile, <=144 ambient coordinate pairs/profile; at most 10,000 metered primitive loop visits; no search nodes or random inputs. Host timeout 15 seconds; internal wall ceiling 10 seconds; 256 MiB address-space cap when supported. No unbounded arithmetic inputs: read exactly the pinned file, reject hash mismatch before evaluation.

Write an atomic progress output after every four records and at completion. On a mismatch or interruption preserve completed-record names, current record, counters and the exact error. A syntax/transport correction may be made before execution; an arithmetic failure pauses the affected conclusion and is recorded rather than hidden by broadening the domain. One complete verification execution is planned; no repeated calibration by default.

## Routing

Success supports independent acceptance of the delivered fixed evidence only, not a full G2/G3 solver or actual A witness. A mismatch identifies the exact disputed record/claim; retain the input and diagnostic. A cap gives unknown, never absence. New R1 semantics are reviewed analytically in 06, not certified by this R0 replay.

## Outcome receipt

Pending.
