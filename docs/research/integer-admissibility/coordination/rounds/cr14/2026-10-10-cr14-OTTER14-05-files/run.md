# OTTER14 / CR14 / 05 files — fixed-catalog union probe

## Prerecord, before execution — 2026-10-10 America/Los_Angeles

Owner OTTER14, immutable token 8b93ed20-23c5-4ba5-a5e9-9bc0a83985d3.
Parent [OTTER14/05](../2026-10-10-cr14-OTTER14-05-work.md).

**Authorization:** bounded theory-support computation in this explicitly invoked CR14 lineage under local/shared AGENTS. No installations, external job or enlarged search.
**Operation:** exact rerun of the archived PUMA u=5 slice, followed by a new bounded combination of those fixed inventories with one fixed BISON C1.

**Inputs:** puma_two_cut_exchange.py is a verbatim snapshot of PUMA14/01-files/two_cut_exchange.py, Git blob 62b4975cf07752b96412758879f896dc13cae48c. Its u=5 expected counts are rows=2, legal rooted words=21, two-cut configurations=210, exchange pairs=564, correct-outgoing configurations=13. The wrapper hard-restricts run(5,5). C1 is the exact canonical 17-state vector and exponent word independently checked in OTTER14/01-files/c1_exact_audit.json. No RNG or external data.

**Phases and complete bounds:**
1. Collect every returned correct-outgoing u=5 configuration, independently check its product/valuation/distinctness, and deduplicate inventory sets while preserving all embeddings.
2. Enumerate all subsets of at most 13 inventories, always with exactly one C1: at most 8192 masks. Check pairwise disjointness before exact successor first-moment sum. Preserve disjoint subset IDs and defects; preserve every zero-moment subset.
3. Only for zero-moment subsets, check deterministic full-packet concatenations. Put C1 first (cyclic rotation of packet order removes no possibility); enumerate permutations of the other inventory IDs, then their lexicographically sorted unique (X,e) cyclic embeddings. Enumerate C1's 17 rotations as well. Canonically rotate every resulting whole word by the first maximum centered-walk score. Stop after first full utility witness or **10000 global phase-cap candidates**, whichever comes first. Global total u <=82. If enumeration truncates, mark partial. No reordering within a packet except a preserved source embedding and a cyclic rotation.

**Success predicate:** one vector, all ordinary positive odd three-free distinct states and exact valuations, exact product, zero successor first-moment defect, at least u−3p true indexed edges for p packets, nonclosure, and every strict canonical physical phase cap. Report tighter x0<M, minimum root, exact D and endpoint defect, gcd/gap-gcd, and actual edge count. The hard basin and COMP detuning remain separate, and no cycle or generic exclusion is inferred.
**Controls/falsifiers:** rerun counts must match the archived PUMA slice; the C1 control must have Δ1=120 and pass every cap. Any mismatch is an error, not a search result. UCAP's analytic proof prunes all zero-C1 subsets.
**Routing:** no zero-moment disjoint subset rules out this whole catalog mechanism regardless of embeddings; cap failures only rule out checked embeddings unless completed; favorable requires preserved exact witness and independent review. Never enlarge after adverse/null.
**Command:** python -u union_probe.py
**Execution wrapper:** existing platform exec session, stdout progress streamed and append-only events.jsonl flushed by the script; shell ulimit -v 262144 and timeout 30s. At most 30 seconds, 256 MiB, existing Python 3 standard library only. No background continuation after the bounded process exits.
**Checkpoints:** checkpoint.json written at phase starts and at each 500 cap candidates; events.jsonl flushed at each phase boundary/500 cap candidates and final outcome. Partial/error status survives interruption; exact seed_catalog.json written before subset search. Maximum phase-two mask loop is 8192 and is expected below one second.
**Artifacts:** archived source, union_probe.py, seed_catalog.json, events.jsonl, checkpoint.json and final result.json; the wrapper emits Python version and terminal counters. Preserve partial evidence if timeout/error. Append actual outcome here after execution.

No execution preceded this prerecord.


## Outcome — completed, no capped whole-packet union

Prerecord commit: 150e0742c2553cd4cb7452a2ded6cbb2ce72113e, verified before launch.
Command completed with exit code 0 under the stated timeout and memory ceilings.
Interpreter: Python 3.12.14. No resource change, dependency installation or external call.

The reconstruction returned the expected 21 words, 210 cuts, 564 exchange pairs and 13 correct-outgoing configurations. All 13 had different state inventories. All 8192 inventory masks were scanned; 41 were pairwise disjoint together with C1. Exactly one had zero successor first moment: inventory IDs [1,8], with defects -48 and -72. The 850 complete packet embeddings all failed caps, before the 10000-case ceiling. Terminal status: complete_no_capped_union.

Artifacts: [seed_catalog.json](seed_catalog.json), [result.json](result.json), [events.jsonl](events.jsonl), [checkpoint.json](checkpoint.json), [union_probe.py](union_probe.py), and the unchanged [archived PUMA source](puma_two_cut_exchange.py). The main work note states the exact failure and later manual representation change. No additional code was executed from this run series.
