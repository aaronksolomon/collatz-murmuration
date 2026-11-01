# AGATE2/03 — Executed evidence receipt and reproduction

Date: 2026-10-31, America/Los_Angeles. Owner: AGATE2.
Status: **author-executed evidence; independent review pending**.
This receipt records outcomes of [run.md](run.md) and
[head-budget-run.md](head-budget-run.md), without changing either preregistered
domain. Neither E64 completeness nor a target cycle is newly certified here.

## 1. Execution and correction record

The first domain was exactly the existing70 E64 roots,64 native steps each,
old determinant depths0..4 and their at-most-three-member source windows.
The initial command `python -u verify_connected_windows.py` aborted with
MemoryError during JSON serialization, AFTER the4480 native transitions.
The ordinary interpreter startup had virtual address size415844 KiB, exceeding
the registered256 MiB cap before the scientific work; isolated standard-library
startup had23644 KiB. The one permitted correction was recorded before rerun:
`python -I -S -u verify_connected_windows.py`, with UNCHANGED code, inputs,
20-second CPU/wall and256 MiB ceilings. It completed successfully in
0.023563887000022987 seconds, peak resident13440 KiB.

There were **8960 native transitions across the aborted and successful attempts**,
4480 in each. The failure was an environment/serialization failure, not a
mathematical failed predicate. No further trajectory run followed.

The saved-head discriminator then ran once as
`python -I -S -u verify_head_budget.py`, completing in
0.006533141999966574 seconds with **zero new native transitions**. It read the
same saved histories and checked the exact full-count lower numerator envelope.
Both checkers use Python standard-library integer arithmetic only. No installation,
expanded root set, longer horizon, external model or Lean/Lake execution occurred.

The preserved flushed log, including the failed attempt, is:

```jsonl
{"domain": "70 fixed E64 roots, exactly 64 native steps, bands 0..4", "elapsed_seconds": 1.9619999989117787e-05, "status": "START"}
{"elapsed_seconds": 0.00424079399999755, "exception": "MemoryError", "message": "", "status": "ABORTED"}
{"domain": "70 fixed E64 roots, exactly 64 native steps, bands 0..4", "elapsed_seconds": 1.4732000011008495e-05, "status": "START"}
{"elapsed_seconds": 0.0035598480000089694, "phase": "fixed native histories", "roots": 70, "status": "PASS", "transitions": 4480}
{"conflicted_windows": 0, "connected": 2, "depth": 0, "elapsed_seconds": 0.01461029300003247, "old": 2, "phase": "band", "status": "PASS"}
{"conflicted_windows": 0, "connected": 2, "depth": 1, "elapsed_seconds": 0.015907646000016484, "old": 2, "phase": "band", "status": "PASS"}
{"conflicted_windows": 0, "connected": 2, "depth": 2, "elapsed_seconds": 0.017110227000046052, "old": 2, "phase": "band", "status": "PASS"}
{"conflicted_windows": 0, "connected": 3, "depth": 3, "elapsed_seconds": 0.018253438000044753, "old": 3, "phase": "band", "status": "PASS"}
{"conflicted_windows": 0, "connected": 3, "depth": 4, "elapsed_seconds": 0.019318371000053958, "old": 3, "phase": "band", "status": "PASS"}
{"capacities": [2, 2, 2, 3, 3], "elapsed_seconds": 0.02410320900003171, "seconds": 0.023563887000022987, "status": "COMPLETE"}
```

## 2. Complete scientific outcomes

The allowed source/strip times have minimum circular separation84. The fixed
65-state histories have89 intersecting unordered root pairs globally, but ZERO
intersecting pairs within any of the tested narrow windows. The numbers of
nonsingleton windows are5,7,13,15,18 at depths0,1,2,3,4. Consequently the
source-containing connected capacities equal the old static capacities:

| Depth | Old total | Connected total | Proper visits at most |
|---:|---:|---:|---:|
| 0 | 2 | 2 | 1 |
| 1 | 2 | 2 | 1 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 3 | 2 |
| 4 | 3 | 3 | 2 |

The depth-four maximum is still attained in this finite RELAXATION by
{31847,31903,32027}, {45055,45127,45307} and {50815,50971,51071}.
They are not asserted to be phases of a common cycle. This is a null result,
not an improved47/49 restriction or a universal connected-method impossibility.

For the fixed-head return budget, exactly **703,1055,1583** have negative
required-minus-lower-numerator margin; all other67 have strict positive margin.
The weaker prefix-only pressure test rejects exactly the same three roots.
[head-summary.csv](head-summary.csv) preserves ALL70 roots, odd counts,
endpoints, exact head numerators in hexadecimal, lower-root ceilings and signs.
For each record its full signed margin is unambiguously reconstructed as

```math
(2^{10456}-3^{6597})m
-3^{6597-a}\rho(U)
-2^{64}(3^{6597-a}-2^{6597-a}).
```

No numeric precision or rounding decides a sign. The
[three-root certificate](three-root-certificate.json) supplies all three
chronological64-bit native words and modest exact positive witnesses
604rho(U)-m3^a. With the imported eta<1/604 scalar these prove the candidate
minimum improvement m>=2111, conditional on the adopted E64 cover and the
licensed low-minimum transfer. Other67 passing heads are not cycle survivors.

## 3. Exact file identities and availability

| File | Bytes | SHA-256 |
|---|---:|---|
| e64-input.json | 1211 | f2e3dad38adb7c7225bd5fa495b6b93587647eb5bf6d8bad13d75d34e1ba10a2 |
| verify_connected_windows.py | 5826 | 7a619643a9d22eef5fac81599d86108de8036aae6cdc95cb53dc81c549c844dc |
| verify_connected_windows.initial.py | 5826 | 7a619643a9d22eef5fac81599d86108de8036aae6cdc95cb53dc81c549c844dc |
| progress.initial.jsonl | 237 | d0c89bf6cd9caa7bff572a788e68c330ede6434419a3d3730d297d516d834d4b |
| execution-note.md | 866 | a8066c82dc0f3f65819b9b75f403d6158ea6b5f044f18f17983eab8bce89bbf1 |
| progress.jsonl | 1325 | 5af67e940e42a7e58b59279034f2201aa8ff1ea8586bde0279356baa83388388 |
| native-histories.json | 55817 | 8efc54d29581e773fb9b2093f4e7dc99b62ef712bd6a3e17149cc235af5cc9af |
| connected-receipt.json | 23331 | bd6697dcd48039d591065ce4fbd0eb43c5d9248a47ee70ed1a88b86ce4f5758c |
| verify_head_budget.py | 2848 | 591ad0e2b5da5c657c3e2c0e1990e55169ccb4ab6d8b08d6210b85c01eb20486 |
| head-budget-receipt.json | 203046 | e1f78914aec1bd949b4222769ad36e3e077d083efac729ea789c2b96c2780b39 |
| head-summary.csv | 3531 | 4230856ae9959ee5f9af5d3b2d840dc3e95364e80a007d1823907087df213d61 |

The exact input's Git blob is1ad48fd8f215bde3d521776d5ebf199e9cf26394;
the imported canonical receipt's blob is9472ec3c754365fe9c0eee1031b03d1dbf0d1868.
This source-copy identity is checked before execution.

**Repository versus attached raw evidence:** this repository directory holds
both executed checkers, exact input, all70 compact head records, the complete
three-root certificate, preregistrations, analytic continuation and this receipt.
The expanded native histories, full per-window JSON,203046-byte signed-margin
JSON, original failed-launch files and raw progress log are preserved in the
conversation evidence archive **AGATE2-03-complete-evidence.zip**, not silently
claimed as separate GitHub files. Their scientific contents can be regenerated
by the two published checkers; the archive preserves the original outputs and
timing metadata. Complete file hashes above permit comparison with the archive.

## 4. Reproduction without changing the research domain

In a fresh working copy of this artifact directory, run:

```sh
python -I -S -u verify_connected_windows.py
python -I -S -u verify_head_budget.py
```

The first creates native-histories.json, connected-receipt.json and progress.jsonl;
the second reads those files and creates head-budget-receipt.json. The output
histories and mathematical values are deterministic. Elapsed time, interpreter
version, platform and resource fields vary, so whole output-receipt hashes from
a different run need not match the historical receipt hashes. Code/input hashes
and all mathematical fields should agree. The three-root certificate can also
be checked directly without replaying the full70-head test.

These commands describe reproduction; they do not report an additional run.
All executions described above are author executions. No independent numerical
replay, new ambient E64 proof, formal check or canonical integration is claimed.
