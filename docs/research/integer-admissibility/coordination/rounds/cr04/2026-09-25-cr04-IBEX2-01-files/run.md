# IBEX2/01 bounded run record

Created/published: 2026-09-25 07:38:46 -07:00 (America/Los_Angeles), as verified by preregistration commit `982135db3cfb04f1ac0c37e75e68d752ad1e0f39`. Owner: IBEX2.  
Purpose: bounded same-author falsification of IB2–IB5 in [innovation-admission.md](results/innovation-admission.md); not an independent review or a root census.  
State at first publication: preregistered; no research execution yet. No new dependencies, external jobs, paid calls or expanded resources.  
Current state: completed and all artifacts published; see appended receipt. Metadata correction: the initial manually entered 07:45 header was inaccurate; Git's 07:38:46 publication predates execution at 07:39:50. The preregistered domain and predicates below are unchanged.

## Domain, predicate and limits

1. Exact three-state count fibers: reduced displacement pairs `(1,1),(1,2),(2,1),(1,3),(3,1),(2,3),(3,2)`; numbers of components `m=3..8`; common positive label pairs `(9,20),(3,2),(2,4),(4,2)`. Enumerate at most `3^8=6561` assignments for any one pair/m system. Retain only exact profile-by-profile resource balance. Test all nonempty subsets of the available count levels (at most 31).
2. Compare the claimed adjacent-permitted-level support value with the exact conditional support obtained by maximizing across every possible pair of permitted count levels, using layer supports independently maximized over the enumerated deterministic configurations. Test directions from a fixed deterministic collection: all `{-1,0,1}^m` directions for `m<=4`, and at most 24 seeded integer directions for larger m. Test count means at permitted levels and at the one-third, one-half and two-thirds mixtures of every pair of permitted levels. Handle `Delta=0` separately by comparison with the largest permitted level.
3. Check the actual `9,0,-20` six-component cut on every deterministic balanced profile and its claimed counterexample using rational arithmetic.
4. Check the three-step Green identity on denominator triples in `{2,4}^3`, source triples in `{1,2}^3`, and a fixed small rational input set. This tests algebra, not original odd-port feasibility.
5. Check the exact binary-height physical count identity on core mechanical rows with `2<=u<=10`, `0<z<u`, `gcd(u,z)=1`, and `2^(u+z)-3^u>1`. Enumerate binary heights with `L_0=L_u=0` and retain legal profiles. No root or anchor-tuple search.

Numeric method: Python standard library integer arithmetic and `fractions.Fraction`; deterministic enumeration and seeded direction generation. No floating LP, probabilistic acceptance criterion or unbounded loop. Any discrepancy terminates the run and is preserved; domain expansion requires a new recorded decision.

## Intended command and artifacts

Environment: installed CPython 3, standard library only. Record exact Python version and code SHA-256 in the output.

```text
python3 2026-09-25-cr04-IBEX2-01-files/code/admission_audit.py --out 2026-09-25-cr04-IBEX2-01-files/data/admission-audit.json
```

Local execution has a 45-second process limit. Checkpoints after each displacement pair go to the sibling `admission-audit.jsonl`; terminal counters, explicit counterexample values, runtime and code hash go to the JSON output. The published code, JSON and checkpoint file are the evidence package; unexecuted files are not evidence. Append the actual outcome and hashes here after completion.

## Outcome

Pending execution at preregistration. All current theorem statuses remain author analytic candidates pending independent review.

## Completed outcome — 2026-09-25 07:47 -07:00

Execution began at 07:39:50 -07:00, after the above preregistration, using the exact command from local working directory `/mnt/data/ibex2`. Environment: `Python 3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]`, standard library only. Terminal status `passed`; elapsed 3.988472205999983 seconds; **zero discrepancies, zero failed invocations, no domain expansion**.

| Check | Terminal count |
|---|---:|
| Ternary assignments enumerated | 68,796 |
| Exact legal profiles retained | 6,334 |
| Direction systems | 5,712 |
| Raw-vertex versus sorted layer support checks | 12,204 |
| Exact conditional image checks, including holes in permitted levels | 88,188 |
| Degenerate zero-total-coefficient image checks | 2,196 |
| HT3 deterministic vertex/cut checks | 1,520 |
| Rational Green identity checks | 384 |
| Legal binary-profile physical-count checks | 816 |
| Core rows in physical-count check | 13 |

The actual 9/0/-20 counterexample has 76 legal six-component vertices in its comparator, demanded mean level 3/2, cut value 3/2 against bound 1, and top-three sum 27 against exact bound 45/2. These are exact rational quantities. The run does not produce a root, an original integer tuple, a screened growing-row survivor or a cycle exclusion.

### Delivered evidence and byte verification

All three published Git blobs were compared with Git blob hashes calculated from the executed local bytes; every hash matched. SHA-256 values below are also calculated from those bytes.

| Artifact | Git blob | SHA-256 |
|---|---|---|
| [Executed code](code/admission_audit.py) | `5e7792335951db33cd691098c137f931cc09b806` | `c2297c1af32c413e19f66934710c495370e5bedc6b99a241921d92978c2ef6bd` |
| [Terminal JSON](data/admission-audit.json) | `5653e1a68908af030dacce9c994d830821f6eef3` | `f0ea6f3f422babcbbb82709a17c94c856ff212dc933bf1f3ebc7c9a779ecc672` |
| [Complete checkpoints](data/admission-audit.jsonl) | `e01f4ca2545a42d38a8fe23ed58b8937cb3f1884` | `ce2f9f17081ab05ce0544cff502a10a089d9dc2141ea07afec2997e6213d31b1` |

Publication commits: code `13e11515e481694f3225a1d0d0cae88e7112a40e`; terminal output `f59b4c412bcb49536f20a722852e0ce4ae54f08f`; checkpoints `dc03d8308742202638264f46be59f8b0da214d3a`. The analytic proof was already published at `8c7ba380bdc06fabbc0a09441cb480935f3dd163`, 07:36:58 -07:00. Its initial manually entered 07:42 header is likewise superseded by this verified timestamp; there is no mathematical change associated with that correction.

This is bounded same-author evidence. It supports but does not independently review the proofs, and finite direction tests are not an exhaustive verification of the theorem's unbounded parameter range. Independent semantic review of IB2–IB5 remains separately required.
