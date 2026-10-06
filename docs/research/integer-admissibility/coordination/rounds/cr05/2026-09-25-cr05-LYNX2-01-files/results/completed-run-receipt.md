# Completed LYNX2/01 evidence receipt

Date: 2026-09-25, America/Los_Angeles. Scope: the fixed bounded domains in [run.md](../run.md), not an expanded census. Author exact checks; independent semantic review of LA1–LA4 remains pending.

## Preregistration and chronology

The initial phase-one plan was published at `0234d23c3a7818959d5f1e9e04b983de510a865a`. Its negative-D domain assertion failed before search; the unchanged listed domain was then filtered, without replacing invalid rows. The completed outcomes and phase-two change were published at `c4857389fa5d4ede51a563d26696f29710003bc3` before phase two ran. Phase three's full [plan](phase3-preregistration.md) was published at `5edf853b45b65bd207b9388c95c9a100a3f37703`, and incorporated into run.md at `112237f69bfcdda92b4d5cee9a1691e1c47b370d`, before its first execution.

Before the corrected phase-three rerun and standalone verification, a LOCAL append-only run appendix recorded the changed first-rise index guard and the second implementation's method and bounds. It was recorded before those executions, but was not independently published to GitHub at that time. Before the collar check, the same local appendix recorded its command and fixed domain. Those local preregistrations are summarized here, not retroactively called public preregistrations.

Verification domain: same row (65,41), roots [434,867], both terminal congruences, at most 200 root pairs, 200000 states, 2000000 candidate transitions and 40 seconds. No new row or root range. Collar domain: same roots, H=1/g=2, at most 200 pairs and 10000 steps, 10 seconds. Forward-selector comparison is supplied by the standalone graph verifier; the separate collar program checks the reverse selector.

## Outcomes

Phase one: three listed rows were outside the core. The applicable (27,17)/(46,29) cases produced 6670 profile instances, 1901 screened record groups and 231 root/record checks; no second-rise tuple. At (65,41), the two-total-rise H1 domain fails the already imposed global G1/G17 bound, 65<=64. This is an imported gate, not a new theorem or a claim about every residual-rank-one record.

Phase two: the fixed initial-island families on (65,41) produced 27380 profile instances, 4640 source-subfamily/histogram groups and 1819 root checks. No root reached a complete tuple; G25 or the initial original-anchor arithmetic rejected it. The initial-island choice was not unavoidable and is not a premise of the principal result.

Phase three: complete all-placement H1 return graph, 72 root/terminal pairs, 20 graph-entry pairs, 73 reachable states, 286 first-filtered candidate transitions, ZERO terminal returns. The standalone sequential-Fraction program regenerated the same first rises, rootwise state and edge counts, and zero returns; it considered 569 broader raw candidates. Primary corrected execution: 2026-09-25T22:29:07-07:00, about 0.009 seconds. Standalone verification completed at 22:30:03-07:00, about 1.556 seconds. Both ran Python 3.13.5 without installed dependencies.

Collar verification: 36 g=2 root pairs, 24 unit-terminal cases. Exact backwards selection agrees with independently enumerated constant-high suffixes in every case. General-height LA2 remains an analytic theorem, not an extrapolated finite claim.

No positive local return, full-tuple candidate, LP discovery call or all-gate witness branch was reached. Their existence/validation is not implied by an empty outer graph.

## Error preservation

The initial graph used `p>=U-g-1` as its rejection guard. The correct condition is `p>=U-3+g`: g=1 permits p<=u-3, g=2 permits p<=u-2. Corrected and original fixed-domain root reports/counts are identical; possible initial rises there were only one and three. The separate verifier enumerates the correct ranges directly. The wrong boundary is preserved, not silently endorsed.

The initial assertion failure, all retired phase-one/two executable sources and outputs, and original graph source/output are preserved in the maintainer's downloadable research archive. They are local-only historical evidence, not additional repository theorem premises. All promotion-critical LA3/LA4 sources and outputs are the plain files linked below and ARE published.

## Published reproducibility map

| Artifact | Verified Git blob |
|---|---|
| [Integer-transfer code](../code/height_one_return.py) | `951a451e661aeb0350d01a7f203817c7534aeb9d` |
| [Standalone Fraction verifier](../code/verify_height_one_return.py) | `061d6a9672eafdff7b72c890b2c2bab3952088ce` |
| [Reverse-collar verifier](../code/collar_audit.py) | `fce81ecd1454723570b19d5de70ec6fa6d15f18d` |
| [Primary complete output](../data/height-one-return.json) | `18d62c21947432f463f8b6cf2d5f913c4eb5270b` |
| [Explicit reachable-node output](../data/height-one-return-verification.json) | `53c771916e6091b3cbad187947a62fcc60451545` |
| [Collar output](../data/collar-audit.json) | `ec313bd1b6bdc063c89aa3c545cc3852ab6efefa` |
| [Rootwise comparison](../data/verification-summary.json) | `21e1a2520f1a700ca9ad7775abed11ee1896b5ec` |

Executed code SHA-256 hashes, respectively: `d08744c846e1c32c019f621abd27afec109e77742dfe0a59c781a4bd97c1278c`, `0f770358c01c6831e823caa0dbcff4d412f0301be88ddca2cf599847a1d7e1a8`, `6ca0667342cc7c1ef5bea84f58024743d5d0166267e00a082cdcacb0f1a3b009`. The published JSON is losslessly compacted from the executed output; every field, including original timestamps and hashes, is retained. Published code and compact output blobs were checked against the intended local bytes. No absent file is counted as published.

From the matching files directory, replay with assertions enabled:

```sh
python code/height_one_return.py --output /tmp/lynx-h1.json
python code/verify_height_one_return.py --output /tmp/lynx-h1-verify.json
python code/collar_audit.py --output /tmp/lynx-collar.json
```

Elapsed times and timestamps may change; the mathematical fields must agree. These programs use only the Python standard library. The two graph algorithms are separately written by the SAME author; this does not constitute independent review. The principal proof, domain inclusion and exact coverage boundaries are in [LA1–LA4](periodic-height-one-obstruction.md).
