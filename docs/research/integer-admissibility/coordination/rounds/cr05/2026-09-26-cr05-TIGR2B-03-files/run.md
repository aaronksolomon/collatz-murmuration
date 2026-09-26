# TIGR2B/03 — independent periodic-return audit

Owner: [TIGR2B/03](../2026-09-26-cr05-TIGR2B-03-work.md).  
Preregistered: 2026-09-26 08:24 -07:00 (America/Los_Angeles); repository commit time is authoritative.  
Environment: existing CPython 3.13.5, Linux, standard library only; exact integers and fractions.Fraction. No external jobs, model calls, installation or paid service.  
Source: LYNX2 LA1–LA4 proof blob `af4ae308ec5e0148152efbcd86f1f1ea3b59970b`. Its implementation has deliberately not been read before writing the independent checker.

## Phase A — complete independent H1-RETURN/R0 on the one stated row

Domain: exactly (n,u)=(65,41), H=1 with g=1 and g=2, plus the separate H=0 mechanical source. Regenerate the mechanical root from the recurrence and enlarge the root window to [ceil(m_mech/2),floor(m_mech)]. Check every original root/terminal congruence pair in this interval. This is not an additional-row census or a larger ceiling.

Independently enumerate possible first rises by exact propagation on every candidate fixed zero prefix, rather than using the author's first-mismatch implementation. Generate deterministic endpoints for EVERY plateau length in every possible later rise corridor by sequential Fraction propagation. Apply the actual left successor height and right predecessor residue jointly on the same plateau. Use all possible original next rises, same-root terminal states, exact G25 where applicable, and the g=2 endpoint normalization including d=1. Keep all reachable (time,original-rise-state) nodes and all accepted graph edges; merging histories is a named outer relaxation. Restore no omitted global gate merely to obtain emptiness.

Cross-check the independently enumerated first nodes with a separate first-mismatch scan, and the g=2 reverse collar with explicit constant-high suffix enumeration. Compare complete reachable node/edge lists with the author's JSON only AFTER independent output is written. Independent semantic proof of inclusion is separate from numerical agreement.

Limits: at most 200 root/terminal pairs, 10,000 graph nodes and 1,000,000 candidate endpoint/plateau predicate evaluations. Stop with a preserved partial on a cap. Expected result is not used as an assertion until counts have been computed. Any discrepancy, failed assertion or programming correction will be recorded.

## Phase B — named rapid-return structural discriminators

For every coprime row with 2<=u<=128, u<n<2u, D>1 and 3n<5u, inspect its cyclic mechanical word only (no cycle/R1 search). Verify that equal-base spacing-two rise chains require 101, that no four successive such links are geometrically possible, and record examples attaining each allowed run length. Cap 10,000 rows and 500,000 tested starts.

For k=1,2,3 and every positive r<=65536, verify the proposed equivalence between k successive rapid two-step integer rise returns and r+5 divisible by 2^(3k+2), with the initial odd-unit condition retained. Check every intermediate valuation, rise residue, unit state, exact formula (r_k+5)=(9/8)^k(r+5), and the claimed minimal entrances after unit filtering. Cap 200,000 root/k pairs. These are local arithmetic controls, not periodic witnesses.

Within Phase A, test the deterministic-reset implication: a rise whose original successor condition forces immediate fall (plateau K=1) has at most one subsequent rise candidate, selected by restarting the zero-height first-mismatch scan at the known valley. Compare that transition with the uncompressed graph. No new iteration of original observation predicates is imposed.

## Commands and outputs

From this files directory:

`python code/periodic_return_audit.py --output data/periodic-return-audit.json`

`python code/rapid_return_audit.py --output data/rapid-return-audit.json`

Deliver the exact executed source, full compact JSON with every finite root case and graph edge, counters, timing, SHA-256 and Git blob hashes. Append outcomes here. The independent audit does not turn the author's unrelated claims into accepted results; new structural corollaries require separate independent review.

## Completed outcomes and byte-verification receipt

Preregistration commit `eb83396ce9d8fc76a9968e3ff29904037e31339f` has verified GitHub author/committer time **2026-09-26 08:24:32 -07:00**, preceding both executions below. No failed mathematical assertion, resource-cap stop, domain expansion or additional row/root search occurred. All mathematical computations are exactly the two registered bounded invocations. The later analytic BEAR2 review required no additional execution.

### Phase A completed

Exact run: `2026-09-26T08:26:15.404392-07:00` through `2026-09-26T08:26:15.716618-07:00`.

Counters: 72 root/terminal pairs, 20 entering pairs, 72 reachable nodes, 67 internal edges, 275 raw endpoint candidates, 3,788 predecessor predicate evaluations, 24 unit-terminal reverse-collar comparisons, and 16 deterministic-reset comparisons. There are **zero terminal returns**. Mechanical H=0 is rejected separately by its nonintegral root.

After execution, the author's verification JSON was read and compared. All root dispositions and first-rise lists agree. Its sole additional node, g=1, x=751, (p,r)=(39,1331), is a terminally impossible dead end with two incoming edges: its rise endpoint would have height one at the same phase where g=1 fixes terminal height zero. Thus the author's counts 73/69 and our 72/67 give the same empty return. No program was changed to force matching counters. See [independent semantic and certificate review](results/return-audit.md).

Delivered [code](code/periodic_return_audit.py): SHA-256 `c0f2e1a98af4312d32e7d1d73f76b7d1ed957ebc3f04fcbb06becbb546d49ea2`, Git blob `cb3288ed2bd8293e88c75c3f1a0cb174214be2e7`, publication commit `025158d1496c3814c87edcd57b2e522a5383010e`.

Delivered [complete output](data/periodic-return-audit.json): SHA-256 `b7f70e253b60e657325d49195b0bd45743223142f7adcf8a01fa35796c8102ce`, Git blob `674fe7a69e61649b536b8767d67c6cf9d2b84b85`, publication commit `8f8bff8563d5bce47bc43c8c21b976f52dc2843f`.

The delivered JSON is whitespace-normalized with sorted keys and compact separators; every value, root case and graph edge is preserved. The original pretty execution output remains local-only, SHA-256 `98643910654eb865ea3c4ff06bac5303298ae3d736c5a92af9f30c3e90eb08d4`, Git-style blob hash `598cdf94f62665b5b0d98c476c679852f017821a`. Replaying the command reproduces the same mathematical data, with newly recorded times; compacting JSON affects no result. GitHub readback confirmed the delivered code and compact-output blobs above.

### Phase B completed

Exact run: `2026-09-26T08:28:10.478142-07:00` through `2026-09-26T08:28:10.582485-07:00`.

Counters: 410 eligible core rows, 35,156 cyclic mechanical starts and 196,608 local root/k pairs. No four-link rapid mechanical run occurs. The exact local integer signatures have first unit entrances 59, 251 and 4091 at k=1,2,3, with respectively 1,365, 171 and 21 admissible local entrances through 65,536. Every registered identity and implication passed.

Delivered [code](code/rapid_return_audit.py): SHA-256 `f4b13a183121de4e27d4917c846673a65d3566cfd6a146dcddd1675cbd89ca1b`, Git blob `86f0a4c70b43abe39aad770a3bfd3ed7a5d27e53`, publication commit `b83c7afbc14d864dd7e0e017b01bcc5a9ea00df4`.

Delivered [output](data/rapid-return-audit.json): SHA-256 `402cc67783ec10a1d77f8190e7cb1609c27881fda4f1bced20097f72689078b9`, Git blob `68ff268f2c3e0be9049c45234b7e0eb4417bd1cb`, publication commit `55db5bdc9f304f47a7e392f46fc1b7b3357d73df`. Both GitHub readback blobs match the executed local bytes.

The exact phase counts in [TBR2](results/phase-reset.md) are analytic deductions, not inferred from these finite checks; the code checks the bounded run-length and local arithmetic statements only. Own TBR claims remain candidates awaiting independent review. This receipt independently accepts only the named LA claims through the associated semantic review, and records no full R1 witness or higher-height exclusion.
