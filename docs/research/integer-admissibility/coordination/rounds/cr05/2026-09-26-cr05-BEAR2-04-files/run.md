# BEAR2/04 bounded mechanical-pressure and arrangement audit

Owner: BEAR2; [primary](../2026-09-26-cr05-BEAR2-04-work.md).  
Preregistration published: 2026-09-26 08:27:51 -07:00 (America/Los_Angeles), commit `a0080c3fef9aa979943d1552bfbc9efb93259901`.  
Status: complete; one original-bound execution, following publication.  
Authority: explicit CR05 resumption and standing bounded-code permission. No dependencies, paid calls, parallel workers, external jobs or expanded root census.

Administrative correction: the initial manually entered creation clock of 08:32 was later than the actual publication. The exact GitHub commit timestamp above supersedes that clock label. No domain, predicate or resource limit changed, and publication preceded execution.

## Exact domain and predicates

A. Enumerate all four-bit next-rise eligibility patterns at distances 2,3,4,5. Check the rational child-weight bound at r=19/11 whenever the first three positions are not all one. Check the unconstrained all-one adverse control. This is an abstract local pressure identity, not an R1 witness.

B. Every coprime core row with 3<=u<=80, u<n<2u and 2^n-3^u>1: verify the exact mechanical-root reversed finite-series identity; verify m_mech<=23/5 on slopes n/u>=5/3, and no cyclic 111 factor below 5/3. Check root-three's original phase-one successor contradiction. No assertion of a full R1 root or cycle.

C. On the same rows with n/u<5/3, all mechanically permitted rise starts and horizons 2<=q<=min(24,u-6): count all mechanically permitted decorated coverings by exact dynamic programming and verify T<=r^(q+4). Independently enumerate covering trees for q<=6. Final covering links may overshoot; all indices up to q+4 are retained.

D. On the same core slope strip with u<=14, enumerate all legal height-at-most-one rooted bridges, without prespecifying rise positions or histogram. At every positive-rise profile and 2<=q<u, compare the direct forward-window test, the unique-first-long-link partition, sigma<=ceil(q/2), and the finite L6<=r_ex+4 transfer using original auxiliary anchors. For q+5<u, verify the eligible gap-word count against the common mechanical bound. These are geometric/allocation checks, not a claim that the profile passes R1.

E. An abstract arrangement control compares two cyclic spacing lists with identical gap multiset and rise count, but with different clustering, at explicitly reported horizons q<their common total length. Verify that the exact count of starts reaching a long link changes while L6 does not. This only falsifies replacement of forward footprints by counts; it is not asserted mechanically legal or R1-admitted.

## Limits and environment

Use existing CPython 3.13.5 and the standard library only; exact integers and fractions.Fraction for every assertion. Hard limits: 25,000 binary profiles, 2,000,000 coverage-DP checks, 5,000,000 elementary window checks, or 40 seconds elapsed. On reaching a bound, preserve terminal counters and report partial completion; no automatic expansion or larger retry.

Command from the owned files directory (local corresponding root /mnt/data/cr05_bear2_04):

```text
python code/mechanical_arrangement_audit.py --max-u 80 --profile-max-u 14 --max-q 24 --seconds 40 --output data/mechanical-arrangement-audit.json
```

Checkpoint per completed phase, compact row totals, first failed predicate if any, actual interpreter version, command/limits, source SHA-256, completion/stop state and evidence paths. Preserve the executed code and complete compact JSON. No part of this finite audit is a premise of the asymptotic rise-density or MA4 theorem, and no independent review is inferred from an author check.

## Outcome

**Completed with no failed predicate, no retry and no resource expansion.** Python 3.13.5; recorded elapsed research execution 1.109017 seconds. The JSON contains the five phase checkpoints and complete terminal counters.

- 816 core rows: 816 exact reversed mechanical-root identities, 654 slope-at-least-5/3 comparisons, and 8,743 cyclic no-111 checks on the 162 remaining rows.
- 14 abstract eligible-child patterns: maximum rational weight `2439723/2476099<1`; the unconstrained four-child control is `3269662/2476099>1`.
- 123,723 mechanically conditioned covering-DP checks and 27,293 separately enumerated covering-tree comparisons.
- 2,202 legal binary profiles (five mechanical controls); 2,197 rank transfers, 24,817 exact forward partitions, 31,762 physical-length checks, and 13,842 accumulating record-union checks over 8,820 distinct record/window keys.
- Six arrangement checks on two length-32 spacing lists with the SAME twelve-rise multiset and two long links. At q=8, separated long links leave four eligible starts while clustered long links leave seven. This is an abstract control, not a legal mechanical/R1 construction.

**Evidence:** [executed code](code/mechanical_arrangement_audit.py), published at `243ff2aac3d9510d2b9180210388b8cc40ad5780`; [complete JSON](data/mechanical-arrangement-audit.json), published at `d8ab7411e426ee2859bdc497ff1b4bccb7eb8528`.

The fetched GitHub blob SHAs match the actual executed/output bytes:

| Artifact | SHA-256 | Git blob |
|---|---|---|
| Code | `bee211b79a2ee80ab54098efbaa10f89723425fc50ceebcf56d7c42fca771971` | `d927c20adae9ad90a234872dcc9cd2006321a1c9` |
| JSON | `25eac86849f9be5e633d9b809c25557f6c16c90b68de22134d528746edc69602` | `a77efde3539aa2ba1cd7a442cd59373e12ae556e` |

Not tested: full R1 feasibility, integer-root or cycle existence, an effective asymptotic MA4 onset, the later two-sided MA5 composition, or independent semantic review. These completed checks support the exact finite interfaces only.
