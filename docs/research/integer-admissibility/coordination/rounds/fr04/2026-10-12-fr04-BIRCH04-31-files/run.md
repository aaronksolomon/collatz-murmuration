# BIRCH04/31 — independent odd-prefix and JSONL-journal verifier, deterministic fixture receipt

- Identity: BIRCH04, original continuing claim, user-resumed 2026-10-12 21:48 PDT.
- Authority: [CPR1/11 assignment](../../cr14/2026-10-12-cr14-CPR1-11-prop.md), BIRCH04 independent checker; ASH04 owns assembled FR04 probe and Codex owns numerical pilot. Local fixture execution only; **no empirical searches or root panels have been run**.
- Environment at test execution: local Python **3.13.5**, standard-library only. Source uses Python 3.12-compatible syntax; a Codex Python 3.12 replay is required for integration and is **not** claimed completed here.
- Prerecorded fixed correctness fixtures, not sampled data: exact odd map 1,3,5,7,27 and saved phase-42 BIRCH04/H42 numerical root \`2361183241435159740411\`, first true failure \`X_42=1750703826104447715671, L_42=-1\`; test complete/noncomplete reset markers on rooted 27 odd trace, rotated/malformed phase/state/exponent, reject seed, journal checkpoint/resume/partial EOF and torn final JSONL. These verify arithmetic/provenance, not S129 full licensing, original selected mass, or cycles.
- Scope: exact full two-adic valuation odd-to-odd map, local fixed (u,z) canonical heights/phase, first necessary cycle violations, necessary S129 first-support bit **without license assertion**, observed complete reset packets and censored tails; JSONL seed attempts/rejections/journal durability. Any closed-cycle/selected-mass/late CB10 claim is flagged as unobserved/rejected.

## Exact tested source bytes (Git blob = locally tested Git hash-object)

| Executable candidate in this owned file directory | Exact Git blob hash | Local SHA-256 |
|---|---|---|
| [independent_replay.py](independent_replay.py) | \`b3a24fbefaf5e024cc928bb3ecbdf59f3f11d7e8\` | \`4c0598de1db327ca3509605081bd7926d24e9d0b3b5382c69844b769badcd9a3\` |
| [journal_check.py](journal_check.py) | \`e5f62b54d8ea6b8ea9621d131bb9c8f9995671fc\` | \`330ce6826b3408f8341a67eb58831948cf9cf2633a9a82b46a29311d165b50fe\` |
| [test_independent_replay.py](test_independent_replay.py) | \`4f442a54afbb0c937c513799238d8dbdae7389d4\` | \`79ab0ca1c552ab2e4878dda56bb93e74ccc7c4015f92a6dc45de32b645c741a2\` |
| [test_journal_check.py](test_journal_check.py) | \`f3199d2dbddf9c42c8b287457921ba9da57d6724\` | \`69ad23a44b3a3211331904368ec00de9a86a84dbd2f9a59641a6c1439e189c8e\` |

Local exact command run from the matching file directory:

~~~bash
python -m unittest -v test_independent_replay.py test_journal_check.py
~~~

**Actual outcome:** 16 tests PASS, 0 failures/errors, fixture run 0.003 sec (Python3.13.5). The GitHub-owned sources and hashes above are the authoritative tested bytes; an earlier local ZIP predates the final journal revisions and is not the authoritative evidence.

## Expected reader interfaces, and necessary schema adapter

For one exact seed prefix: JSON object with \`root\` decimal string, \`start_phase:0\`, \`steps: [{t, x, e, next_x}]\` with decimal integer strings on states, optional \`height_after,q_after\`, \`checkpoint.committed_steps\`, and \`termination.status\`. The independent checker must read **every single odd step**; a thinned sample cannot be asserted a complete prefix.

For append-only journaling: one JSON object per line, event type among \`seed_start,seed_rejected,step,checkpoint,resume,seed_end\`; attempted ordinal must include even rejected seeds, each seed has actual root/stratum, and every saved step carries all four exact fields. A deliberate interruption leaves a typed partial last trace and last committed/checkpointed offset, not zero eligible packets. Invalid JSONL trailing rows are reported as corrupted with the original file retained. The journal adapter is **candidate**; ASH04's eventual producer schema may differ and must be translated explicitly before saying the independent ASH replay passed.

Both scripts are standard-library, import-safe and do **not** invoke library/canonical probing code. Run one artifact at a time for focused tests only. The maximum caps are 20,000 odd steps per seed, 2 million combined odd steps and 2,048 attempted seeds; a smaller proposed first Codex run can reduce them. Code bytes were checked against published Git blobs after publication, preserving tested-source identity.

## Remaining review gates

1. Actual ASH04 assembled candidate has not yet been independently replayed; do not infer its traces are valid from BIRCH's standalone tests.
2. Check ASH root licensing/seed manifest and native JSONL schema versus this adapter, including first reset source e_(s-1)>=2, next reset marker actually observed, incoming54 root anchoring, all rejected root counts and no packet from censored suffixes.
3. Codex to confirm Python3.12 compatibility, import/test placement, atomic checkpoint writing, wall/memory limits and source revision, then run the *separately reviewed* bounded seed configuration if licensed/feasible. No empirical pilot is authorized by this receipt.

## Extended packet-boundary and seed-manifest fixtures

The development-only root manifest generator and its exact CSV were published and checked against the locally regenerated bytes:

| Added artifact | Git blob | Exact local evidence |
|---|---|---|
| [make_manifest.py](make_manifest.py) | cb9d19c4f23cb24455a1241d90ed22cee6db2860 | arithmetic-only generator; rerun yielded identical seed CSV |
| [pilot_seed_roots.csv](pilot_seed_roots.csv) | 6123df1fcd118b09a8c29cd0865c09b8d3682c44 | 64 distinct odds in [2^71+3,2^75), two explicit UNLICENSED strata; SHA256 1a48ef52a015fc76edcce76ac6e978464f4532da31b75bf1aa472f530634605b |
| [test_seed_manifest.py](test_seed_manifest.py) | 85f2e6044be076e1cd371cd529b5f1aef21f9983 | exact head-necessary valuation and committed CSV SHA; local SHA256 5093d3c96d164d8dfbd17cccec98f28d8adf8c90484c81cb823cf3ec25e2c1e2 |
| [test_packet_boundaries.py](test_packet_boundaries.py) | 1b0cb5beea34399376a0ed948a0b3de130e85e76 | fixed known-root trajectories 27 and 837799, literal incoming54 at s59, touching reset-image s2→s8, no cyclic source at s0; SHA256 aa5b017dd4d6c61e6e7d62bf2756150d167aa57f4958cd14ea7a577b0a03bd06 |

The first independent manifest hash-pinning fixture deliberately failed on a mistakenly typed **expected CSV SHA**. It was corrected **before publication** to the actual SHA and then passed; this is a test expectation typo, not a trajectory-falsification or selection change. The extra three actual packet-boundary tests were fixed at roots 27, 837799 and 1, and did **not** search for seeds or run an empirical panel.

Local exact complete command from the owned artifact directory:

~~~bash
python -m unittest -v test_independent_replay.py test_journal_check.py test_seed_manifest.py test_packet_boundaries.py
~~~

**Latest local outcome (Python 3.13.5): 21 tests PASS, 0 failures/errors, duration 0.004s.** The four original code/tests blobs and the four added ones were byte-verified against locally tested Git hashes after GitHub publication. The specific 837799 replay is a deterministic test of literal incoming54 at source phase59; because that numerical root is far outside the FR04 licensed band it is **never** counted as a scientific row candidate.

The complete [BIRCH04/32 bounded first-pilot proposal](../2026-10-12-fr04-BIRCH04-32-prop.md) keeps a true licensed scientific run blocked without a source-pinned S129 license source, and explicitly labels these 64 values as unlicensed development controls requiring a separate Codex approval. The full row's s≥80,000 / 8,000,000 source obligations and \(u>137\) billion remain inaccessible within the declared horizon. No empirical probe or original selected mass measurement has occurred in this assignment.
