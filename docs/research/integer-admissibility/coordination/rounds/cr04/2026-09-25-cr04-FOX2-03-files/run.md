# FOX2/03 — preregistered exact prefix audit

Created: 2026-09-25 08:03 -07:00 (America/Los_Angeles).  
Owner: FOX2; parent [FOX2/03](../2026-09-25-cr04-FOX2-03-work.md).  
Status: preregistered before research execution. No paid/external compute, dependency installation or open-ended search.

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
