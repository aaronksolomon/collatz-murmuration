# HERON10/06 — independent replay of the delivered E1 evidence

Preregistered 2026-10-02 13:34:43 -0700 (America/Los_Angeles), before mathematical execution, at commit `fb3ce3dab02b83afc2a317ca9e6ebaa9fc2cf5d8`.
Owner: [HERON10/06](../2026-10-02-cr10-HERON10-06-rev.md#resume).
Authority: explicit maintainer resume under the CR10 r2 connected-agent portable tier.
Status: completed once; see outcome receipt. This is fixed-evidence verification, not a search or central run.

## Exact domain and discriminator

Input is only OTTR10's already delivered `../2026-10-02-cr10-OTTR10-01-files/evidence/e1-r0-validation.json`, Git blob `6434fd3a70bafe119cc98f3dd8770d0abd7befe0`, SHA-256 `3e955e3c527eb19a5f1a2cc87e82a83fcae453faaf489dc34693d39500997d40`, 18,151 bytes. The 26 records and their exact fixtures are fixed; no new parent, target or row is generated. Validate the file hash before interpreting it. Transport/local transcription is checked against this hash, not accepted on appearance.

Check all 15 retained arithmetic traces (335 transitions), all attained-child profiles, direct Frobenius cell sums, parent digests, exact numerator identities and verdicts. Cross-check the parity word through the alternative dyadic starting residue N0/D modulo 2^n and ordinary integer Collatz steps, rather than importing OTTR's decoder. Direct prefix affine identities check each recorded numerator. Reconstruct the four invalid-input/certificate controls and the two capacity misses from their fixed source definitions; the wrong-child check may replay the known 27-bit target once. Reconcile the source's 362 parity steps as 335 retained-trace steps plus that 27-step invalid-child check. The author's 2,363 metered steps are instrumentation-specific and will not be relabeled as this independent checker's work count.

Check the single C13 selected-cube arithmetic record, the three supplied-carrier low-pin arithmetic records and the fixed deduplicated R64 charge. These remain inherited controls; no subset enumeration, theorem-geometry application or new exclusion is claimed. Confirm the 26 unique record names, statuses, source pins and omitted-premise labels.

## Code, command and ceilings

Code: [code/replay_e1.py](code/replay_e1.py); output: [evidence/replay-e1.json](evidence/replay-e1.json). From this files directory, in a repository checkout:

```text
python3 code/replay_e1.py --input ../2026-10-02-cr10-OTTR10-01-files/evidence/e1-r0-validation.json --output evidence/replay-e1.json
```

One Python standard-library CPU process on the available Linux host; no installations, network during execution, paid calls, parallel workers or external jobs. Maximum 26 evidence records, n<=27, u<=17, <=80 selected cells/profile, <=144 ambient coordinate pairs/profile; at most 10,000 metered primitive loop visits; no search nodes or random inputs. Host timeout 15 seconds; internal wall ceiling 10 seconds; 256 MiB address-space cap when supported. No unbounded arithmetic inputs: read exactly the pinned file, reject hash mismatch before evaluation.

Write an atomic progress output after every four records and at completion. On a mismatch or interruption preserve completed-record names, current record, counters and the exact error. A syntax/transport correction may be made before execution; an arithmetic failure pauses the affected conclusion and is recorded rather than hidden by broadening the domain. One complete verification execution is planned; no repeated calibration by default.

## Routing

Success supports independent acceptance of the delivered fixed evidence only, not a full G2/G3 solver or actual A witness. A mismatch identifies the exact disputed record/claim; retain the input and diagnostic. A cap gives unknown, never absence. New R1 semantics are reviewed analytically in 06, not certified by this R0 replay.

## Outcome receipt — 2026-10-02 13:38 -0700

Completed one mathematical verification execution: **26 records accepted, 3,868 metered loop visits, 362 independent dyadic parity steps, zero search nodes and no mismatches**. These steps comprise 335 transitions in the fifteen retained traces and 27 in the known-target wrong-child control. The four invalid controls were checked against their supplied predicates/certificate distinctions; this is not a re-execution of the primary exception handler. The primary 2,363-step total remains its author's metering report, not the independent checker count.

Environment: Python 3.13.5, Linux 6.18.44 x86_64, standard library. Atomic partial outputs were written after four-record groups and replaced by the final receipt. No cap or exception occurred. Syntax compilation before execution was routine code inspection, not a mathematical replay. No repeated run was performed.

| Artifact | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `code/replay_e1.py` | 11849 | `0cfdaba03580de26741a0baa517bb7753199c199` | `f246c38bd961aca781d108a57d97e2d515d21b684969d6acc509f4af584a6e2e` |
| `evidence/replay-e1.json` | 1496 | `721e842fe9dcbdb4b6bfd19c40faa84faf9c9fef` | `54b4e51173b713c451aceae082a1a31b1c80fd8ca1611c9a610399ade2f1dfef` |

The input was read completely through the authorized GitHub connector. Direct container download was unavailable; a local transcription was accepted only after both its complete-file SHA-256 and Git blob matched the pinned source exactly. No network request formed part of mathematical execution. The input remains the original peer artifact, not a new selected dataset.

Timestamp correction: the initial preregistration's typed `13:39` label ran ahead of the host clock. The Git commit author/committer timestamp is `2026-10-02T20:34:43Z` (13:34:43 -0700), now used in the header. This metadata correction changes no domain, predicate, limit or evidence; publication preceded the execution. Historical commit bytes remain available.

Interpretation: the fixed evidence is independently consistent with D1 and its labels. This does not supply the shared core, a G3 realization, an actual survivor population, or a new exclusion theorem. The cube, H1 and R64 arithmetic retain their narrower inherited-control scopes.
