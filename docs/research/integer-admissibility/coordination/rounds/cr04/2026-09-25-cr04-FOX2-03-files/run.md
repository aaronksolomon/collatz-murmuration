# FOX2/03 — preregistered exact prefix audit

Created: 2026-09-25 08:03 -07:00 (America/Los_Angeles).  
Owner: FOX2; parent [FOX2/03](../2026-09-25-cr04-FOX2-03-work.md).  
Status: completed; original preregistration and its limits preserved below. No paid/external compute, dependency installation or open-ended search.

## Fixed domain and predicates

Write an independent standard-library integer decoder from TIGR2's TC formulas, regenerating all constants from the common mechanical prefix. Do not import or execute TIGR2's code. Exact rational arithmetic only; no floating-point rejection decisions.

1. **A — independent TP4 check.** Reproduce the declared x<=2^30 test, head residues 7,23 modulo24, first period 3*2^20, first rise state r=(3x+1)/2, and the five corridors (1,10),(10,17),(17,25),(25,34),(34,41). Keep simultaneous original successor/predecessor K restrictions and terminal f in {0,1}. Compare mathematical counts with the published 1007616,10848,214,5,0, without requiring them in order to produce the actual result.
2. **B — release the root-head assumption.** Same five corridors, but start directly at ANY positive odd-unit rise state r=3 modulo4 with r<=2^30. Use first period 3*2^19 in r; its first-corridor endpoint translation is 32*3^10. All later predicates remain unchanged. This changes the initial boundary class, not the root ceiling. Record all final survivors if any; no replacement pattern or enlarged ceiling follows failure.
3. **C — release the final lower-height assumption.** Use exactly B's first four stages and complete local last-corridor support. At the last output only, replace f in {0,1} by f<=1. This permits the ORIGINAL final rise-end successor to drop below the motif's base height, and is a sound outer relaxation at arbitrary base height. No missing lower bound is silently assumed. Record B and C separately even if their outcomes agree.
4. **Independent reference checks.** Compare the fast decoder with a separate Fraction implementation that composes the recurrence on every deterministic plateau and forms the same allowed K interval. Fixed sample: input rise states 1..2048 plus the first eight passing first-period pairs and their translates for each mode. Include the final-tail predicate variant. At most 20000 local reference calls; no stochastic search.
5. **Phase/height transport identities.** On the five displayed local corridor coefficient strings, test base heights h=0..6 using explicitly specified plateau point masses and the equal mixture of minimum/maximum plateaus; test entrances r in {7,11,31,101}. Verify the scaled recurrence and local transfer, not integer admission for these arbitrary controls. Locate the exact 42-edge coefficient word (original offsets1..42) in the cyclic mechanical word of the SINGLE row (24727,15601). Report its occurrences, and compute floor(m_mech) by exact integers to check the phase-independent state ceiling 2^(h+1)*m_mech. No search over records or cycles.

The three finite admission tests are outer relaxations. Their presence does not certify R1; absence has the declared soundness meaning. Any bad count or survivor is retained. The transport theorem must separately prove original-anchor provenance and the appropriate tail boundary.

## Execution and limits

Command from this owned files directory: `python code/transported_prefix_audit.py > data/transported-prefix-audit.json`.

One invocation, timeout 45 seconds. Python 3 standard library only (`fractions`, `json`, `hashlib`, `math`, `platform`, `time`, `pathlib`, `sys`). Hard limits: 6000000 fast local decoder calls; 20000 independent Fraction reference calls; 15601 mechanical positions for the single row and the fixed small phase/height panel. The A/B first-period sieves each have 262144 inputs. Stream compact terminal counters/checkpoints; do not retain millions of intermediate roots. No root ceiling above 2^30, substitute coefficient word, second row, retry with altered mathematics, or resource expansion is authorized by this receipt.

Evidence: exact coefficient tables, first-period pass counts and hashes, all five stage counts, every final survivor, discrepancy lists, phase/height counters, row metadata, environment, source SHA-256 and terminal time. Publish code and JSON output. A code failure can be diagnosed and disclosed, but is not permission to change the registered mathematical search domain.

## Outcomes

Pending execution. TP4's finite certificate remains independently unverified by FOX2 at this publication; B/C are prospective discriminators, not claimed rejections.

## Completed execution and evidence receipt

The preceding Outcomes paragraph records the preregistration state. One registered invocation has now completed under Python3.13.5, with no failed execution or expanded domain. Elapsed wall time recorded by the script: 3.1572939409999776 seconds. Timing is descriptive, not mathematical evidence.

* A independently reproduced TP4's counts: 1007616,10848,214,5,0.
* B's unrestricted first-rise entrance gave counts: 2015234,21638,418,8,0.
* C's relaxed final lower-height boundary also gave zero final survivors. All eight penultimate B/C traces are preserved.
* Each first-period sieve checked262144 inputs and retained2952 pairs. Periods are3145728 for A and1572864 for B/C; output translations5668704 and1889568 respectively.
* Fast local calls:3592613, below6000000. Fraction-reference calls:12336, including48 prescribed affine-period checks, below20000. Discrepancies:0.
* Phase/height transport panel:420 checks, zero discrepancies. The single-row scan found563 occurrences of the exact42-edge coefficient word; it did not claim that any particular record has the corresponding rise/height motif at each occurrence.
* Exact row floor(m_mech)=206178386; floor(2m_mech)=412356773; floor(4m_mech)=824713547. The uniform low-base ceilings pass for h=0,1 but not for h>=2 in this panel.

**Files and byte verification.** [Executed code](code/transported_prefix_audit.py), [complete compacted output](data/transported-prefix-audit.json), [analytic proof and transfer](results/transported-prefix.md).

Code SHA-256 `fe0125cedd651549c6e5e1127f3775852dd59f3e17266c2512f0c9e50d92b344`; Git blob `4f4ff4a97febaadf7e577f7e56a56ec743dbe5c9`. Output SHA-256 `159e546601484e0954e502ba69ffade6afa7d33aee3104a4f7ce669e3b3b166f`; Git blob `0c6570d987164b65bf84d839f7782d79fe81a2ea`. Both GitHub blobs were fetched after publication and match the actual executed code and losslessly compacted output. Replay writes indented JSON and changes elapsed_seconds; compare mathematical fields and first-period hashes.

First-period hashes: A `9705bddc934b40ef1cad1798a4c5f2519152c340fa7b3177a64626fd7193ed86`; B/C `d9200e60beaeaca2ee182f1cf35aa2279f37128f4bb2e84dd820b8560954d6ac`. The ordering and hash format are defined by the delivered independent code; no assertion that another implementation orders its passing pairs identically is needed.

Pre-execution publication `894bc7984a66eeb8557aebd9e6db856faa9da65b`; executed code publication `99cd9cf47d15ae409388082d627e2458f735486d`; complete output publication `1d026934938115a1b6b104268a4de4eceea8442b`. No code was copied from TIGR2 or run through its imported modules.

The new F1/F2 theorem has an author finite certificate and still needs independent semantic review. The A mode supplies independent verification of TIGR2-TP4, not independent review of FOX2's new transport. F5's explicitly constructed record and its global-screen bounds are analytic; the executed scan supplied only the row and mechanical occurrence facts used there. No full R1 survivor, general record census, or universal cycle exclusion is claimed.
