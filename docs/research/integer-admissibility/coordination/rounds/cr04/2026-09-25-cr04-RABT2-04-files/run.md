# RABT2/04 bounded cyclic-gluing audit

Registered 2026-09-25 08:05 -07:00 (America/Los_Angeles), before research execution.  
Owner: [RABT2/04](../2026-09-25-cr04-RABT2-04-work.md).  
Environment: local Python 3, standard library only, exact fractions and integers. No external compute, installation, repository test suite, paid calls or root census.

## Domain, predicates and phases

1. **FOX completed triangle.** Row (n,u)=(65,41); common high positions {6,7,12,18,19,24}; extra highs {20,21}, {8,20}, {8,9}. Independently construct all three profiles, check common histogram and complete rise record and all legal edges, compute their exact cyclic Green vectors by forward affine composition and an independent integer numerator formula. Check the original fixed neighbor locations used in the proposed finite-grid theorem. Evaluate every candidate barycentric point on the denominator-seven triangle (36 candidates) and the conservative denominator-fourteen triangle (120 candidates). Preserve the full list of cyclic-root denominators and every integral root, all exact source coordinates and required anchor/neighbor states for any survivors. Check the continuous root interval and retained root pins separately; if a simpler root interval test already rejects, disclose that fact instead of attributing rejection to the new grid.
2. **Finite-grid algebra.** For both first-core coefficients in {2,4}, first test all rational triangle points with denominators 1 through 30. Whenever the two local innovation differences lie in the half-integer lattice, verify that the barycentric coordinates have denominators dividing 2*abs(9-c_A*c_B). Repeat with integer innovation differences and abs(9-c_A*c_B). This is an identity/necessity audit, not a proof of realizable ports or a full R1 survivor.
3. **Optional exact low-dimensional gluing certificate.** On these same three profiles only, eliminate barycentric variables against two integer anchor constraints; record compact modular/gcd certificates or an exact separating functional when derived analytically. No change to row, source profiles or root range. Any new material domain gets a preregistration addendum first.

## Command and limits

Run from the owned artifact directory:

```text
python3 code/cyclic_grid_audit.py --output data/cyclic_grid_audit.json
```

One bounded run, hard timeout 45 seconds. Fewer than 100,000 rational grid-point tests and 200 cyclic mixtures, at most three length-41 profile evaluations. Checkpoint each phase into the JSON output. Stop on discrepancy and retain its exact inputs. Numeric limits may not silently expand.

## Evidence and disposition

Deliver exact code, JSON output, actual Python/platform, terminal counters and source SHA-256. A completed self-check is not independent review. Full inherited R1 gates need not be tested for points already rejected by necessary root/anchor conditions; do not claim omitted gates passed. Outcomes pending at registration.

## First completed outcome

The registered script executed once and passed. Exact affine and numerator roots agree on all three profiles. The 36 denominator-seven and 120 conservative denominator-fourteen candidate mixtures have no integral cyclic root. The independent grid identity phase checked 21,820 rational triangle points, including 408 integer-innovation and 636 half-integer-innovation cases.

**Simpler rejection retained:** the continuous FOX triangle contains exactly the interval integers 771,772,773; none satisfies both x=3 modulo4 and x=1 modulo3. Thus this entire face is already rejected by original root pins. The grid calculation is a valid regression check, not a new obstruction needed on this particular carrier. FOX2's original one-point periodic value is reproduced exactly. The full R1 gates have not been evaluated or claimed passed.

## Second discriminator preregistration — before its execution

Registered 2026-09-25 08:18 -07:00. The completed first test cannot demonstrate a need for the finite-grid theorem; do not search for a replacement FOX output. The next analytic question is instead SHARPNESS of the half-integer denominator under actual original-neighbor provenance. A new explicitly stated local family, not a fitted cyclic survivor, is registered here.

- Mechanical window 1010101; fixed heights (0,1,1,*,*,0,0,1), the same paired count-two fiber (00;11),(10;10),(11;00).
- Local A roots R=3647+6144k, Q=5195+8748k; B roots R=1439+6144k, Q=2051+8748k, for k=0,...,15 in each branch. Common weights (7/10,0,3/10). Check every recurrence, displayed original anchor and within-window original neighbor for positivity, oddness and nondivisibility by three. Check the two hidden-state fractional parts, the finite source denominator ten, and the original successor/predecessor identities. No outside-window integer states are assumed.
- Verify the analytic mechanical occurrence count 8u-5n for window1010101 on exactly (65,41),(485,306),(24727,15601). Record first two disjoint occurrences when they exist. This verifies mechanical availability only, not cyclic admission.
- On (65,41) ONLY, complete the windows at starts11 and23 using common highs {12,13,18,24,25,30} and extra highs {26,27}, {14,26}, {14,15}. Check all three legal profiles and exact cyclic vectors. Evaluate all 66 denominator-ten triangle points; record all integral cyclic roots and the continuous interval/root pins. Preserve a simpler rejection if present. This is a named second face, not a whole-record nonvacuity claim.

Command:

```text
python3 code/denominator_ten_audit.py --output data/denominator_ten_audit.json
```

One further bounded run, hard timeout45 seconds; at most32 local traces,15948 mechanical phase starts, three more length41 profiles and66 cyclic mixtures. No root census, parameter tuning, outside rows, dependencies or external services. This addendum is the explicit bounded domain change. Stop on discrepancy and retain it. Deliver this script and its complete output separately from the first run's unchanged bytes.

## Completed execution and verified delivery

Both registered commands completed once, within their stated limits, with no discrepancy. The optional extra elimination phase did not require another execution. The thirteen/eleven-point candidate lists in [G1/G2](results/paired-alphabet.md) are derived analytically; the code audits the broader matrix-grid identity, not an independent proof of those lists.

The second run checked32 local traces and every listed fixed actual state/within-window neighbor. The normalized concealed states retained denominators2 and10. Mechanical counts were3,23,1173 across15,948 phase starts, agreeing with the exact formula. The second completed triangle's66 conservative grid points all have noninteger cyclic roots. Its continuous root interval has775 through779 as integers, with only775 satisfying the initial pins. The proof additionally identifies the simpler retained PRE failure at775: terminal predecessor1377 is divisible by three. No full R1 gate sweep or full survivor is claimed.

Actual environment: Python3.13.5, standard library; Linux6.18.44 x86_64 with glibc2.41. Measured script wall times were0.1518140569999673 seconds and0.019417624000084288 seconds. These timings describe completed executions, not a promised future resource budget.

### Registration clock correction

The manually entered registration labels08:05 and08:18 above were inaccurate clock labels. GitHub commit metadata was read and supplies the actual publication times on2026-09-25:

- First registration `74e34138251cd9b18ebc0c780977233f86de97a0`: **08:00:38 -07:00** (15:00:38Z).
- Second registration `8311dc14b5d39086c9604306eaee3c4398e4f5fc`: **08:07:58 -07:00** (15:07:58Z).

Each registration was published before its corresponding execution. This corrects timestamp labels, not domains, outcomes or execution order. Earlier text is preserved as publication history.

### Exact delivered artifacts

| Artifact | SHA-256 | Git blob |
|---|---|---|
| [First executed code](code/cyclic_grid_audit.py) | `7fb79016dc5c67ff3e490fa9e3028bc6237997bfa59b08201d15ea7411459c13` | `1e42539b607c5dae675a27d942b4ee1c3a395d87` |
| [Second executed code](code/denominator_ten_audit.py) | `c3b523cdadc923886ac21239c9936dcb948cd11e5fae237c16b7ca38fef0d774` | `3477c2875c76fba06e30bef60546482d95ac4ed7` |
| [First complete output](data/cyclic_grid_audit.json) | `ef11d60f07e915530a2005917f68d502c0ac2bde26257e4e13cdaecf15268120` | `79c5aaccf0b3046222d8a2bc7f80c020da7af32f` |
| [Second complete output](data/denominator_ten_audit.json) | `734ba4238e45482b00da76647231b32c7bf55c256019bc5e37ef816454b733b0` | `e02b713bc23a9a576a29e17fe859da2136011bcb` |

The code bytes are identical to the executed bytes. For publication only, the original pretty-printed JSON outputs were compacted by parsing and serializing with sorted keys and compact separators; parsed equality against each original output was checked. No field, trace, candidate or failure was removed. The SHA-256 values above identify the exact published representations. The second code imports the first code; its output records the matching dependency hash.

Verified repository entries match the locally computed Git blob hashes and sizes: code5448/4484 bytes, outputs12115/11732 bytes. Code publication commits are `a00bee290e045ee23c635e94cd1f6f96775695e3` and `af2460b44b82fec5e935c8665305c535cac54b04`; output commits are `1551444384257d73a506833b1c71daafde616906` and `c31d0d7f1d4e062fd71b230b312afabe9278c852`. This is completed author evidence, not independent review or canonical promotion.
