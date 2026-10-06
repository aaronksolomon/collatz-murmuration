# LYNX2/02 preregistered bounded computation

Owner: [LYNX2/02](../2026-09-26-cr05-LYNX2-02-work.md). Date: 2026-09-26, America/Los_Angeles. Status: recorded before research execution.

## Question, domain and predicate

At the SAME row (n,u)=(65,41), extend the all-rise return graph from height one to H<=2, covering terminal gaps g=1,2,3 and every original rise placement/count. H=1 is a regression control, not a new row census. A graph node contains one original rise position, its base height, and its actual integer state. Edges include all monotone multilevel corridors with the SAME endpoint states and original first/last support filters. Adjacent rising edges are allowed when mechanically and vertically legal. Use the LC1 monotone extrema, with coincident first/last positions handled explicitly. Terminal response is pinned by the same root; no replacement root is introduced.

Root domain: ceil(m_mech/2^H)<=x<=floor(m_mech), with original head/terminal congruences, unit terminal anchor, and applicable necessary G25 height ceiling. Derive the first rise by LA1. Predecessor sets may be punctured; never assume an integer hidden predecessor from an interior mixture. State bounds come from the positive mechanical Green response. Omitted histogram, distinctness/injections and remaining per-profile global gates enlarge only this OUTER test. A negative whole-class statement requires complete coverage of every root and state in the declared domain. A closed local path is NOT a full R1 witness.

If a closed path is found, retain its complete original tuple. Search at most 20 paths for a SINGLE histogram/common-source certificate, using exact complete profiles and all inherited clauses. Enumerate local nonincreasing profiles before combining histogram resources; do not impose only an expected histogram. LP discovery may use preinstalled SciPy; any accepted candidate needs exact rational weights and exact all-gate verification. Stop at the first verified full witness. A negative candidate result identifies the first failed gate and makes no all-record assertion unless all relevant paths were covered.

## Limits and commands

Python standard library; preinstalled NumPy/SciPy only for optional candidate discovery. No installs, paid calls, external jobs or new row/height range.

- At most 1000 root/terminal pairs, 250000 reachable states and 3000000 candidate transitions for the fixed graph domain.
- Cache local scalar transitions independent of the global root where valid; preserve root-pinned closure separately.
- At most 20 candidate full tuples, 200000 complete legal-profile instances and 2000 LP calls for positive-path analysis.
- Stop an execution block at 40 seconds and retain completed-root checkpoints. Resume only the same declared domain without automatically increasing limits.

Command: `python code/multilevel_return.py --output data/multilevel-return.json`.

## Verification plan

Before using an exact finite conclusion, independently implement sequential Fraction corridor propagation with direct enumeration of nonincreasing height sequences on the reachable edges or a bounded exhaustive local panel. Panel domain: H<=2, all nonincreasing endpoints/first pins and every subset of last heights, lengths at most 8, mechanical binary blocks of length at most 6. At most 200000 local comparisons. Check adjacent-rise and terminal coincidences separately. A standalone graph replay may reuse the same declared fixed root/height domain, not the first executable's implementation.

Commands: `python code/verify_multilevel_return.py --output data/multilevel-verification.json` and, when needed, a separately named exact common-source checker. Actual executed commands, environmental versions, time/counters, errors and hashes will be appended. Same-author different implementations are not independent semantic review.

## Intended evidence

Deliver the literal executed source, compact rootwise reachable-node/return certificate, exact counts, representative local extremizers, any positive whole-profile distribution and the complete gate ledger. Preserve any failed initial version as historical evidence rather than silently relabel its result. No planned artifact is yet claimed delivered. Prior LA1–LA4 files stay unchanged.

## Outcomes

Not executed at this publication.

### Completed outcome — 2026-09-26

The [completed run/publication receipt](results/completed-run-receipt.md), committed at `6fd2ac425986346286ae19241dce60991757f842`, supplies the literal chronology, exact counters, commands, source/output hashes, archive-only boundaries and publication correction. It is part of this append-only run record.

On the unchanged (65,41), H<=2 domain: 162 root/terminal pairs, 54 first-rise entries, 281 reached states, 1437 candidate transitions, 330 edges and eight local returns. Complete-profile lifting examined1068 profile combinations from those eight paths and found two candidate paths. Detailed standalone verification was performed on the principal rises{1,3,11}, root383, histogram(2,25,14) witness. Its three-atom certificate passes118 checks; the five-atom interior source-family member passes156. Neither count is an independent semantic review.

The eight-path discovery loop completed before the first candidate's detailed verification, rather than stopping the discovery loop at its first provisional candidate. This changed no fixed numerical domain or limit. No new row, H bound, external job, dependency or LP call was used. Negative-graph completeness/local-panel verification was not executed because the positive theorem has a direct standalone certificate and does not require trusting search completeness.

Executed commands, from the matching files directory, were the registered multilevel command, then `python code/common_source_lift.py --input data/multilevel-return.json --output data/common-source-lift.json`, then `python code/verify_periodic_witness.py --candidate data/candidate.json --output data/witness-verification.json`, and the same verifier with `data/interior-candidate.json`. Both exact inputs were losslessly compacted and replayed before publishing final digests. The receipt preserves original and replay timestamps.

**Delivered principal evidence:** [CW1–CW3 proof](results/periodic-r1-witness.md), [primary input](data/candidate.json), [standalone checker](code/verify_periodic_witness.py), [complete primary output](data/witness-verification.json), [fiber identities](data/fiber-certificate.json), and [corrected interior input](data/interior-candidate.json). The discovery code/outputs and full interior output remain explicitly in the downloadable local research archive. No absent repository artifact is a theorem premise.

One separately published interior JSON initially mistranscribed two profiles; its rejected blob and exact-byte replacement are identified in the receipt. Actual executed inputs, the primary three-atom certificate and mathematical claims were unchanged. Concurrency-rejected commits/row writes were not force-published. The new mathematical payload remains author-proved pending independent semantic audit.